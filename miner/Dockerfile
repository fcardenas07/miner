FROM python:3.11-slim

# Instalar git para poder clonar repositorios
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copiar requerimientos e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código fuente
COPY . .

# Crear carpeta temporal para clones
RUN mkdir -p temp_repos

CMD ["python", "main.py"]