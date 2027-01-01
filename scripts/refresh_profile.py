"""Render a public-source engineering ledger. Standard library only."""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "yashwanthmk11"
PROJECTS = (
    ("springboot-employee-crud-devops", "Employee Service"),
    ("gd-platform", "Podium"),
    ("Gym-Application", "Gym Tracker"),
    ("Student-Room-Rentals", "Campus Rooms"),
    ("Finance-Tracker", "Finance Tracker"),
    ("afterwake-prototype", "AFTERWAKE"),
)
PUBLIC_PR = ("madhavzanwar", "pccoe-campus-walk", 43)
START = "<!-- ENGINEERING_LEDGER_BEGIN -->"
END = "<!-- ENGINEERING_LEDGER_END -->"
SHA = re.compile(r"^[0-9a-f]{40}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def api(path: str) -> dict:
    if not path.startswith("/repos/"):
        raise ValueError("Only repository API paths are permitted")
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "ymk-engineering-ledger",
    }
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise RuntimeError("GitHub API access/rate limit; keeping existing ledger unchanged") from None
        raise RuntimeError(f"GitHub API HTTP {exc.code}; keeping existing ledger unchanged") from None


def safe_text(value: str, limit: int = 104) -> str:
    # Render public commit subjects as inert table text, not links/markup/HTML.
    normalized = " ".join(str(value).split())
    if len(normalized) > limit:
        normalized = normalized[: limit - 1].rstrip() + "…"
    escaped = html.escape(normalized, quote=False)
    # Encode markdown/link/autolink delimiters and table separators.
    return re.sub(r"[\\|\[\]()\x60*_!~:@]", lambda m: f"&#{ord(m.group())};", escaped)


def public_repo(get, owner: str, name: str) -> dict:
    result = get(f"/repos/{owner}/{name}")
    if result.get("private") is not False:
        raise ValueError(f"Refusing to read commits for non-public repository {name}")
    if str(result.get("full_name", "")).lower() != f"{owner}/{name}".lower():
        raise ValueError(f"Repository identity mismatch for {name}")
    return result


def collect(get=api) -> tuple[list[dict], dict]:
    rows = []
    for name, label in PROJECTS:
        repo = public_repo(get, OWNER, name)
        branch = repo.get("default_branch")
        if not isinstance(branch, str) or not branch:
            raise ValueError(f"Missing default branch for {name}")
        data = get(f"/repos/{OWNER}/{name}/commits/{urllib.parse.quote(branch, safe='')}")
        sha = data.get("sha", "")
        day = data.get("commit", {}).get("committer", {}).get("date", "")[:10]
        if not SHA.fullmatch(sha) or not DATE.fullmatch(day):
            raise ValueError(f"Invalid commit metadata for {name}")
        msg = data["commit"]["message"].splitlines()[0]
        rows.append({
            "date": day,
            "label": label,
            "name": name,
            "sha": sha,
            "subject": msg,
        })
    owner, name, number = PUBLIC_PR
    public_repo(get, owner, name)
    pr = get(f"/repos/{owner}/{name}/pulls/{number}")
    status = "Merged" if pr.get("merged") is True else "Closed" if pr.get("state") == "closed" else "Open"
    if pr.get("number") != number or pr.get("state") not in {"open", "closed"}:
        raise ValueError("Invalid designated public PR metadata")
    rows.sort(key=lambda item: (item["date"], item["name"]), reverse=True)
    return rows, {"state": status, "number": number}


def render(rows: list[dict], pr: dict) -> str:
    lines = [
        "| Last commit (UTC) | Public project | Verified change | Source |",
        "|:--|:--|:--|:--|",
    ]
    for row in rows:
        name, sha = row["name"], row["sha"]
        lines.append(
            f"| {row['date']} | {safe_text(row['label'])} | "
            f"{safe_text(row['subject'])} | [{sha[:7]}](https://github.com/{OWNER}/{name}/commit/{sha}) |"
        )
    owner, repo, number = PUBLIC_PR
    lines += [
        "",
        f"**Open-source contribution:** [Campus Walk PR #{number}](https://github.com/{owner}/{repo}/pull/{number}) · **{pr['state']}**.",
        "",
        "<sub>Source-linked snapshot · changes only when public source metadata changes.</sub>",
    ]
    return "\n".join(lines)


def replace_ledger(readme: str, body: str) -> str:
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected exactly one generated ledger region")
    before, rest = readme.split(START, 1)
    if END not in rest:
        raise ValueError("Ledger marker ordering is invalid")
    _, after = rest.split(END, 1)
    return before + START + "\n" + body + "\n" + END + after


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--readme", type=Path, default=Path("README.md"))
    p.add_argument("--check", action="store_true", help="Refuse to write; report whether the ledger is up to date")
    args = p.parse_args()
    current = args.readme.read_text(encoding="utf-8")
    generated = replace_ledger(current, render(*collect()))
    if generated == current:
        print("Engineering ledger is unchanged.")
        return
    if args.check:
        print("Engineering ledger would change; no files written.")
        sys.exit(1)
    args.readme.write_text(generated, encoding="utf-8")
    print("Engineering ledger updated from public GitHub metadata.")


if __name__ == "__main__":
    main()
