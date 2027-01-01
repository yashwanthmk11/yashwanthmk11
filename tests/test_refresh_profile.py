import unittest
from scripts.refresh_profile import START, END, PROJECTS, collect, render, replace_ledger, safe_text


def fixture(path):
    parts = path.split("/")
    if len(parts) == 4:
        return {"full_name": f"{parts[2]}/{parts[3]}", "private": False, "default_branch": "main"}
    if parts[4] == "commits":
        return {"sha": "1" * 40, "commit": {"committer": {"date": "2027-01-01T00:00:00Z"}, "message": "Add tests | <b>hello</b>\nbody"}}
    return {"number": 43, "state": "open", "merged": False}


class TestLedger(unittest.TestCase):
    def test_public_curated_projects_and_pr(self):
        rows, pr = collect(fixture)
        self.assertEqual(len(rows), len(PROJECTS))
        self.assertEqual(pr["state"], "Open")
        self.assertTrue(all(row["name"] in [n for n, _ in PROJECTS] for row in rows))
        self.assertIn("&#124;", render(rows, pr))
        self.assertIn("&lt;b&gt;hello&lt;/b&gt;", render(rows, pr))

    def test_private_repo_refuses_before_reading_commit(self):
        calls = []
        def private(path):
            calls.append(path)
            return {"full_name": "yashwanthmk11/springboot-employee-crud-devops", "private": True}
        with self.assertRaises(ValueError):
            collect(private)
        self.assertEqual(len(calls), 1)

    def test_duplicate_or_missing_markers_fail(self):
        for text in ["missing", END + START, START + START + END]:
            with self.assertRaises(ValueError):
                replace_ledger(text, "new")

    def test_idempotent_changes_only_inside_markers(self):
        content = "Intro\n" + START + "\nold\n" + END + "\nFooter"
        result = replace_ledger(content, "new")
        self.assertEqual(result, "Intro\n" + START + "\nnew\n" + END + "\nFooter")
        self.assertEqual(replace_ledger(result, "new"), result)

    def test_untrusted_text_is_escaped(self):
        escaped = safe_text("[link](https://example.com) @owner <img> | *x*")
        self.assertNotIn("<img>", escaped)
        self.assertNotIn("|", escaped)
        self.assertNotIn("@owner", escaped)
        self.assertIn("&#91;link&#93;", escaped)
        self.assertTrue(safe_text("a" * 300).endswith("…"))

if __name__ == "__main__":
    unittest.main()
