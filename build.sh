#! /bin/bash

docker buildx build --platform linux/amd64,linux/arm64 -t brunohenriquy/print_server:latest .

docker push brunohenriquy/print_server:latest
