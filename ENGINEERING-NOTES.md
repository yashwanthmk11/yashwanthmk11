# Engineering notes

This is a companion to my profile, not a list of technologies. It records what is implemented in selected public repositories, why the architecture is interesting and which areas I would harden next. Project documentation and implementation are the evidence; planned improvements are labelled as such.

## Employee service — contracts, state and deployment

**Source:** [repository](https://github.com/yashwanthmk11/springboot-employee-crud-devops) · [controller](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/controller/EmployeeController.java) · [service](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/service/impl/EmployeeServiceImpl.java) · [pipeline](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/Jenkinsfile)

The HTTP boundary has a dedicated request and response shape, validates create/update requests and returns appropriate status codes for successful create and delete operations. Transaction boundaries live on the service methods. Read paths are marked read-only; persistence is handled through JPA rather than coupling HTTP handlers directly to SQL.

That separation makes it easier to change persistence and application rules without changing the API's public shape. The Dockerfile copies the built Maven artifact into a Java 17 runtime image. The Jenkins pipeline performs checkout, packages the application, builds the image, authenticates to the registry with credential bindings, publishes it and deploys the container.

**What I would improve next:** run unit and integration tests as a required build gate, tag artifacts by commit, externalise the environment-specific deployment configuration, check service readiness before replacing a running instance, and define a rollback process. The current example is a straightforward development pipeline, not a claim of a zero-downtime production release process.

## Podium — session lifecycle and asynchronous communication

**Source:** [repository](https://github.com/yashwanthmk11/gd-platform) · [server entry point](https://github.com/yashwanthmk11/gd-platform/blob/main/server/index.js) · [documented flow](https://github.com/yashwanthmk11/gd-platform/blob/main/README.md)

The application separates persistent REST resources (authentication, sessions and feedback) from transient collaboration messages. The server receives room-join events, notifies participants when peers join or leave, and relays signaling data. WebRTC handles peer media; Socket.IO provides the signaling transport. Feedback is a separate workflow using transcript data, with an optional model provider.

A useful way to reason about it is to separate two forms of state:

| State | Lifetime | Responsibility |
| :--- | :--- | :--- |
| Session metadata and feedback | Persistent | Authentication, API validation, database |
| Peer/room connection state | Ephemeral | Signaling events, client connection lifecycle |
| Media stream | Connection-scoped | WebRTC, permissions, client cleanup |

**What I would improve next:** verify room membership at the signaling boundary, exercise reconnection and cleanup across two physical clients, support TURN for restrictive networks, and isolate feedback-provider failures from the saved session workflow. These are engineering directions, not claims that every production scenario has already been tested.

## Campus Walk — a real accessibility regression

**Source:** [issue #39](https://github.com/madhavzanwar/pccoe-campus-walk/issues/39) · [PR #43](https://github.com/madhavzanwar/pccoe-campus-walk/pull/43)

The original keyboard shortcut consumed physical Tab and changed the transport mode. The fix makes physical Tab/Shift+Tab native focus navigation and preserves the existing numbered transport shortcuts and separate gamepad cycling. The maintainer identified a follow-up: while flying, accidental focus on a transport button could cause Space to activate it instead of serving as the upward flight input. The added focus-return keys allow the player to return to the canvas before using Space, without globally suppressing accessible button activation.

Verification covered the repository's 11 automated checks plus an isolated Chromium keyboard harness with actual HUD/input code and stubbed heavyweight rendering dependencies. This proved focus recovery, keyboard traversal, intended button behavior, and menu behavior in that harness; full 3D gameplay was not verified. The PR remains subject to the maintainer's review.

## What I am working toward

I want my future systems to combine clear domain boundaries and reliable persistence with repeatable releases and observable behaviour. My next steps are practical: database constraints that prevent invalid writes even under concurrency, role-aware access enforcement, API-level integration tests and deployment workflows with evidence that a release is healthy. I am learning to evaluate those decisions through actual projects, not just architecture diagrams.
