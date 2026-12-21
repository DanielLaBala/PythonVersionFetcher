FROM python:3.13-slim

WORKDIR /opt

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY ./app ./app

ENTRYPOINT ["python", "./app/main.py"]