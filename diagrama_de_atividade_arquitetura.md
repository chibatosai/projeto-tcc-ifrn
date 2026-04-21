# Diagrama de Atividade da Arquitetura

## Escopo
Fluxo arquitetural do `app_streamlit.py`, validado com `app.py` e `DEPENDENCIAS.md`.

## Objetivo
Representar o ciclo de uso da aplicacao (configuracao, indexacao, consulta RAG e tratamento de erros) em formato de atividade.

## Legenda de Cores
- Azul: passos de interface/orquestracao
- Verde: sucesso/finalizacao
- Amarelo: decisoes/validacoes
- Roxo: integracoes externas (Gemini/File Search)
- Cinza: estado da sessao
- Vermelho: erro/bloqueio

## Diagrama (Mermaid embutido)
```mermaid
flowchart TD
    A([Inicio da sessao])
    B[Carregar UI e Session State]
    C[Usuario informa API Key, modelo e store]
    D{Clique em Salvar store?}
    E{API Key preenchida?}
    F{Criar novo store?}
    G[Chamar create_store no File Search]
    H[Salvar store_name no session_state]
    I[Exibir erro: informe API Key]

    J{Clique em Indexar arquivos?}
    K{API Key valida?}
    L{Store configurado?}
    M{Arquivos enviados?}
    N[Loop de indexacao por arquivo]
    O[Gravar temporario e upload para File Search]
    P[Aguardar operation.done]
    Q[Atualizar indexed_files e progresso]
    R[Exibir sucesso de indexacao]
    S[Exibir erro/aviso de pre-condicao]

    T{Pergunta enviada no chat?}
    U[Registrar mensagem do usuario]
    V{API Key e Store validos?}
    W[Chamar ask_rag generate_content + file_search]
    X[Receber resposta e grounding]
    Y[Persistir mensagens e last_grounding]
    Z[Renderizar resposta, metricas e evidencias]
    ER[Exibir erro ao consultar Gemini]

    CL{Clique em Limpar conversa?}
    CM[Limpar messages e last_grounding]
    END([Fim/continua interacao])

    A --> B --> C --> D
    D -- Nao --> J
    D -- Sim --> E
    E -- Nao --> I --> J
    E -- Sim --> F
    F -- Sim --> G --> H --> J
    F -- Nao --> H --> J

    J -- Nao --> T
    J -- Sim --> K
    K -- Nao --> S --> T
    K -- Sim --> L
    L -- Nao --> S --> T
    L -- Sim --> M
    M -- Nao --> S --> T
    M -- Sim --> N --> O --> P --> Q --> R --> T

    T -- Nao --> CL
    T -- Sim --> U --> V
    V -- Nao --> S --> CL
    V -- Sim --> W --> X --> Y --> Z --> CL
    W -. excecao .-> ER --> CL

    CL -- Sim --> CM --> END
    CL -- Nao --> END

    classDef startend fill:#2E7D32,color:#FFFFFF,stroke:#1B5E20,stroke-width:2px;
    classDef process fill:#E3F2FD,color:#0D47A1,stroke:#1565C0,stroke-width:1.5px;
    classDef decision fill:#FFF8E1,color:#E65100,stroke:#FB8C00,stroke-width:1.5px;
    classDef external fill:#F3E5F5,color:#4A148C,stroke:#8E24AA,stroke-width:1.5px;
    classDef state fill:#ECEFF1,color:#263238,stroke:#607D8B,stroke-width:1.5px;
    classDef error fill:#FFEBEE,color:#B71C1C,stroke:#E53935,stroke-width:1.5px;

    class A,END startend;
    class B,C,H,J,N,Q,R,T,U,Y,Z,CM process;
    class D,E,F,K,L,M,V,CL decision;
    class G,O,P,W,X external;
    class S,I,ER error;
```

## Versao Mermaid em Arquivo
- `diagrama_de_atividade_arquitetura.mmd`
