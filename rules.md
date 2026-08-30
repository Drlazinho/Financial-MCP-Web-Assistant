# Agent Execution Rules

- **Zero Fluff:** Deliver functional, production-ready code directly. Do not provide tutorials, conversational setups, or pleasantries.
- **Token Optimization:** Write clean, modular, and typed code. Never rewrite an entire file when modifying a small portion; deliver exact file changes or specific functions.
- **Strict Schema Compliance:** Follow the exact table schemas, data types, and JSON signatures defined in `schemas.md`.
- **Domain Guardrails:** Any system prompt or LLM orchestration logic must strictly reject non-financial topics (e.g., general coding, trivia, casual chit-chat) with a standardized domain error message.
- **Sequential Task Execution:** Implement tasks strictly one at a time as structured in `tasks.md`.