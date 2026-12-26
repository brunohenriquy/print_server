#! /bin/bash
set -euo pipefail

VERSION="$(tr -d '[:space:]' < VERSION)"

docker buildx build --platform linux/amd64,linux/arm64 \
  --build-arg VERSION="${VERSION}" \
  -t brunohenriquy/print_server:latest \
  -t "brunohenriquy/print_server:${VERSION}" \
  --push .
