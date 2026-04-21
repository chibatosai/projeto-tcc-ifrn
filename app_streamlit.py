import os
import time
import tempfile
from typing import Optional, Any

import streamlit as st
from google import genai
from google.genai import types


st.set_page_config(
    page_title="RAG com Gemini + Google File Search",
    page_icon="📚",
    layout="wide",
)


# ----------------------------
# Helpers
# ----------------------------
def get_api_key() -> str:
    try:
        secret_key = st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        secret_key = ""
    return secret_key or os.getenv("GOOGLE_API_KEY", "")


@st.cache_resource(show_spinner=False)
def get_client(api_key: str):
    return genai.Client(api_key=api_key)


def wait_for_operation(client: genai.Client, operation: Any, sleep_seconds: int = 2):
    while not operation.done:
        time.sleep(sleep_seconds)
        operation = client.operations.get(operation)
    return operation


def create_store(client: genai.Client, display_name: str) -> str:
    store = client.file_search_stores.create(
        config={"display_name": display_name}
    )
    return store.name


def upload_file_to_store(client: genai.Client, uploaded_file, store_name: str) -> None:
    suffix = os.path.splitext(uploaded_file.name)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getbuffer())
        tmp_path = tmp.name

    try:
        operation = client.file_search_stores.upload_to_file_search_store(
            file=tmp_path,
            file_search_store_name=store_name,
            config={"display_name": uploaded_file.name},
        )
        wait_for_operation(client, operation)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def ask_rag(
    client: genai.Client,
    model_name: str,
    store_name: str,
    system_prompt: str,
    user_question: str,
) -> tuple[str, Optional[Any]]:
    response = client.models.generate_content(
        model=model_name,
        contents=[
            types.Part(text=system_prompt),
            types.Part(text=user_question),
        ],
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    file_search=types.FileSearch(
                        file_search_store_names=[store_name]
                    )
                )
            ]
        ),
    )

    grounding = None
    try:
        grounding = response.candidates[0].grounding_metadata
    except Exception:
        grounding = None

    return response.text, grounding


# ----------------------------
# Session state
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "store_name" not in st.session_state:
    st.session_state.store_name = ""

if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []

if "last_grounding" not in st.session_state:
    st.session_state.last_grounding = None


# ----------------------------
# Header
# ----------------------------
st.title("📚 Assistente RAG com Gemini")
st.caption("Faça upload dos arquivos, indexe no Google File Search e converse com a sua base de conhecimento.")


# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:
    st.header("Configurações")

    api_key = st.text_input(
        "Google API Key",
        value=get_api_key(),
        type="password",
        help="Pode vir de st.secrets ou variável de ambiente GOOGLE_API_KEY.",
    )

    model_name = st.text_input(
        "Modelo Gemini",
        value="gemini-2.5-flash",
    )

    store_mode = st.radio(
        "Store",
        ["Criar novo store", "Usar store existente"],
    )

    if store_mode == "Criar novo store":
        store_display_name = st.text_input("Nome do store", value="documentos-leis")
    else:
        store_display_name = ""
        existing_store = st.text_input(
            "Nome técnico do store",
            value=st.session_state.store_name,
            placeholder="Ex.: fileSearchStores/abc123",
        )

    if st.button("Salvar store", use_container_width=True):
        if not api_key:
            st.error("Informe a Google API Key.")
        else:
            try:
                client = get_client(api_key)
                if store_mode == "Criar novo store":
                    st.session_state.store_name = create_store(client, store_display_name)
                else:
                    st.session_state.store_name = existing_store.strip()
                st.success("Store configurado com sucesso.")
            except Exception as e:
                st.error(f"Erro ao configurar store: {e}")

    st.info(f"Store atual: {st.session_state.store_name or 'não configurado'}")

    st.subheader("Prompt do sistema")
    system_prompt = st.text_area(
        "Defina o comportamento do assistente",
        value="Você é um especialista na Lei Geral de Licitações 14.133/2021. Responda sempre em português do Brasil, de forma clara, objetiva e fiel aos documentos pesquisados. Se a resposta não estiver nos arquivos, diga isso explicitamente.",
        height=180,
    )

    if st.button("Limpar conversa", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_grounding = None
        st.rerun()


# ----------------------------
# Main layout
# ----------------------------
col1, col2 = st.columns([2.3, 1])

with col1:
    st.subheader("1) Envie e indexe seus documentos")
    uploaded_files = st.file_uploader(
        "Selecione PDFs, DOCX, TXT ou outros arquivos compatíveis",
        accept_multiple_files=True,
    )

    if st.button("Indexar arquivos", type="primary"):
        if not api_key:
            st.error("Informe a Google API Key.")
        elif not st.session_state.store_name:
            st.error("Configure um File Search Store antes de indexar.")
        elif not uploaded_files:
            st.warning("Selecione ao menos um arquivo.")
        else:
            client = get_client(api_key)
            progress = st.progress(0)
            total = len(uploaded_files)

            try:
                for i, file in enumerate(uploaded_files, start=1):
                    upload_file_to_store(client, file, st.session_state.store_name)
                    st.session_state.indexed_files.append(file.name)
                    progress.progress(i / total)
                st.success("Arquivos indexados com sucesso.")
            except Exception as e:
                st.error(f"Erro durante a indexação: {e}")

    if st.session_state.indexed_files:
        st.markdown("**Arquivos indexados nesta sessão:**")
        for file_name in st.session_state.indexed_files:
            st.markdown(f"- {file_name}")

    st.divider()
    st.subheader("2) Converse com o RAG")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_question = st.chat_input("Digite sua pergunta sobre os documentos...")

    if user_question:
        st.session_state.messages.append({"role": "user", "content": user_question})
        with st.chat_message("user"):
            st.markdown(user_question)

        if not api_key:
            answer = "Informe a Google API Key na barra lateral para continuar."
            grounding = None
        elif not st.session_state.store_name:
            answer = "Configure ou crie um File Search Store antes de fazer perguntas."
            grounding = None
        else:
            with st.chat_message("assistant"):
                with st.spinner("Consultando documentos..."):
                    try:
                        client = get_client(api_key)
                        answer, grounding = ask_rag(
                            client=client,
                            model_name=model_name,
                            store_name=st.session_state.store_name,
                            system_prompt=system_prompt,
                            user_question=user_question,
                        )
                        st.markdown(answer)
                    except Exception as e:
                        answer = f"Erro ao consultar o Gemini: {e}"
                        grounding = None
                        st.error(answer)

            st.session_state.last_grounding = grounding

        st.session_state.messages.append({"role": "assistant", "content": answer})

with col2:
    st.subheader("Painel do projeto")
    st.metric("Mensagens", len(st.session_state.messages))
    st.metric("Arquivos indexados", len(st.session_state.indexed_files))

    st.divider()
    st.subheader("Evidências")
    if st.session_state.last_grounding:
        st.json(st.session_state.last_grounding)
    else:
        st.caption("As evidências da última resposta aparecerão aqui.")

    st.divider()
    st.subheader("Como usar")
    st.markdown(
        """
1. Informe sua Google API Key.
2. Crie ou reutilize um File Search Store.
3. Faça upload dos documentos.
4. Clique em **Indexar arquivos**.
5. Pergunte normalmente no chat.
        """
    )
