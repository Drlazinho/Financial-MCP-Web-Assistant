# Data & Component Schemas

## 1. Database Schema (PostgreSQL / Supabase)

CREATE TABLE IF NOT EXISTS portfolio (
    id SERIAL PRIMARY KEY,
    ticker VARCHAR(20) UNIQUE NOT NULL,
    quantidade NUMERIC(12, 4) NOT NULL,
    preco_medio NUMERIC(12, 2) NOT NULL,
    peso_alvo NUMERIC(5, 2) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

## 2. MCP Tools Input / Output Contract

### adicionar_transacao
- Inputs: ticker (str), quantidade (float), preco_medio (float), peso_alvo (float)
- Output: JSON schema card_metrica

### listar_carteira
- Inputs: None
- Output: JSON schema tabela_comparativa

### atualizar_posicao
- Inputs: ticker (str), nova_quantidade (float), novo_peso_alvo (float)
- Output: JSON schema card_metrica

### deletar_ativo
- Inputs: ticker (str)
- Output: JSON schema card_metrica

### calcular_rebalanceamento_com_banco
- Inputs: aporte (float)
- Output: JSON schema grafico_pizza

## 3. Dynamic UI Payload Signatures

### Component: grafico_pizza
{
  "tipo_componente": "grafico_pizza",
  "titulo": "Alocação Projetada da Carteira",
  "dados": [
    {
      "name": "PETR4.SA",
      "value": 5500.0,
      "percentual_atual": 45.0,
      "percentual_alvo": 50.0,
      "cotas_sugeridas": 15
    }
  ]
}

### Component: tabela_comparativa
{
  "tipo_componente": "tabela_comparativa",
  "titulo": "Posição Atual dos Ativos",
  "dados": [
    {
      "ticker": "VALE3.SA",
      "quantidade": 100.0,
      "preco_medio": 60.50,
      "preco_atual": 62.10,
      "saldo_total": 6210.00,
      "lucro_prejuizo_pct": 2.64,
      "peso_alvo": 30.0
    }
  ]
}

### Component: card_metrica
{
  "tipo_componente": "card_metrica",
  "titulo": "Operação Concluída",
  "dados": [
    {
      "status": "sucesso",
      "mensagem": "Ativo PETR4.SA atualizado com sucesso.",
      "detalhe": "Nova quantidade: 150 cotas"
    }
  ]
}