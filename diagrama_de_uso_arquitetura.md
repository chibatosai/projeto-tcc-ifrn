# Diagrama de Uso da Arquitetura

## Escopo
Sistema principal: `app_streamlit.py`  
Arquivos de apoio analisados: `app.py`, `DEPENDENCIAS.md`, `requirements*.txt`.

## Objetivo do Diagrama
Representar como a arquitetura e usada em tempo de execucao: configuracao, indexacao de documentos e consulta RAG com evidencias.

## Elementos Arquiteturais
- **Usuario**: opera a interface Streamlit.
- **App Streamlit (`app_streamlit.py`)**: camada de apresentacao e orquestracao.
- **Session State (`st.session_state`)**: estado da conversa, store e evidencias.
- **Gemini Client (`genai.Client`)**: cliente SDK para API do Google.
- **Google File Search Store**: persistencia e indexacao dos arquivos.
- **Google Gemini Models API**: geracao de respostas com tool `file_search`.
- **Arquivos Locais Temporarios**: etapa de upload de documentos via `tempfile`.

## Fluxo de Uso Principal
1. Usuario informa API Key, modelo e store (novo ou existente).
2. App cria/seleciona o File Search Store.
3. Usuario envia documentos na UI.
4. App grava arquivo temporario e faz upload para o Store.
5. App aguarda conclusao da indexacao.
6. Usuario envia pergunta no chat.
7. App consulta Gemini com `generate_content` + `FileSearch`.
8. App exibe resposta, armazena mensagens e mostra evidencias (grounding).

## Fluxos Alternativos e Validacoes
- API Key ausente: bloqueia indexacao e consulta.
- Store nao configurado: bloqueia indexacao e consulta.
- Nenhum arquivo selecionado: bloqueia indexacao.
- Erro na API: resposta de erro exibida no chat/painel.
- Limpar conversa: remove historico e grounding da sessao.

## Correspondencia com o Codigo
- `get_api_key`, `get_client`: bootstrap de configuracao e cliente.
- `create_store`: criacao de store.
- `upload_file_to_store`, `wait_for_operation`: pipeline de indexacao.
- `ask_rag`: consulta ao modelo com File Search.
- `st.session_state`: persistencia de mensagens, store, arquivos e evidencias.

## Versao Mermaid
- `diagrama_de_uso_arquitetura.mmd`
