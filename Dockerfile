FROM python:3.12-slim

ARG VERSION=1.0.0
LABEL org.opencontainers.image.version="${VERSION}" \
      org.opencontainers.image.source="https://github.com/brunohenriquy/print_server"

WORKDIR /app

COPY VERSION server.py .

RUN apt update && \
    apt install -y cups-client libcups2-dev python3-pip gcc && \
    pip install flask pycups && \
    apt clean && rm -rf /var/lib/apt/lists/*

EXPOSE 5000

CMD ["python", "server.py"]
