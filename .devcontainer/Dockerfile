FROM mcr.microsoft.com/devcontainers/python:3-3.14-bookworm
#WORKDIR /workspace
#COPY . .
#RUN npm install
RUN apt-get update && apt-get install -y dnsutils
RUN pip3 install --no-cache-dir uv pytest ruff
