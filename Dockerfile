FROM python:3.12-slim

WORKDIR /app

COPY server.py .

RUN apt update && \
    apt install -y cups-client libcups2-dev python3-pip gcc && \
    pip install flask pycups && \
    apt clean && rm -rf /var/lib/apt/lists/*

EXPOSE 5000

CMD ["python", "server.py"]
