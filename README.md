<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="830" alt="Hi, I'm Indresh. Exploring the space between code and cognition.">
</picture>

[LinkedIn](https://www.linkedin.com/in/indresh1/) · [Email](mailto:indreshvikrambipul1217@gmail.com) · ![Profile views](https://komarev.com/ghpvc/?username=indreshbipul&style=flat-square&color=grey)

## About me

I'm a fourth-year undergraduate student at IIT Kharagpur, pursuing a B.Tech in Mechanical Engineering. I'm particularly interested in designing and building software systems that are reliable, scalable, and able to handle failures without compromising correctness. I enjoy working on backend architecture, distributed services, real-time communication, and the challenges that arise when multiple parts of a system need to work together reliably.

Lately, I've been exploring how we can build systems that go beyond predefined workflows and make decisions based on context, past experiences, and the information available to them. I'm interested in how such systems can maintain meaningful memory, reason through unfamiliar situations, decide which actions to take, and recognize when they should defer a decision to a human rather than act on uncertain information.

What interests me most is bringing these capabilities into practical software systems, where the intelligence of an AI model is supported by reliable execution, persistent state, clear permission boundaries, and mechanisms for recovering from failures.

## Tech stack

**Programming languages** — Python, JavaScript, TypeScript, SQL  
**Frontend** — React.js, Next.js, Tailwind CSS  
**Backend & APIs** — Node.js, Express.js, FastAPI, REST APIs, GraphQL, WebSockets, Zod  
**Databases & caching** — PostgreSQL, MongoDB, Redis, pgvector, Drizzle ORM  
**Distributed systems** — Microservices, Apache Kafka, RabbitMQ, BullMQ, Event-driven Architecture  
**Cloud & infrastructure** — AWS (EC2, S3, IAM, SES), Docker, Kubernetes, NGINX, Cloudflare (CDN, DNS)  
**DevOps & automation** — Jenkins, CI/CD, Git, Playwright  
**AI & ML** — LLMs, Transformers, AI Agents, RAG, vLLM, Embeddings, Fine-tuning (LoRA / QLoRA)  
**Security** — JWT, Authentication & Authorization  
**CS fundamentals** — Data Structures & Algorithms, Computer Networks, DBMS, System Design, Data Modeling, Indexing & Query Optimization  

## Projects

### [EMC — Autonomous Coding Agent](https://github.com/indreshbipul/EMC-AI-AGENT)

EMC is an autonomous coding agent built around a central LLM orchestrator that coordinates independent services for memory, embeddings, browser automation, vision, and context compaction. The agent can break down tasks, execute tools, observe the results, and continue working across multiple execution cycles.

- **Agent orchestration:** A framework of 25+ dynamically registered tools with typed contracts, runtime validation, and application-controlled execution.
- **Memory & context:** Persistent semantic, episodic, and behavioral memory using pgvector and confidence-weighted updates, alongside context compaction that preserves tool-call and response boundaries.
- **Execution & debugging:** Isolated Docker sandboxes with browser-based observation through Playwright, allowing the agent to inspect application state, screenshots, and runtime errors.
- **Reliability & control:** Asynchronous background processing, failure-aware retries, and human-in-the-loop permission controls. Stress tests achieved 99.95% job-processing reliability.

**Built with:** TypeScript, Node.js, LLMs, PostgreSQL, pgvector, Drizzle ORM, BullMQ, Zod, Docker, Playwright, NGINX.

### Fantasy Exchange — Real-Time Crypto Trading & AI Platform

Fantasy Exchange is a distributed cryptocurrency dashboard and trading platform with a centralized API gateway, live market-data services, wallet and portfolio management, and an asynchronous transaction engine. The platform supports paper trading with weekly virtual funds and a real-trading mode with wallet top-up.

- **Market data:** Persistent upstream WebSocket connections with dynamic per-coin client subscriptions, supported by a FastAPI service that aggregates and normalizes asset metadata.
- **Transaction processing:** Dedicated processing, retry, and notification queues with idempotency-key protection to prevent duplicate transaction effects and distinguish recoverable failures from business errors.
- **Wallet & ledger:** Service-oriented order execution, live price resolution, on-demand wallet provisioning, and an immutable append-only transaction ledger.
- **Infrastructure:** Dockerized services deployed on AWS EC2, using Redis, NGINX, Cloudflare, and Jenkins-based CI/CD.

I'm currently working on RAG-based market analysis, time-series models, and AI-assisted trading automation.

**Built with:** React.js, Tailwind CSS, Node.js, FastAPI, WebSockets, MongoDB, Redis, Docker, AWS, Jenkins, NGINX, Cloudflare.

### Loop — Full-Stack E-Commerce Application

Loop is a MERN-stack shopping application with JWT-based authentication and SKU-driven product management. It includes product browsing, shopping cart, and wishlist functionality. I'm working on extending it with an admin panel and order management system.

**Built with:** React.js, Node.js, Express.js, MongoDB, JWT.
