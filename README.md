# Yashwanth M K

**Software development · Backend and real-time systems · Cloud and delivery**

B.E. Computer Science & Engineering, 2026 · Bengaluru, India  
[Portfolio](https://yashwanth-portfolio-chi.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/yashwanthmk) · [Contact](mailto:mkyashwanth3@gmail.com)

I build end-to-end systems around a practical problem: how people interact with the software, how the underlying state is managed, how components communicate, and how the application is delivered.

## Engineering map

Three representative implementation paths from my public projects, rather than one fictional shared architecture.

```mermaid
flowchart LR
    U["React interface"] --> API["REST API"] --> DATA["Domain data"]
    ROOM["Podium room"] --> SIG["Socket.IO signaling"] --> MEDIA["WebRTC peers"]
    GIT["Git source"] --> CI["Jenkins / Maven"] --> RUN["Docker runtime"]
    classDef entry fill:#172b40,stroke:#487595,color:#eaf4ff,stroke-width:1px
    classDef logic fill:#203d50,stroke:#5996a9,color:#eefbff,stroke-width:1px
    classDef output fill:#1a3f3c,stroke:#4b9b8f,color:#ecfff9,stroke-width:1px
    class U,ROOM,GIT entry
    class API,SIG,CI logic
    class DATA,MEDIA,RUN output
```

| Engineering domain | What I can implement | Working evidence |
|:--|:--|:--|
| Backend and APIs | Validated request contracts, service-layer logic, persistence and authentication | [Employee Service](https://github.com/yashwanthmk11/springboot-employee-crud-devops) |
| Real-time systems | Session creation, signaling, peer communication and asynchronous feedback | [Podium](https://github.com/yashwanthmk11/gd-platform) |
| Full-stack products | Tracking, search, financial records, access control and data visualisation | [Gym](https://github.com/yashwanthmk11/Gym-Application) · [Campus Rooms](https://github.com/yashwanthmk11/Student-Room-Rentals) · [Finance](https://github.com/yashwanthmk11/Finance-Tracker) |
| Delivery automation | Maven packaging, Docker images, Jenkins pipeline stages, Linux/AWS deployment | [Jenkinsfile](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/Jenkinsfile) · [Dockerfile](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/Dockerfile) |
| Interactive state | Canvas game loop, collision and progression, keyboard/touch input, local saves | [AFTERWAKE](https://github.com/yashwanthmk11/afterwake-prototype) |

## Three engineering decisions

<details>
<summary><strong>01 / Designing the boundary between the API and the database.</strong> Java · Spring Boot · MySQL</summary>

The Employee Service exposes validated request DTOs and response DTOs rather than exposing database entities directly. The service layer is responsible for business logic and transaction boundaries. This makes API behaviour understandable without coupling it to a particular view.

```text
HTTP request → DTO / validation → service / transaction → JPA → MySQL
```

Source: [HTTP controller](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/controller/EmployeeController.java) · [transactional service](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/service/impl/EmployeeServiceImpl.java)

Delivery is a separate concern: Jenkins checks out the repository, packages the JAR with Maven, builds and publishes an image, and runs the container. My next improvement is a required test gate and immutable image tag with health-checked rollout/rollback. The current example is a learning and implementation project, not a claim of zero-downtime production deployment.

</details>

<details>
<summary><strong>02 / Handling transient events without losing durable session state.</strong> React · WebRTC · Express · MongoDB</summary>

In Podium, HTTP endpoints handle authentication, sessions and feedback. Socket.IO relays peer signaling and room events; WebRTC carries peer media. The persistent session and feedback records are separate from the lifecycle of a live connection.

```mermaid
sequenceDiagram
    participant A as Participant A
    participant S as Socket.IO
    participant B as Participant B
    A->>S: join-room
    S-->>B: user-joined
    A->>S: signal
    S-->>B: signal
    A->>B: WebRTC media
    B->>A: WebRTC media
```

Source: [Express and Socket.IO entry point](https://github.com/yashwanthmk11/gd-platform/blob/main/server/index.js) · [project instructions](https://github.com/yashwanthmk11/gd-platform/blob/main/README.md)

Next: authenticated room membership, TURN coverage, reconnection and peer cleanup tests, and explicit feedback-provider error handling.

</details>

<details>
<summary><strong>03 / Fixing one interaction without breaking another.</strong> Open-source · Keyboard accessibility</summary>

In Campus Walk, physical Tab changed transport instead of moving keyboard focus. The contribution restores native focus traversal while preserving vehicle shortcuts and gamepad cycling. Maintainer feedback led to a second change: give players a way back to the canvas from HUD buttons without globally suppressing native keyboard activation.

The repository's 11 checks and isolated Chromium keyboard tests passed. Full 3D gameplay was not verified. [Review the actual pull request](https://github.com/madhavzanwar/pccoe-campus-walk/pull/43).

</details>

## Public engineering ledger

<!-- ENGINEERING_LEDGER_BEGIN -->
| Last commit (UTC) | Public project | Verified change | Source |
|:--|:--|:--|:--|
| 2026-11-19 | AFTERWAKE | first commit | [362dadf](https://github.com/yashwanthmk11/afterwake-prototype/commit/362dadf019b4c90e70da32e322448ca794f87aa6) |
| 2026-10-11 | Podium | Update project structure, version, and documentation for Podium platform | [8ad7f1b](https://github.com/yashwanthmk11/gd-platform/commit/8ad7f1bb8898a890dbccfbf90c6f940f87720060) |
| 2026-08-09 | Gym Tracker | feat&#58; implement comprehensive dashboard UI and backend authentication infrastructure | [89506f9](https://github.com/yashwanthmk11/Gym-Application/commit/89506f9debf5410738292418112b43d2846b147c) |
| 2026-05-21 | Employee Service | changes | [e87b9f6](https://github.com/yashwanthmk11/springboot-employee-crud-devops/commit/e87b9f6034106216907db45545fdcb313b04cde5) |
| 2026-02-19 | Campus Rooms | Update style.css | [f6e5c08](https://github.com/yashwanthmk11/Student-Room-Rentals/commit/f6e5c084631e1e5510c032207f7bd74f891248d5) |
| 2025-07-22 | Finance Tracker | Update README.md | [b35c483](https://github.com/yashwanthmk11/Finance-Tracker/commit/b35c48352178159fb75ca05fea0a5808e64de536) |

**Open-source contribution:** [Campus Walk PR #43](https://github.com/madhavzanwar/pccoe-campus-walk/pull/43) · **Open**.

<sub>Source-linked snapshot · changes only when public source metadata changes.</sub>
<!-- ENGINEERING_LEDGER_END -->

The ledger reads actual public repository revisions and the designated open-source pull request. Private projects, commit authors’ personal details and this profile’s own generated commits are excluded. [Generator](scripts/refresh_profile.py) · [Regression tests](tests/test_refresh_profile.py). Refresh on demand with `python scripts/refresh_profile.py`; no fabricated counts or activity. An [optional workflow example](examples/engineering-ledger.workflow.yml) is included but not activated.

## Technical working set

| Layer | Technologies |
|:--|:--|
| Interface | React, TypeScript, JavaScript, HTML/CSS, Tailwind |
| Services | Java, Spring Boot, Node.js, Express, REST, Python |
| State | MongoDB, MySQL, PostgreSQL; schema design, validation and transactions |
| Real-time | Socket.IO, WebRTC, asynchronous API integration |
| Infrastructure | AWS EC2/RDS/S3, Linux, Docker, Jenkins, Git, Nginx, Apache Tomcat |
| Expanding | NestJS, Next.js, TypeORM, Kubernetes fundamentals and integration testing |

## Work experience

**SESIPL** · Software development internship — internal business workflow automation using Google Apps Script, document generation and approval flows.  
**JSpiders** · DevOps internship — Spring Boot deployment, Jenkins CI/CD, Docker, Linux and AWS.  
**Skolar** · Full-stack internship — MERN applications, REST APIs and authentication.

Internal company code and operational records remain confidential. My public repositories show the engineering work I can share.

**Open to early-career backend, software, full-stack and DevOps roles, and collaborative engineering projects.**
