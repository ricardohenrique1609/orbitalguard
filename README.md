# OrbitalGuard

Dashboard de monitoramento de lixo espacial desenvolvido para a Global Solution 2026, utilizando Flask, Docker e Microsoft Azure.

## Tecnologias utilizadas

- Python
- Flask
- HTML/CSS
- Docker
- Azure CLI
- Azure Container Registry
- Azure Container Instances

## Estrutura do projeto

- app.py
- Dockerfile
- requirements.txt
- templates/index.html

## Execução local com Docker

docker build -t orbitalguard .
docker run --rm -p 5000:5000 orbitalguard

A aplicação fica disponível em:

http://localhost:5000

## Publicação em nuvem

A imagem Docker foi enviada para o Azure Container Registry e publicada no Azure Container Instances com acesso externo via DNS público e porta 5000.
