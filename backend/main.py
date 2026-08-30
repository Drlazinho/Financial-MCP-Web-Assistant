import os
from dotenv import load_dotenv
load_dotenv()

import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
from mcp.client.sse import sse_client
from mcp.client.session import ClientSession

app = FastAPI(title="Financial MCP Orchestrator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_PROMPT = """Você é um assistente financeiro especializado e restrito.
Sua função é EXCLUSIVAMENTE tratar de assuntos relacionados a finanças, investimentos, mercado financeiro, ações e gestão de portfólio.
REGRA CRÍTICA: Se o usuário solicitar ou perguntar sobre QUALQUER outro tópico (como programação, curiosidades, esportes, receitas, etc.), você DEVE recusar a interação imediatamente dizendo: "Desculpe, meu escopo é estritamente financeiro. Como posso ajudar com seus investimentos hoje?".
Sempre que fizer sentido, use as ferramentas disponíveis para consultar ou modificar a carteira do usuário. Não invente dados. Responda de forma concisa. Se a ferramenta retornar um erro, explique o erro educadamente.
"""

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_session"

# O cliente Groq será inicializado apenas se a API Key estiver presente
groq_api_key = os.getenv("GROQ_API_KEY")

@app.get("/health")
def health_check():
    return {"status": "ok"}

async def execute_mcp_tool(tool_name: str, arguments: dict):
    url = "http://localhost:8000/sse"
    try:
        async with sse_client(url) as streams:
            async with ClientSession(streams[0], streams[1]) as session:
                await session.initialize()
                result = await session.call_tool(tool_name, arguments=arguments)
                return result
    except Exception as e:
        print(f"Error calling MCP tool {tool_name}: {e}")
        return None

async def list_mcp_tools():
    url = "http://localhost:8000/sse"
    try:
        async with sse_client(url) as streams:
            async with ClientSession(streams[0], streams[1]) as session:
                await session.initialize()
                response = await session.list_tools()
                return response.tools
    except Exception as e:
        print(f"Error listing MCP tools: {e}")
        return []

@app.post("/api/chat")
async def chat_handler(request: ChatRequest):
    mensagem = request.message.lower()
    
    # Pre-LLM Guardrail
    assuntos_proibidos = ["receita", "futebol", "clima", "jogo", "piada", "codigo", "javascript"]
    if any(palavra in mensagem for palavra in assuntos_proibidos):
        return {
            "role": "assistant",
            "content": "Desculpe, meu escopo é estritamente financeiro. Como posso ajudar com seus investimentos hoje?"
        }
        
    if not groq_api_key:
        return {
            "role": "assistant",
            "content": "A variável de ambiente GROQ_API_KEY não foi definida. Defina-a no terminal onde o backend está rodando para prosseguir."
        }
        
    groq_client = Groq(api_key=groq_api_key)
        
    try:
        mcp_tools = await list_mcp_tools()
        
        # Formatar tools para o padrão OpenAI/Groq
        groq_tools = []
        for tool in mcp_tools:
            groq_tools.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema
                }
            })
            
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": request.message}
        ]
        
        # Chamada ao Groq
        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            tools=groq_tools if groq_tools else None,
            tool_choice="auto"
        )
        
        message = response.choices[0].message
        
        # Se a IA decidiu usar uma ferramenta
        if message.tool_calls:
            tool_call = message.tool_calls[0]
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)
            
            tool_result = await execute_mcp_tool(func_name, func_args)
            
            payload_json = None
            if tool_result and tool_result.content:
                try:
                    text_content = tool_result.content[0].text
                    import ast
                    try:
                        payload_json = json.loads(text_content)
                    except json.JSONDecodeError:
                        payload_json = ast.literal_eval(text_content)
                except Exception as ex:
                    print("Error parsing tool JSON payload:", ex)
                    print("RAW CONTENT WAS:", tool_result.content[0].text if tool_result.content else None)
            
            return {
                "role": "assistant",
                "content": f"Acessei a ferramenta de sistema `{func_name}` para processar sua solicitação.",
                "payload": payload_json
            }
        else:
            return {
                "role": "assistant",
                "content": message.content
            }
            
    except Exception as e:
        return {
            "role": "assistant",
            "content": f"Ocorreu um erro interno de conexão com o Groq ou MCP: {str(e)}"
        }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
