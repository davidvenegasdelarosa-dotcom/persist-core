FROM python:3.12-slim

WORKDIR /app

#Instalamos las dependencias de python del fichero requirements.txt
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

#Una vez instaladas las dependencias necesarias, copiamos el codigo de la aplicacion
COPY ./app ./app

#Creamos el directorio para los datos persistentes
RUN mkdir -p /app/data

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
