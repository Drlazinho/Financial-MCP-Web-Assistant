FROM python:3.12-slim

WORKDIR /app

# Instalar dependências necessárias do sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o código
COPY . .

# Dar permissão de execução ao script
RUN chmod +x start.sh

# A porta que o Fly.io vai injetar via ENV
EXPOSE 8080

# Iniciar o servidor duplo
CMD ["./start.sh"]
