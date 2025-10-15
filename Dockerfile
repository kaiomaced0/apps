# Use uma imagem base oficial do Python
FROM python:3.11-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o arquivo de requirements primeiro (para melhor cache do Docker)
COPY requirements.txt .

# Instala as dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o código da aplicação
COPY . .

# Expõe a porta 5000 (porta padrão do Flask)
EXPOSE 5000

# Define variáveis de ambiente para o Flask
ENV FLASK_APP=spyfall_web.py
ENV FLASK_ENV=production

# Comando para iniciar a aplicação
CMD ["python", "spyfall_web.py"]