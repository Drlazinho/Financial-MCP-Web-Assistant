# Financial MCP Web Assistant 🚀

Um assistente financeiro inteligente e autônomo, projetado para gerenciar carteiras de investimentos, consultar cotações em tempo real e calcular rebalanceamentos automáticos. O projeto utiliza o estado da arte em agentes de IA (Agentic LLMs) integrados ao protocolo **MCP (Model Context Protocol)**, permitindo que a Inteligência Artificial tome decisões e execute ações em um ambiente seguro e controlado.

---

## 🎯 Objetivo do Projeto
O objetivo principal é simplificar a gestão de investimentos. Em vez de preencher planilhas complexas, o usuário pode simplesmente conversar com o assistente em linguagem natural. A IA entende a intenção, consulta dados do mercado brasileiro em tempo real, gerencia um banco de dados de portfólio na nuvem e devolve as informações renderizadas em componentes visuais bonitos e dinâmicos (Tabelas, Gráficos e Cards).

---

## 🏗️ Arquitetura
A arquitetura é dividida em três pilares principais, baseada no padrão **Orchestrator-Worker** via MCP:

1. **Frontend (UI Dinâmica):** Interface web onde o usuário interage. Envia mensagens e renderiza dinamicamente os componentes visuais que o backend retorna.
2. **Orquestrador FastAPI (Backend):** Atua como o "cérebro central". Ele recebe a mensagem do usuário, descobre quais ferramentas estão disponíveis no Servidor MCP, empacota tudo e envia para a IA (Groq). Se a IA decidir usar uma ferramenta, o orquestrador faz a ponte.
3. **Servidor FastMCP (Worker):** Um servidor separado rodando o protocolo MCP. Ele contém a lógica de negócios (as ferramentas/tools). É ele quem fala com o Banco de Dados e com a API de mercado, garantindo que a IA nunca tenha acesso direto a credenciais sensíveis ou execute códigos arbitrários.

---

## ⚠️ Limitações Atuais (MVP)
Como este projeto se encontra em sua primeira versão (MVP), **não existe sistema de autenticação ou login**. 
Isso significa que:
- O banco de dados gerencia **apenas uma carteira global** no momento.
- Se o projeto for hospedado publicamente, **qualquer pessoa que acessar o link poderá visualizar e alterar os ativos da carteira**.
- Funcionalidades de multi-usuário (autenticação via JWT/Supabase Auth) estão mapeadas para implementações futuras.

---

## 🛠️ Tecnologias Utilizadas

### Frontend
- **Next.js & React:** Framework de renderização veloz.
- **Tailwind CSS:** Para estilização moderna e responsiva.
- **Recharts & Lucide React:** Para renderização de gráficos de pizza e ícones.

### Backend & Infraestrutura
- **Python 3.12:** Linguagem principal do backend.
- **FastAPI & Uvicorn:** Criação do Orquestrador e endpoints de chat.
- **FastMCP:** Biblioteca moderna para implementar o *Model Context Protocol* sobre SSE (Server-Sent Events).
- **SQLAlchemy:** ORM para manipulação do banco de dados.
- **Docker & Fly.io:** Preparado para conteinerização e deploy na nuvem.
- **Vercel:** Hospedagem do frontend.

---

## 🔌 APIs Utilizadas

### 1. Groq API
- **Objetivo:** Fornecer o motor de Inteligência Artificial (LLM) de altíssima velocidade.
- **Como funciona:** O orquestrador usa o Groq (modelo especializado) para ler o *prompt* do usuário, analisar as *tools* disponíveis no MCP e decidir, de forma autônoma, qual ferramenta acionar e com quais parâmetros.

### 2. Brapi (brapi.dev)
- **Objetivo:** Fornecer cotações em tempo real de ativos do mercado financeiro brasileiro (B3).
- **Como funciona:** A API oficial (v2) é chamada pelo Servidor MCP toda vez que o usuário pede o preço de uma ação/FII ou quando um rebalanceamento de carteira precisa ser calculado com base no valor de mercado atual do ativo.

### 3. Supabase (PostgreSQL)
- **Objetivo:** Persistência de dados na nuvem.
- **Como funciona:** Armazena a carteira de investimentos do usuário de forma relacional, mantendo o controle de Tickers, Quantidades, Preço Médio e Pesos Alvo.

---

## 💡 Exemplos de Uso

Abaixo estão 20 exemplos práticos de como interagir com o Assistente Financeiro pelo chat. Você pode usar linguagem natural sem se preocupar com a exatidão das palavras!

### Adicionar Ativos
1. *"Adicione 20 cotas do ROXO34 na minha carteira."* (A IA buscará o preço atual automaticamente)
2. *"Comprei 100 cotas de PETR4 com preço médio de R$ 35,50 e quero que o peso alvo dela seja de 15%."*
3. *"Gostaria de adicionar 50 cotas de TAEE11 na carteira, considerando o valor atual de mercado, com alvo de 5%."*
4. *"Inclua o fundo MXRF11 nos meus investimentos. Tenho 250 cotas, preço médio 10,20 e alvo 10%."*

### Consultar Cotações (Tempo Real)
5. *"Qual a cotação atual da VALE3?"*
6. *"Gostaria de saber os preços atuais de PETR4, BBDC4 e MXRF11."*
7. *"Como está o preço do ITUB4 agora?"*
8. *"Consulte as cotações da WEGE3 e da TAEE11 para mim, por favor."*

### Ver a Carteira
9. *"Mostre a minha carteira de investimentos."*
10. *"Liste todos os ativos que eu tenho na carteira no momento."*
11. *"Como está a minha alocação atual de ações? Estou no lucro ou prejuízo?"*
12. *"Exiba a tabela completa da minha carteira com os saldos atualizados."*

### Atualizar Posições
13. *"Atualize a minha posição de VALE3 para 150 cotas com alvo de 20%."*
14. *"Mude o peso alvo de PETR4 para 10% e a quantidade para 200 cotas."*
15. *"Fiz uma nova compra de WEGE3, agora tenho 300 cotas. O alvo subiu para 25%."*

### Rebalanceamento e Aportes
16. *"Tenho R$ 5.000 para aportar hoje, como devo distribuir na minha carteira?"*
17. *"Faça um rebalanceamento com um aporte de 10.000 reais."*
18. *"Se eu aportar 2.000 reais hoje, quantas cotas de cada ativo o sistema sugere que eu compre?"*
19. *"Quero ver como fica minha alocação (gráfico de pizza) se eu investir mais R$ 1.500."*

### Remover Ativos
20. *"Remova o ativo WEGE3 da minha carteira, acabei de zerar a posição."*
21. *"Apague o fundo imobiliário MXRF11 dos meus investimentos."*
22. *"Limpe a ação BBDC4, não quero mais acompanhar ela."*
23. *"Tire o ativo ROXO34 do meu portfólio, por favor."*

---
*Desenvolvido com 💚 usando Next.js, FastMCP e Groq.*
