# Diagrama de Classes de Uso - Arquitetura do Projeto

## Escopo
Baseado em `app_streamlit.py`, com apoio de `app.py` e `DEPENDENCIAS.md`.

Observacao: o codigo atual e majoritariamente funcional (funcoes), entao o diagrama abaixo representa as **classes arquiteturais logicas** que emergem da implementacao.

## Classes Principais

### 1) StreamlitApp
- **Responsabilidade**: orquestrar a interface, eventos de botoes, chat e painel lateral.
- **Atributos**:
  - `session: SessionStateModel`
  - `config: AppConfig`
  - `rag_service: RAGService`
  - `index_service: FileIndexService`
  - `store_service: StoreService`
- **Metodos**:
  - `render_sidebar()`
  - `render_upload_section()`
  - `render_chat_section()`
  - `render_metrics_panel()`
  - `handle_clear_chat()`

### 2) SessionStateModel
- **Responsabilidade**: encapsular `st.session_state`.
- **Atributos**:
  - `messages: list[ChatMessage]`
  - `store_name: str`
  - `indexed_files: list[str]`
  - `last_grounding: Any | None`
- **Metodos**:
  - `add_user_message(content: str)`
  - `add_assistant_message(content: str)`
  - `clear_chat()`

### 3) AppConfig
- **Responsabilidade**: configuracao de execucao e parametros de modelo.
- **Atributos**:
  - `api_key: str`
  - `model_name: str`
  - `system_prompt: str`
  - `store_mode: str`
- **Metodos**:
  - `load_api_key()`
  - `validate()`

### 4) GenAIClientFactory
- **Responsabilidade**: criar/reutilizar cliente `genai.Client` (cache resource).
- **Metodos**:
  - `get_client(api_key: str) -> GenAIClient`

### 5) StoreService
- **Responsabilidade**: criar ou apontar File Search Store.
- **Metodos**:
  - `create_store(client, display_name: str) -> str`
  - `set_existing_store(store_name: str) -> str`

### 6) FileIndexService
- **Responsabilidade**: fluxo de upload e indexacao de arquivos.
- **Metodos**:
  - `upload_file_to_store(client, uploaded_file, store_name: str)`
  - `wait_for_operation(client, operation, sleep_seconds: int = 2)`

### 7) RAGService
- **Responsabilidade**: consulta RAG com Gemini + File Search.
- **Metodos**:
  - `ask_rag(client, model_name, store_name, system_prompt, user_question) -> tuple[str, Any | None]`

### 8) ChatMessage
- **Responsabilidade**: representar item da conversa.
- **Atributos**:
  - `role: str`
  - `content: str`

## Relacoes Entre Classes
- `StreamlitApp` compoe `SessionStateModel`, `AppConfig`, `StoreService`, `FileIndexService`, `RAGService`.
- `StoreService`, `FileIndexService` e `RAGService` dependem de `GenAIClientFactory` para obter `GenAIClient`.
- `SessionStateModel` agrega varios `ChatMessage`.
- `RAGService` consulta `GoogleFileSearchStore` e `GoogleGeminiAPI` (sistemas externos).

## Sistemas Externos (fora do dominio)
- **GoogleGeminiAPI**: geracao de conteudo (`models.generate_content`).
- **GoogleFileSearchStore**: criacao de store, upload e busca semantica.
- **StreamlitRuntime**: runtime/UI e gestao de sessao.

## Versao Mermaid
Arquivo Mermaid correspondente:
- `diagrama_classe_de_uso.mmd`
