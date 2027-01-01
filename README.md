# Yashwanth M K

**Software development · Backend engineering · DevOps**

I am a computer science engineering graduate based in Bengaluru. My work sits at the point where an application becomes a system: a user-facing workflow, a backend enforcing its rules, persistent data, and infrastructure that can run it reliably. I am particularly interested in the engineering behind real-time applications, business process automation and repeatable software delivery.

I work across the full development lifecycle, from modelling a workflow to writing the application and understanding how it runs after deployment.

## What I build

### Backend services and delivery infrastructure

**[Employee Management Service](https://github.com/yashwanthmk11/springboot-employee-crud-devops)** — Java 17, Spring Boot, JPA/Hibernate, MySQL, Maven, Jenkins and Docker.

The service separates HTTP handling, business logic and persistence. Request DTOs and Jakarta validation define the API boundary; service-layer transactions control database writes; response DTOs keep persistence entities out of the HTTP contract. Its Docker image packages the built JAR, while Jenkins automates checkout, Maven packaging, image build, registry publishing and container deployment.

```text
HTTP request → validated DTO → service transaction → JPA → MySQL
Git commit   → Jenkins → Maven artifact → Docker image → deployment
```

[API controller](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/controller/EmployeeController.java) · [Transactional service](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/src/main/java/com/yashwanthmk/employeeservice/service/impl/EmployeeServiceImpl.java) · [Jenkins pipeline](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/Jenkinsfile) · [Container definition](https://github.com/yashwanthmk11/springboot-employee-crud-devops/blob/main/Dockerfile)

I treat delivery as an engineering problem in its own right. My next focus is strengthening this workflow with automated test gates, commit-specific image tags, health-checked releases and rollback strategies.

### Real-time systems and AI-assisted workflows

**[Podium](https://github.com/yashwanthmk11/gd-platform)** — a full-stack group discussion practice application.

React handles the room and feedback experiences; Express manages authentication and session resources; Socket.IO coordinates room membership and WebRTC signaling. MongoDB stores session history, and the feedback workflow supports an OpenAI-backed evaluation with a heuristic alternative when the provider is not configured.

Maintaining a session means coordinating peer connections with persistent records. Reconnects, failed network calls and partially completed feedback are the cases I want to make dependable.

[Server and signaling code](https://github.com/yashwanthmk11/gd-platform/blob/main/server/index.js) · [Project documentation](https://github.com/yashwanthmk11/gd-platform/blob/main/README.md)

### Data-driven products and business automation

- **[Gym Tracker Pro](https://github.com/yashwanthmk11/Gym-Application):** MERN application for fitness records, progress charts, activity tracking and private photo storage. The challenge is keeping numerous tracked metrics and the dashboard coherent around the signed-in user's workflow.
- **[Campus Rooms](https://github.com/yashwanthmk11/Student-Room-Rentals):** React/TypeScript search and listing application, backed by REST APIs and MongoDB; includes an [AWS deployment guide](https://github.com/yashwanthmk11/Student-Room-Rentals/blob/main/DEPLOYMENT.md) for separated frontend, API and data tiers.
- **[Finance Tracker](https://github.com/yashwanthmk11/Finance-Tracker):** authenticated transaction management with filters, category analytics and financial summaries.

In enterprise automation, I have worked on digitising paper-based employee onboarding, including data capture, photograph/signature handling, approval workflows and document generation. These projects taught me that an application is only useful if its data model and permission boundaries reflect the actual business process. Internal company code and operational data remain confidential.

### Interactive software beyond CRUD

**[AFTERWAKE / Salvage Shift](https://github.com/yashwanthmk11/afterwake-prototype)** — a browser-playable Canvas 2D systems prototype.

Built around an input-driven game loop, collision and entity state, progression, upgrade choices, persistent local saves and responsive keyboard/touch controls. This project explores how software behaves under continuous updates, rather than only handling request-response interactions.

[Implementation and known limitations](https://github.com/yashwanthmk11/afterwake-prototype/blob/main/README.md) · [Playable build](https://afterwake-prototype.vercel.app/)

## How I approach engineering

- **Model the domain before implementing it.** Identify which entity owns the state, which transitions are valid, and which constraints belong in the database rather than only the interface.
- **Keep boundaries explicit.** Separate API contracts from persistence, validate untrusted inputs, scope access by identity and keep configuration out of application code.
- **Engineer for failure.** Think through missing dependencies, network interruptions, duplicate requests, invalid state and recovery, not just the successful demonstration.
- **Make delivery repeatable.** Understand the build, artifact, runtime configuration, database and deployment process together.
- **Verify the behaviour.** Reproduce bugs, test the actual interaction and state clearly what has not been verified.

An example is [Campus Walk PR #43](https://github.com/madhavzanwar/pccoe-campus-walk/pull/43): I worked on restoring native keyboard focus traversal without breaking vehicle switching. The follow-up enables returning from a focused HUD button to the game canvas, preserving native keyboard activation. All 11 repository checks and isolated Chromium keyboard regressions passed; full 3D gameplay verification remained outstanding. The pull request remains open for maintainer review.

## Technical scope

| Discipline | Practical knowledge |
| :--- | :--- |
| **Frontend** | React, TypeScript, JavaScript, component architecture, responsive interfaces and client-side state |
| **Backend** | Java, Spring Boot, Node.js, Express, REST APIs, authentication, validation and service-layer logic |
| **Data** | MongoDB, MySQL, PostgreSQL; relational modelling, constraints, transactions and query design |
| **Distributed interaction** | WebRTC, Socket.IO, asynchronous events and AI API integration |
| **Infrastructure and delivery** | AWS EC2, RDS and S3; Jenkins, Docker, Git, GitHub, Linux, Nginx and Apache Tomcat |
| **Currently extending** | NestJS, Next.js, TypeORM, Kubernetes fundamentals, integration testing and operational reliability |

## Background

- **SESIPL · Software Development Intern** — internal workflow automation with Google Apps Script, document generation and approval-driven processes.
- **JSpiders · DevOps Intern** — Jenkins CI/CD, Java application deployment, Docker, AWS EC2/RDS and Linux environments.
- **Skolar · Full Stack Development Intern** — MERN development, APIs and authentication.
- **B.E. Computer Science & Engineering · 2026** — Rajiv Gandhi Institute of Technology, Bengaluru.

I am open to early-career software engineering, backend, full-stack and DevOps opportunities, and collaboration on real engineering problems.

[Portfolio](https://yashwanth-portfolio-chi.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/yashwanthmk) · [Email](mailto:mkyashwanth3@gmail.com)

<sub>Further reading: [Engineering notes and design trade-offs](./ENGINEERING-NOTES.md).</sub>
