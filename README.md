<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="830" alt="Hi, I'm Indresh. Exploring the space between code and cognition.">
</picture>

<p>
  <a href="https://www.linkedin.com/in/indresh1/"><img src="assets/contact-linkedin.svg" width="99" height="24" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:indreshvikrambipul1217@gmail.com"><img src="assets/contact-email.svg" width="66" height="24" alt="Email"></a>
</p>

## About me

I'm a fourth-year undergraduate student at IIT Kharagpur, pursuing a B.Tech in Mechanical Engineering. I'm particularly interested in designing and building software systems that are **reliable, scalable, and able to handle failures without compromising correctness**. I enjoy working on backend architecture, distributed services, real-time communication, and the challenges that arise when multiple parts of a system need to work together reliably.

Lately, I've been exploring how we can build systems that go beyond predefined workflows and **make decisions based on context, past experiences, and the information available to them**. I'm interested in how such systems can maintain meaningful memory, reason through unfamiliar situations, decide which actions to take, and recognize when they should **defer a decision to a human** rather than act on uncertain information.

What interests me most is bringing these capabilities into practical software systems, where the intelligence of an AI model is supported by **reliable execution, persistent state, clear permission boundaries**, and mechanisms for recovering from failures.

## Tech stack

<table>
  <tbody>
    <tr>
      <td width="50%" valign="top"><strong>Programming languages</strong><br>Python, JavaScript, TypeScript, SQL</td>
      <td width="50%" valign="top"><strong>Frontend</strong><br>React.js, Next.js, Tailwind CSS</td>
    </tr>
    <tr>
      <td width="50%" valign="top"><strong>Backend &amp; APIs</strong><br>Node.js, Express.js, FastAPI, REST APIs, GraphQL, WebSockets, Zod</td>
      <td width="50%" valign="top"><strong>Databases &amp; caching</strong><br>PostgreSQL, MongoDB, Redis, pgvector, Drizzle ORM</td>
    </tr>
    <tr>
      <td width="50%" valign="top"><strong>Distributed systems</strong><br>Microservices, Apache Kafka, RabbitMQ, BullMQ, Event-driven Architecture</td>
      <td width="50%" valign="top"><strong>Cloud &amp; infrastructure</strong><br>AWS (EC2, S3, IAM, SES), Docker, Kubernetes, NGINX, Cloudflare (CDN, DNS)</td>
    </tr>
    <tr>
      <td width="50%" valign="top"><strong>DevOps &amp; automation</strong><br>Jenkins, CI/CD, Git, Playwright</td>
      <td width="50%" valign="top"><strong>AI &amp; ML</strong><br>LLMs, Transformers, AI Agents, RAG, vLLM, Embeddings, Fine-tuning (LoRA / QLoRA)</td>
    </tr>
    <tr>
      <td width="50%" valign="top"><strong>Security</strong><br>JWT, Authentication &amp; Authorization</td>
      <td width="50%" valign="top"><strong>CS fundamentals</strong><br>Data Structures &amp; Algorithms, Computer Networks, DBMS, System Design, Data Modeling, Indexing &amp; Query Optimization</td>
    </tr>
  </tbody>
</table>

## Selected projects

### EMC — Autonomous Coding Agent

[**GitHub repository ↗**](https://github.com/indreshbipul/EMC-AI-AGENT)

EMC is an autonomous coding agent built around a central LLM orchestrator that coordinates independent services for memory, embeddings, browser automation, vision, and context compaction. The agent can break down tasks, execute tools, observe the results, and continue working across multiple execution cycles.

- **Agent orchestration:** A framework of 25+ dynamically registered tools with typed contracts, runtime validation, and application-controlled execution.
- **Memory & context:** Persistent semantic, episodic, and behavioral memory using pgvector and confidence-weighted updates, alongside context compaction that preserves tool-call and response boundaries.
- **Execution & debugging:** Isolated Docker sandboxes with browser-based observation through Playwright, allowing the agent to inspect application state, screenshots, and runtime errors.
- **Reliability & control:** Asynchronous background processing, failure-aware retries, and human-in-the-loop permission controls. Stress tests achieved 99.95% job-processing reliability.

**Built with**  
`TypeScript` · `Node.js` · `LLMs` · `PostgreSQL` · `pgvector` · `Drizzle ORM` · `BullMQ` · `Zod` · `Docker` · `Playwright` · `NGINX`

---

### Fantasy Exchange — Real-Time Crypto Trading & AI Platform

[**GitHub repository ↗**](https://github.com/indreshbipul/Fantasy.git)

Fantasy Exchange is a distributed cryptocurrency dashboard and trading platform with a centralized API gateway, live market-data services, wallet and portfolio management, and an asynchronous transaction engine. The platform supports paper trading with weekly virtual funds and a real-trading mode with wallet top-up.

- **Market data:** Persistent upstream WebSocket connections with dynamic per-coin client subscriptions, supported by a FastAPI service that aggregates and normalizes asset metadata.
- **Transaction processing:** Dedicated processing, retry, and notification queues with idempotency-key protection to prevent duplicate transaction effects and distinguish recoverable failures from business errors.
- **Wallet & ledger:** Service-oriented order execution, live price resolution, on-demand wallet provisioning, and an immutable append-only transaction ledger.
- **Infrastructure:** Dockerized services deployed on AWS EC2, using Redis, NGINX, Cloudflare, and Jenkins-based CI/CD.

**In development:** RAG-based market analysis, time-series models, and AI-assisted trading automation.

**Built with**  
`React.js` · `Tailwind CSS` · `Node.js` · `FastAPI` · `WebSockets` · `MongoDB` · `Redis` · `Docker` · `AWS` · `Jenkins` · `NGINX` · `Cloudflare`
