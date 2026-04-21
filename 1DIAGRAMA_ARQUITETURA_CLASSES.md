# 🏛️ Diagrama de Arquitetura de Classes - TCC IFRN
## Sistema RAG com Gemini + Google File Search

---

## 📐 Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CAMADA DE APRESENTAÇÃO                      │
│                      (Streamlit Web Interface)                       │
├─────────────────────────────────────────────────────────────────────┤
│  ComponentePrincipal: UIStreamlitApp                                │
│  ├─ Título: "RAG com Gemini + Google File Search"                  │
│  ├─ Componentes de UI:                                              │
│  │  ├─ File Upload Widget                                           │
│  │  ├─ Text Input (Pergunta do usuário)                             │
│  │  ├─ System Prompt Input                                          │
│  │  └─ Response Display                                             │
│  └─ Estado (Session State Management)                               │
└─────────────────────────────────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    CAMADA DE LÓGICA DE NEGÓCIO                      │
│               (Business Logic & Orchestration Layer)                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ RAGOrchestrator (Orquestrador Principal)                     │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │ Responsabilidades:                                            │  │
│  │  • Coordenar fluxo de Upload → Indexação → Query            │  │
│  │  • Gerenciar ciclo de vida do File Search Store             │  │
│  │  • Orquestrar chamadas às APIs do Gemini                    │  │
│  │  • Tratamento de Erros e Fallbacks                          │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ FileIndexer (Indexador de Documentos)                        │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │ Métodos:                                                      │  │
│  │  • create_file_search_store(display_name: str): str        │  │
│  │  • upload_file_to_store(file, store_name): None            │  │
│  │  • wait_for_operation(operation): Operation                │  │
│  │  • validate_file_format(file): bool                         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ QueryProcessor (Processador de Consultas)                   │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │ Métodos:                                                      │  │
│  │  • ask_rag(model: str, store_name: str, ...): (str, Grounding) │
│  │  • build_prompt(system_prompt, query): ContentPart[]       │  │
│  │  • parse_grounding_metadata(metadata): dict                │  │
│  │  • extract_citations(grounding): []                         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │ CredentialManager (Gerenciador de Credenciais)              │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │ Métodos:                                                      │  │
│  │  • get_api_key(): str                                        │  │
│  │  • validate_api_key(key: str): bool                         │  │
│  │  • load_from_env(): str                                      │  │
│  │  • load_from_secrets(): str                                  │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    CAMADA DE INTEGRAÇÃO EXTERNA                     │
│               (External APIs & Service Integration)                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────────────────────────────┐                       │
│  │  GoogleGenaiClient (Cliente Google GenAI)│                       │
│  ├──────────────────────────────────────────┤                       │
│  │  Wrapper: genai.Client                   │                       │
│  │  API Key Management                       │                       │
│  │  Connection Pooling                       │                       │
│  │  Retry Logic                              │                       │
│  └──────────────────────────────────────────┘                       │
│                        ▼                                             │
│  ┌──────────────────────────────────────────┐                       │
│  │   GeminiModel (Modelo de IA)             │                       │
│  ├──────────────────────────────────────────┤                       │
│  │  Model ID: "gemini-2.5-flash"            │                       │
│  │  Language: Multi-lingual                  │                       │
│  │  Capabilities:                            │                       │
│  │   • Compreensão de Texto                 │                       │
│  │   • Análise de Documentos (RAG)          │                       │
│  │   • Geração de Respostas                 │                       │
│  └──────────────────────────────────────────┘                       │
│                        ▼                                             │
│  ┌──────────────────────────────────────────┐                       │
│  │ FileSearchStore (Armazenamento Indexado) │                       │
│  ├──────────────────────────────────────────┤                       │
│  │  Type: Vector/Semantic Search Index      │                       │
│  │  Documents: PDFs sobre Lei 14.133/2021  │                       │
│  │  Indexing: Automático via Google         │                       │
│  │  Query: Busca Semântica                  │                       │
│  └──────────────────────────────────────────┘                       │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    CAMADA DE PERSISTÊNCIA                           │
│                  (Data Storage & Management)                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────────────────────────────┐                       │
│  │ EnvironmentManager                       │                       │
│  ├──────────────────────────────────────────┤                       │
│  │ Fonte: .env file                         │                       │
│  │ Variáveis:                               │                       │
│  │  • GOOGLE_API_KEY                        │                       │
│  │  • STORE_IDENTIFIERS                     │                       │
│  └──────────────────────────────────────────┘                       │
│                                                                       │
│  ┌──────────────────────────────────────────┐                       │
│  │ SecretManager (Streamlit Secrets)        │                       │
│  ├──────────────────────────────────────────┤                       │
│  │ Local: .streamlit/secrets.toml           │                       │
│  │ Cloud: Streamlit Cloud Secrets           │                       │
│  └──────────────────────────────────────────┘                       │
│                                                                       │
│  ┌──────────────────────────────────────────┐                       │
│  │ UploadedFilesBuffer                      │                       │
│  ├──────────────────────────────────────────┤                       │
│  │ Meio: Memória Temp / Arquivo Temp        │                       │
│  │ Ciclo de Vida: Request-Scoped            │                       │
│  └──────────────────────────────────────────┘                       │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Fluxo de Dados Principal

