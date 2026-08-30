# Project Context: Financial MCP Web Assistant

## Overview
A specialized domain web application featuring an AI chat interface strictly restricted to finance, investments, and market analysis. It connects to an MCP (Model Context Protocol) server via SSE (Server-Sent Events) to execute persistent CRUD operations on a PostgreSQL database (hosted on Supabase), retrieve real-time market data (`yfinance`), and return structured JSON payloads that dynamically render rich UI components (charts, tables, metric cards) on the frontend.

## Tech Stack
- **Backend / MCP Server:** Python 3.12+, FastMCP, FastAPI, Uvicorn, SQLAlchemy, psycopg2-binary, httpx (Brapi API).
- **Database:** PostgreSQL (Supabase) via `DATABASE_URL`.
- **Frontend:** React 19 / Next.js 15 (App Router), Tailwind CSS, Lucide React, Recharts.
- **Protocol & Hosting:** MCP via SSE (`/sse`), REST orchestrator on Fly.io, Frontend on Vercel.

## Architecture & Data Flow
1. **Frontend (Chat & Dynamic Renderer):** Receives the AI response, intercepts structured payloads containing `tipo_componente`, and renders interactive React components (pie charts, comparison tables, action cards).
2. **Backend Orchestrator (FastAPI):** Implements domain-specific guardrails (rejecting non-financial prompts), manages chat sessions, and routes MCP tool executions.
3. **MCP Server (FastMCP):** Exposes financial management tools via SSE, querying Supabase for portfolio persistence and `Brapi` for real-time market updates.