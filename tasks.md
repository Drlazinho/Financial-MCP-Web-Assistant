# Implementation Roadmap

- [x] **Task 1: Database Setup & Models (`backend/db.py`)**
  - Implement PostgreSQL connection pooling using SQLAlchemy and `DATABASE_URL`.
  - Create table definitions, migration initialization, and CRUD query helpers.

- [x] **Task 2: FastMCP SSE Server (`backend/mcp_server.py`)**
  - Implement the 5 MCP tools with `Brapi` integration and PostgreSQL operations.
  - Ensure all tool returns strictly match the JSON schemas in `schemas.md`.
  - Expose transport via SSE on port 8000.

- [x] **Task 3: Backend Orchestrator & Guardrails (`backend/main.py`)**
  - Setup FastAPI app, CORS, session routing, and domain system prompt enforcing finance-only interactions.

- [x] **Task 4: Dynamic UI Parser & Components (`frontend/components/`)**
  - Build `DynamicRenderer.tsx`, `PieChartComponent.tsx`, `ComparativeTable.tsx`, and `MetricCard.tsx` using Recharts and Tailwind CSS.

- [x] **Task 5: Frontend Chat Interface (`frontend/app/page.tsx`)**
  - Create chat layout, message state handling, backend connection, and inline dynamic component rendering.

- [x] **Task 6: Cloud Deployment (`Fly.io` & `Vercel`)**
  - Dockerize backend components, configure `fly.toml`, and deploy Next.js with environment variables.