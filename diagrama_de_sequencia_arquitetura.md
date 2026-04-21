# Diagrama de Sequencia da Arquitetura

## Escopo
Baseado em `app_streamlit.py` e validado com `app.py` e `DEPENDENCIAS.md`.

## Participantes
- Usuario
- Streamlit UI (`app_streamlit.py`)
- Session State (`st.session_state`)
- Gemini Client Factory (`get_client`)
- Google File Search Store
- Google Gemini Models API
- Temp File System (`tempfile`)

## Cenario Principal (Fim a Fim)
1. Usuario informa API Key/modelo/store na barra lateral.
2. Streamlit UI obtem/cria cliente Gemini via `get_client`.
3. Usuario salva store (novo ou existente).
4. Streamlit UI cria store no Google File Search (quando modo novo) e salva em `session_state`.
5. Usuario envia arquivos e clica em indexar.
6. Para cada arquivo: UI grava temporario, envia para File Search Store e espera indexacao concluir.
7. UI registra nomes indexados em `session_state`.
8. Usuario envia pergunta no chat.
9. UI valida API Key + store.
10. UI chama `ask_rag` (`generate_content` com tool `file_search`).
11. Gemini consulta File Search Store e retorna resposta + grounding.
12. UI persiste mensagens e evidencias em `session_state` e renderiza no painel.

## Fluxos Alternativos
- Sem API Key: UI retorna erro e interrompe indexacao/pergunta.
- Sem store configurado: UI retorna erro e interrompe indexacao/pergunta.
- Sem arquivos: UI retorna aviso e nao inicia upload.
- Excecao na consulta Gemini: UI mostra erro no chat e nao atualiza grounding util.
- Limpar conversa: UI limpa `messages` e `last_grounding`.

## Versao Mermaid
- `diagrama_de_sequencia_arquitetura.mmd`
