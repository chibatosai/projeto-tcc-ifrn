<<<<<<< HEAD
# projeto-tcc-ifrn
Um rag para uso da administração pública, usando a api do google.
=======
# TCC IFRN - Assistente RAG com Gemini e Google File Search

Projeto de Trabalho de Conclusao de Curso focado em **RAG (Retrieval-Augmented Generation)** para consulta de documentos da **Lei 14.133/2021 (Licitacoes e Contratos)**, usando:

- `Streamlit` para interface web
- `Google Gemini` para geracao de respostas
- `Google File Search Store` para indexacao e recuperacao semantica de documentos

## Objetivo

Permitir que o usuario:

1. Configure uma API Key do Google.
2. Crie ou reutilize um File Search Store.
3. Faca upload e indexe documentos.
4. Converse com um assistente que responde com base nos arquivos enviados.
5. Visualize evidencias/grounding da resposta.

## Arquitetura do Projeto

A arquitetura implementada em `app_streamlit.py` segue o fluxo:

1. Configuracao (API Key, modelo e store)
2. Indexacao (upload temporario + espera da operacao concluir)
3. Consulta RAG (`generate_content` com ferramenta `file_search`)
4. Persistencia de sessao (`st.session_state`) com mensagens, arquivos e grounding
5. Exibicao de metricas e evidencias na UI

Documentacao arquitetural disponivel em:

- `diagrama_caso_de_uso.md` / `.mmd`
- `diagrama_classe_de_uso.md` / `.mmd`
- `diagrama_de_atividade_arquitetura.md` / `.mmd`
- `diagrama_de_sequencia_arquitetura.md` / `.mmd`
- `diagrama_de_uso_arquitetura.md` / `.mmd`
- `1DIAGRAMA_ARQUITETURA_CLASSES.md` / `.mmd`

## Principais Arquivos

- `app_streamlit.py`: aplicacao principal (recomendada)
- `app.py`: script simples de linha de comando para criar store, indexar PDFs e consultar
- `trabalho_de_conclusão_de_curso.py`: historico/prototipo exportado do Colab
- `DEPENDENCIAS.md`: guia de instalacao e troubleshooting
- `setup.sh` e `setup.bat`: automacao de setup para Linux/macOS e Windows
- `requirements.txt` e `requirements_streamlit.txt`: dependencias do projeto

## Requisitos

- Python 3.10+
- Conta Google AI com chave de API valida

Dependencias usadas:

- `streamlit>=1.28.0`
- `google-genai>=0.3.0`
- `python-dotenv>=1.0.0`

## Configuracao de Ambiente

Crie um arquivo `.env` na raiz com:

```env
GOOGLE_API_KEY=sua_chave_aqui
```

Opcionalmente, no Streamlit, a chave tambem pode vir de `st.secrets`.

## Instalacao

### Opcao 1 (Automatica - recomendada)

Linux/macOS:

```bash
chmod +x setup.sh
./setup.sh
```

Windows:

```bat
setup.bat
```

### Opcao 2 (Manual)

Linux/macOS:

```bash
python3 -m venv ven
source ven/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Windows:

```bat
python -m venv ven
ven\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Execucao

Aplicacao web (principal):

```bash
streamlit run app_streamlit.py
```

Script CLI (fluxo simplificado):

```bash
python app.py
```

## Fluxo de Uso da Aplicacao Web

1. Informar `Google API Key` na barra lateral.
2. Escolher se vai criar novo store ou usar store existente.
3. Clicar em **Salvar store**.
4. Fazer upload de documentos.
5. Clicar em **Indexar arquivos**.
6. Fazer perguntas no chat.
7. Consultar o painel de evidencias (grounding) para rastreabilidade da resposta.

## Base Documental (RAG)

Arquivos atualmente incluidos no projeto para uso na base:

- `manual14133_de_licitacao_pregao_eletronico.pdf`
- `manual14133_dispensa_de_licitacao_eletronica_com_disputa.pdf`

Esses documentos sao o nucleo da recuperacao de contexto juridico do assistente.

## Tratamento de Erros Implementado

O sistema trata cenarios comuns:

- API Key ausente
- Store nao configurado
- Nenhum arquivo selecionado para indexacao
- Excecoes de upload/indexacao
- Excecoes de consulta ao Gemini

## Limitacoes Conhecidas

- `app.py` e util para prototipacao, mas a experiencia completa esta em `app_streamlit.py`.
- A qualidade da resposta depende da qualidade/escopo dos documentos indexados.
- Sem API Key valida, nao e possivel indexar nem consultar.

## Proximos Passos Recomendados

- Adicionar testes automatizados para funcoes de orquestracao.
- Persistir historico de conversas em banco (alem da sessao).
- Versionar stores/documentos por contexto (tema, orgao, periodo).
- Incluir observabilidade (tempo de indexacao, latencia de resposta, taxa de erro).

## Licenca

Definir a licenca do projeto (ex.: MIT, Apache-2.0 ou institucional IFRN) antes da publicacao.
>>>>>>> a6b8c94 (chore: estrutura inicial do projeto TCC IFRN com app Streamlit e documentacao)