### 1️⃣ **Upload e Indexação de Documentos**

```
Usuário Carrega PDF
        │
        ▼
┌────────────────────────────┐
│ UIStreamlitApp             │
│ • File Upload Widget       │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ RAGOrchestrator            │
│ • process_upload()         │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ FileIndexer                │
│ • create_file_search_store │
│ • upload_file_to_store     │
│ • wait_for_operation       │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ GoogleGenaiClient          │
│ • file_search_stores.      │
│   upload_to_file_search    │
│   _store()                 │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ FileSearchStore            │
│ ✅ Documento Indexado      │
└────────────────────────────┘
```

### 2️⃣ **Processamento de Consulta (Query)**

```
Usuário Digita Pergunta
        │
        ▼
┌────────────────────────────┐
│ UIStreamlitApp             │
│ • Text Input Field         │
│ • System Prompt            │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ RAGOrchestrator            │
│ • process_query()          │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ QueryProcessor             │
│ • ask_rag()                │
│ • build_prompt()           │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ GoogleGenaiClient          │
│ • models.generate_content()│
│ Com Tool: FileSearch       │
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ GeminiModel                │
│ • Recupera contexto do     │
│   FileSearchStore          │
│ • Gera resposta RAG        │
│ • Fornece Grounding Metadata
└────────────────────────────┘
        │
        ▼
┌────────────────────────────┐
│ UIStreamlitApp             │
│ • Exibe resposta           │
│ • Mostra fontes/citações   │
└────────────────────────────┘
```

---

## 📊 Diagrama de Relacionamentos Entre Classes

```
┌──────────────────────────────┐
│   UIStreamlitApp             │ ◄──┐
├──────────────────────────────┤    │
│ - config: PageConfig         │    │
│ - session_state: dict        │    │
│ - components: List           │    │
├──────────────────────────────┤    │
│ + render_ui(): None          │    │
│ + handle_upload(): None      │    │
│ + handle_query(): None       │    │
│ + display_response(): None   │    │
└──────────────────────────────┘    │ "usa & orquestra"
         │                           │
         │ "delega para"             │
         │                           │
         ▼                           │
┌──────────────────────────────────────────────┐
│      RAGOrchestrator                         │◄┐
├──────────────────────────────────────────────┤ │
│ - file_indexer: FileIndexer                │ │ "compõe"
│ - query_processor: QueryProcessor          │ │
│ - genai_client: GoogleGenaiClient          │ │
│ - credential_mgr: CredentialManager        │ │
├──────────────────────────────────────────────┤ │
│ + process_upload(file): str                │ │
│ + process_query(query, prompt): (str, dict)│ │
│ + initialize_client(): bool                │ │
│ + cleanup_resources(): None                │ │
└──────────────────────────────────────────────┘ │
          │                 │                    │
          │ "usa"           │ "usa"              │
          │                 │                    │
    ┌─────▼────┐      ┌─────▼──────────┐        │
    │FileIndexer│      │QueryProcessor  │        │
    ├─────────────────────────────────┤ │        │
    │- client: GoogleGenaiClient      │ │        │
    │- temp_manager: TempFileManager  │ │        │
    ├─────────────────────────────────┤ │        │
    │+ create_store(name): str        │ │        │
    │+ upload_file(file, store): None │ │        │
    │+ wait_for_indexing(op): dict    │ │        │
    ───────────────────────────────────         │
              │                                  │
              │ "cria/gerencia"              │
              ▼                                  │
    ┌──────────────────────────┐               │
    │FileSearchStore           │               │
    ├──────────────────────────┤               │
    │- store_name: str         │               │
    │- display_name: str       │               │
    │- indexed_docs: List[str] │               │
    │- created_at: datetime    │               │
    └──────────────────────────┘               │
              ▲                                  │
              │                                  │
              │ "recupera contexto de"         │
            ┌─────────────────────────────┐    │
            │   QueryProcessor (cont.)    │    │
            ├─────────────────────────────┤    │
            │+ ask_rag(...): (str, dict)  │    │
            │+ build_content_parts(): []  │    │
            │+ parse_response(resp): dict │    │
            └─────────────────────────────┘    │
                      │                         │
                      │ "chama"                │
                      ▼                         │
            ┌────────────────────────────┐     │
            │GoogleGenaiClient           │◄────┘
            ├────────────────────────────┤
            │- api_key: str              │
            │- client: genai.Client      │
            ├────────────────────────────┤
            │+ generate_content(...):    │
            │  GenerateContentResponse   │
            │+ upload_to_store(...): Op  │
            │+ get_store(...): Store     │
            └────────────────────────────┘
                      │
                      │ "interage com"
                      ▼
            ┌────────────────────────────┐
            │  GeminiModel               │
            │  ("gemini-2.5-flash")      │
            ├────────────────────────────┤
            │ • Reasoning Model          │
            │ • Multi-modal Capable      │
            │ • Integration com RAG      │
            └────────────────────────────┘
                      │
                      │ "consulta"
                      ▼
            ┌────────────────────────────┐
            │FileSearchStore             │
            │(Vector/Semantic Index)     │
            ├────────────────────────────┤
            │ PDFs indexados:            │
            │ • Lei 14.133/2021          │
            │ • Documentos correlatos    │
            └────────────────────────────┘


        ┌───────────────────────────┐
        │CredentialManager          │
        ├───────────────────────────┤
        │- api_key: str             │
        │- secrets: Dict            │
        ├───────────────────────────┤
        │+ get_api_key(): str       │
        │+ load_env(): str          │
        │+ load_secrets(): str      │
        └───────────────────────────┘
              ▲
              │ "obtém credenciais de"
              │
        ┌─────┴─────────────────────┐
        │                            │
    ┌───▼───────────┐        ┌──────▼────────┐
    │ .env File     │        │ secrets.toml   │
    │ (Local Dev)   │        │ (Streamlit)    │
    └───────────────┘        └────────────────┘
```

