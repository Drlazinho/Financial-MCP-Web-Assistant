#!/bin/bash
# Iniciar o MCP Server em segundo plano (background)
python mcp_server.py &
# Iniciar o FastAPI Orchestrator em primeiro plano (foreground)
python main.py
