# Diagrama de Caso de Uso - Arquitetura do Projeto

## Escopo
Sistema: **Assistente RAG com Gemini** (`app_streamlit.py`)

O sistema permite configurar acesso ao Gemini, criar/usar um File Search Store, indexar documentos e responder perguntas com base nos arquivos enviados.

## Atores
- **Usuario Final**: interage com a interface Streamlit.
- **Google Gemini API**: provedor de geracao de resposta via `models.generate_content`.
- **Google File Search Store**: servico externo para armazenamento/indexacao e busca de arquivos.

## Casos de Uso Principais
1. Configurar API Key
2. Configurar Store (criar novo ou usar existente)
3. Enviar documentos
4. Indexar arquivos no Store
5. Fazer pergunta no chat
6. Gerar resposta RAG com base nos documentos
7. Visualizar evidencias (grounding)
8. Visualizar metricas da sessao
9. Limpar conversa

## Relacoes de Caso de Uso
- **Configurar Store** inclui:
  - Criar novo store
  - Usar store existente
- **Indexar arquivos no Store** inclui:
  - Upload de arquivo temporario
  - Aguardar fim da indexacao
- **Fazer pergunta no chat** inclui:
  - Validar API Key e Store
  - Gerar resposta RAG com File Search
  - Registrar historico da conversa
- **Gerar resposta RAG com base nos documentos** inclui:
  - Consultar Google File Search Store
  - Consumir Google Gemini API
- **Visualizar evidencias (grounding)** estende:
  - Gerar resposta RAG com base nos documentos

## Mapeamento para Arquivos
- `app_streamlit.py`: fluxo principal de interface, indexacao, chat e evidencias.
- `app.py`: versao script (sem UI) para criar store, indexar PDFs e consultar.
- `trabalho_de_conclusão_de_curso.py`: origem experimental/Colab da prova de conceito.
- `requirements*.txt` e `setup.*`: instalacao de dependencias e preparacao de ambiente.

## Versao Mermaid
Arquivo Mermaid correspondente:
- `diagrama_caso_de_uso.mmd`