---

## 🎯 Responsabilidades por Componente

| Componente | Camada | Responsabilidades |
|-----------|--------|------------------|
| **UIStreamlitApp** | Apresentação | • Renderizar interface web <br> • Capturar entrada do usuário <br> • Exibir resultados |
| **RAGOrchestrator** | Lógica Negócio | • Coordenar fluxos
 <br> • Gerenciar estados <br> • Tratamento de erros |
| **FileIndexer** | Lógica Negócio | • Criar File Search Store <br> • Upload de documentos <br> • Aguardar indexação |
| **QueryProcessor** | Lógica Negócio | • Processar consultas <br> • Construir prompts <br> • Parsear respostas |
| **CredentialManager** | Lógica Negócio | • Gerenciar API keys <br> • Validar credenciais <br> • Carregar do .env/.secrets |
| **GoogleGenaiClient** | Integração | • Enviar requisições API <br> • Gerenciar conexões <br> • Retry logic |
| **GeminiModel** | Integração | • Processar linguagem natural <br> • Recuperação de contexto <br> • Geração de respostas |
| **FileSearchStore** | Integração | • Indexação semântica <br> • Armazenamento vetorial <br> • Busca contextual |

---

## 🔐 Fluxo de Segurança & Credenciais

```
┌─────────────────────────┐
│  Fontes de Credenciais  │
│  (Hierarquia)           │
├─────────────────────────┤
│  1. st.secrets (Cloud)  │ ◀─ Preferido em produção
│  2. .env (Local Dev)    │ ◀─ Desenvolvimento local
│  3. Environment Vars    │ ◀─ Fallback
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│ CredentialManager       │
│ • Validation            │
│ • Safe Storage          │
│ • Error Handling        │
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│ GoogleGenaiClient       │
│ Initialize w/ API Key   │
└─────────────────────────┘
```

---

## 📈 Escalabilidade & Extensibilidade

### Possíveis Extensões Futuras:

1. **Múltiplos Modelos**: Suportar além do Gemini
2. **Persistência de Stores**: Database para tracks de stores criadas
3. **Histórico de Conversas**: Session management melhorado
4. **Cache de Respostas**: Redis/Memcached para respostas frequentes
5. **Analytics**: Tracking de queries e performance
6. **Rate Limiting**: Proteção contra abuso
7. **Multi-tenancy**: Múltiplos usuários/organizações
8. **Armazenamento Vetorial**: Suporte a Vector DBs (Pinecone, Qdrant)

---

## 🛠️ Stack Técnico

| Camada | Tecnologia |
|--------|-----------|
| **Frontend** | Streamlit 1.28.0+ |
| **Backend** | Python 3.8+ |
| **SDK GenAI** | google-genai 0.3.0+ |
| **Env Management** | python-dotenv 1.0.0+ |
| **Hosting** | Streamlit Cloud / Self-hosted |
| **GenAI Model** | Gemini 2.5 Flash |
| **Search Index** | Google File Search Store |

---

## 📝 Padrões Arquiteturais Utilizados

1. **MVC (Model-View-Controller)** Simplificado
   - View: UIStreamlitApp
   - Controller: RAGOrchestrator
   - Model: Business Logic Classes

2. **Strategy Pattern**
   - FileIndexer Strategy
   - QueryProcessor Strategy

3. **Facade Pattern**
   - RAGOrchestrator como Facade unificada

4. **Dependency Injection**
   - Componentes injetados via parameters

5. **Caching Pattern**
   - @st.cache_resource para GoogleGenaiClient

---

## ✅ Checklist de Implementação Atual

- ✅ Backend Script (app.py) - Setup inicial
- ✅ Interface Streamlit (app_streamlit.py) - Completa
- ✅ File Upload & Indexing - Implementado
- ✅ RAG Query Processing - Implementado
- ✅ Error Handling Básico - Presente
- ⏳ Logging avançado - Não implementado
- ⏳ Unit Tests - Não implementado
- ⏳ Docker containerization - Não implementado
- ⏳ CI/CD Pipeline - Não implementado

---

**Arquiteto: Sistema RAG | Data: 2026-04-13 | Versão: 1.0**
