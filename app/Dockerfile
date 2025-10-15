FROM python:3.11-slim

# Crear grupo y usuario 'appuser'
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt 

COPY . .

# Cambiar permisos del directorio de trabajo
RUN chown -R appuser:appuser /app

# Usar el usuario creado
USER appuser

CMD ["python","app.py"]
