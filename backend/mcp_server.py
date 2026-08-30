import os
import httpx
from fastmcp import FastMCP
from typing import Dict, Any

from db import (
    SessionLocal, 
    create_portfolio_item, 
    get_all_portfolio_items, 
    update_portfolio_item, 
    delete_portfolio_item,
    get_portfolio_item
)

mcp = FastMCP("Financial Web Assistant")

def _get_current_price(ticker: str) -> float:
    try:
        token = os.getenv("BRAPI_TOKEN", "")
        if not token:
            print("AVISO: BRAPI_TOKEN nao definido.")
            return 0.0
            
        clean_ticker = ticker.upper()
        if clean_ticker.endswith(".SA"):
            clean_ticker = clean_ticker[:-3]

        url = f"https://brapi.dev/api/v2/stocks/quote?symbols={clean_ticker}"
        headers = {"Authorization": f"Bearer {token}"}
        
        with httpx.Client(timeout=10.0) as client:
            response = client.get(url, headers=headers)
            if response.status_code == 200:
                json_data = response.json()
                if "results" in json_data and len(json_data["results"]) > 0:
                    # In API v2, the payload is inside results[0]["data"]
                    stock_data = json_data["results"][0].get("data", {})
                    price = stock_data.get("regularMarketPrice")
                    if price is not None:
                        return float(price)
    except Exception as e:
        print(f"Erro ao buscar preco de {ticker} na Brapi:", e)
    return 0.0

@mcp.tool()
def adicionar_transacao(ticker: str, quantidade: float, peso_alvo: float = 0.0, preco_medio: float = 0.0) -> Dict[str, Any]:
    db = SessionLocal()
    try:
        item = get_portfolio_item(db, ticker)
        if item:
            return {
                "tipo_componente": "card_metrica",
                "titulo": "Erro na Operacao",
                "dados": [{
                    "status": "erro",
                    "mensagem": f"Ativo {ticker} ja existe na carteira.",
                    "detalhe": "Use atualizar_posicao para modificar."
                }]
            }
        
        if preco_medio <= 0.0:
            preco_medio = _get_current_price(ticker)
            if preco_medio <= 0.0:
                return {
                    "tipo_componente": "card_metrica",
                    "titulo": "Erro na Operacao",
                    "dados": [{
                        "status": "erro",
                        "mensagem": f"Nao foi possivel buscar o preco atual de {ticker}.",
                        "detalhe": "Tente informar o preco manualmente."
                    }]
                }
        
        create_portfolio_item(db, ticker, quantidade, preco_medio, peso_alvo)
        
        return {
            "tipo_componente": "card_metrica",
            "titulo": "Operacao Concluida",
            "dados": [{
                "status": "sucesso",
                "mensagem": f"Ativo {ticker} adicionado com sucesso.",
                "detalhe": f"Quantidade: {quantidade} cotas a R${preco_medio:.2f}"
            }]
        }
    finally:
        db.close()

@mcp.tool()
def listar_carteira() -> Dict[str, Any]:
    db = SessionLocal()
    try:
        items = get_all_portfolio_items(db)
        dados = []
        for item in items:
            preco_atual = _get_current_price(item.ticker)
            saldo_total = float(item.quantidade) * preco_atual
            
            custo_total = float(item.quantidade) * float(item.preco_medio)
            lucro_prejuizo_pct = 0.0
            if custo_total > 0:
                lucro_prejuizo_pct = ((saldo_total - custo_total) / custo_total) * 100
                
            dados.append({
                "ticker": item.ticker,
                "quantidade": float(item.quantidade),
                "preco_medio": float(item.preco_medio),
                "preco_atual": round(preco_atual, 2),
                "saldo_total": round(saldo_total, 2),
                "lucro_prejuizo_pct": round(lucro_prejuizo_pct, 2),
                "peso_alvo": float(item.peso_alvo)
            })
            
        return {
            "tipo_componente": "tabela_comparativa",
            "titulo": "Posicao Atual dos Ativos",
            "dados": dados
        }
    finally:
        db.close()

@mcp.tool()
def atualizar_posicao(ticker: str, nova_quantidade: float, novo_peso_alvo: float) -> Dict[str, Any]:
    db = SessionLocal()
    try:
        item = update_portfolio_item(db, ticker, nova_quantidade, novo_peso_alvo)
        if not item:
            return {
                "tipo_componente": "card_metrica",
                "titulo": "Erro na Operacao",
                "dados": [{
                    "status": "erro",
                    "mensagem": f"Ativo {ticker} nao encontrado.",
                    "detalhe": "Verifique o ticker informado."
                }]
            }
            
        return {
            "tipo_componente": "card_metrica",
            "titulo": "Operacao Concluida",
            "dados": [{
                "status": "sucesso",
                "mensagem": f"Ativo {ticker} atualizado com sucesso.",
                "detalhe": f"Nova quantidade: {nova_quantidade} cotas"
            }]
        }
    finally:
        db.close()

@mcp.tool()
def deletar_ativo(ticker: str) -> Dict[str, Any]:
    """
    Remove, apaga, limpa ou tira um ativo (cota, ação, FII) da carteira do usuário.
    Acione esta ferramenta sempre que o usuário pedir para remover, limpar, apagar ou tirar um ativo.
    """
    db = SessionLocal()
    try:
        success = delete_portfolio_item(db, ticker)
        if success:
            return {
                "tipo_componente": "card_metrica",
                "titulo": "Operacao Concluida",
                "dados": [{
                    "status": "sucesso",
                    "mensagem": f"Ativo {ticker} removido da carteira.",
                    "detalhe": "Operacao finalizada"
                }]
            }
        else:
            return {
                "tipo_componente": "card_metrica",
                "titulo": "Erro na Operacao",
                "dados": [{
                    "status": "erro",
                    "mensagem": f"Ativo {ticker} nao encontrado.",
                    "detalhe": "Nenhuma alterao realizada"
                }]
            }
    finally:
        db.close()

