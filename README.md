# Chatbot com Google Gemini (Vertex AI)

Chatbot de linha de comando em Python que usa o modelo Gemini 2.5 Flash do Google, via Vertex AI, com memória de contexto ao longo da conversa.

## O que este projeto demonstra

- Integração com uma API de IA generativa (Google Gemini) em uma aplicação Python real
- Autenticação segura na nuvem usando Application Default Credentials (ADC) via gcloud CLI
- Configuração de um projeto do zero no Google Cloud Platform
- Gerenciamento de ambiente Python com ambientes virtuais (venv)
- Uso do SDK oficial (google-cloud-aiplatform) com estado de conversa (start_chat())

## Como rodar

```bash
python3 -m venv venv-gemini
source venv-gemini/bin/activate
pip install google-cloud-aiplatform google-auth
python3 chatbot.py
```
