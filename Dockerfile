# Dockerfile del Motor Base 9
FROM python:3.11-slim

LABEL maintainer="J. Inostroza P."
LABEL description="Motor Matemático Base 9 - Sistema Helicoidal"

WORKDIR /app

# Copiar archivos del proyecto
COPY pyproject.toml README.md ./
COPY base9/ ./base9/
COPY api/ ./api/
COPY app.py ./

# Instalar dependencias
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e .

# Exponer puertos
EXPOSE 8000 8501

# Comando por defecto: API REST
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]