@mcp.tool()
def calcular_rebalanceamento_com_banco(aporte: float) -> Dict[str, Any]:
    db = SessionLocal()
    try:
        items = get_all_portfolio_items(db)
        if not items:
            return {
                "tipo_componente": "grafico_pizza",
                "titulo": "Alocacao Projetada da Carteira",
                "dados": []
            }

        ativos = []
        patrimonio_atual = 0.0
        
        for item in items:
            preco_atual = _get_current_price(item.ticker)
            if preco_atual <= 0:
                continue
                
            saldo = float(item.quantidade) * preco_atual
            patrimonio_atual += saldo
            ativos.append({
                "ticker": item.ticker,
                "preco_atual": preco_atual,
                "quantidade": float(item.quantidade),
                "saldo_atual": saldo,
                "peso_alvo": float(item.peso_alvo)
            })

        patrimonio_projetado = patrimonio_atual + aporte
        
        # Calcular percentuais atuais
        for ativo in ativos:
            ativo["percentual_atual"] = (ativo["saldo_atual"] / patrimonio_atual * 100) if patrimonio_atual > 0 else 0
            
            # Calcular quanto deveria ter idealmente
            saldo_ideal = (ativo["peso_alvo"] / 100.0) * patrimonio_projetado
            diferenca = saldo_ideal - ativo["saldo_atual"]
            
            # Apenas compramos, nunca vendemos no rebalanceamento padro com aporte
            cotas_comprar = max(0, int(diferenca // ativo["preco_atual"]))
            ativo["cotas_sugeridas"] = cotas_comprar
            
            # Novo valor projetado da posio
            ativo["novo_saldo"] = ativo["saldo_atual"] + (cotas_comprar * ativo["preco_atual"])

        # Recalcular patrimnio projetado real (devido ao arredondamento das cotas)
        patrimonio_projetado_real = sum(a["novo_saldo"] for a in ativos)
        
        dados = []
        for ativo in ativos:
            dados.append({
                "name": ativo["ticker"],
                "value": round(ativo["novo_saldo"], 2),
                "percentual_atual": round(ativo["percentual_atual"], 2),
                "percentual_alvo": round(ativo["peso_alvo"], 2),
                "cotas_sugeridas": ativo["cotas_sugeridas"]
            })
            
        return {
            "tipo_componente": "grafico_pizza",
            "titulo": f"Alocacao Projetada (Aporte: R${aporte:.2f})",
            "dados": dados
        }
    finally:
        db.close()

def _get_multiple_prices(tickers: list[str]) -> Dict[str, float]:
    prices = {}
    try:
        token = os.getenv("BRAPI_TOKEN", "")
        if not token:
            print("AVISO: BRAPI_TOKEN nao definido.")
            return prices
            
        clean_tickers = []
        for t in tickers:
            clean_ticker = t.upper().strip()
            if clean_ticker.endswith(".SA"):
                clean_ticker = clean_ticker[:-3]
            if clean_ticker:
                clean_tickers.append(clean_ticker)
                
        if not clean_tickers:
            return prices

        headers = {"Authorization": f"Bearer {token}"}
        
        with httpx.Client(timeout=10.0) as client:
            for symbol in clean_tickers:
                try:
                    url = f"https://brapi.dev/api/v2/stocks/quote?symbols={symbol}"
                    response = client.get(url, headers=headers)
                    if response.status_code == 200:
                        json_data = response.json()
                        if "results" in json_data:
                            for item in json_data["results"]:
                                ticker = item.get("symbol", "")
                                stock_data = item.get("data", {})
                                price = stock_data.get("regularMarketPrice")
                                if ticker and price is not None:
                                    prices[ticker.upper()] = float(price)
                except Exception as inner_e:
                    print(f"Erro ao buscar {symbol}:", inner_e)
                    
    except Exception as e:
        print(f"Erro ao buscar multiplos precos na Brapi:", e)
    return prices

@mcp.tool()
def consultar_cotacoes(tickers: str) -> Dict[str, Any]:
    # Aceita tickers separados por virgula
    ticker_list = [t.strip() for t in tickers.split(",") if t.strip()]
    
    if not ticker_list:
        return {
            "tipo_componente": "card_metrica",
            "titulo": "Erro na Consulta",
            "dados": [{
                "status": "erro",
                "mensagem": "Nenhum ticker fornecido.",
                "detalhe": "Forneca pelo menos um ticker (ex: PETR4,VALE3)."
            }]
        }
        
    prices = _get_multiple_prices(ticker_list)
    
    dados = []
    for t in ticker_list:
        clean_t = t.upper()
        if clean_t.endswith(".SA"):
            clean_t = clean_t[:-3]
            
        preco = prices.get(clean_t, 0.0)
        if preco > 0:
            dados.append({
                "status": "sucesso",
                "mensagem": f"{clean_t}: R$ {preco:.2f}",
                "detalhe": "Consulta via Brapi"
            })
        else:
            dados.append({
                "status": "erro",
                "mensagem": f"{clean_t}: Nao encontrado",
                "detalhe": "Ativo indisponivel ou invalido"
            })
            
    return {
        "tipo_componente": "card_metrica",
        "titulo": "Cotacoes Solicitadas",
        "dados": dados
    }

if __name__ == "__main__":
    mcp.run(transport="sse", port=8000)
