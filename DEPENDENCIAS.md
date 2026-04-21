# 📋 Mapeamento de Dependências - TCC IFRN

## Dependências da Aplicação

| Pacote | Versão | Necessário para |
|--------|--------|-----------------|
| **streamlit** | ≥1.28.0 | Interface web (app_streamlit.py) |
| **google-genai** | ≥0.3.0 | API do Google Gemini (app.py, app_streamlit.py) |
| **python-dotenv** | ≥1.0.0 | Carregamento de variáveis de ambiente (.env) |

## Arquivos de Aplicação

- `app.py` - Script Python que utiliza Google Genai API para análise de PDFs
- `app_streamlit.py` - Interface web interativa com Streamlit (Recomendado para usar)
- `trabalho_de_conclusão_de_curso.py` - Arquivo reservado

## Como Usar

### ✅ Opção 1: Instalação Automática (Recomendado)

#### No macOS/Linux:
```bash
chmod +x setup.sh
./setup.sh
```

#### No Windows (PowerShell ou CMD):
```bash
setup.bat
```

Estes scripts irão:
1. ✅ Criar ambiente virtual (se não existir)
2. ✅ Ativar o ambiente virtual
3. ✅ Fazer upgrade do pip
4. ✅ Instalar todas as dependências

### 📦 Opção 2: Instalação Manual

Se preferir fazer passo a passo:

```bash
# 1. Ativar ambiente virtual existente
source ven/bin/activate  # macOS/Linux
# ou
ven\Scripts\activate     # Windows

# 2. Upgradear pip
pip install --upgrade pip

# 3. Instalar dependências
pip install -r requirements.txt
```

### Opção 3: Instalação Direta
```bash
pip install -r requirements.txt
```

## ▶️ Executando a Aplicação

### Executar app_streamlit.py (Interface Web):
```bash
streamlit run app_streamlit.py
```

### Executar app.py (Script de linha de comando):
```bash
python app.py
```

## 🔐 Configuração de Ambiente

Antes de usar a aplicação, você precisa:

1. Criar um arquivo `.env` na raiz do projeto
2. Adicionar sua chave de API do Google:
   ```
   GOOGLE_API_KEY=sua_chave_aqui
   ```

## 📁 Estrutura de Dependências

```
requirements.txt
├── streamlit (framework web)
├── google-genai (SDK Google/Gemini)
└── python-dotenv (gerenciamento de variáveis)
```

## 🐛 Resolução de Problemas

**Erro: "módulo não encontrado"**
- Verifique se o ambiente virtual está ativado
- Execute: `pip install -r requirements.txt` novamente

**Erro: "GOOGLE_API_KEY não definida"**
- Crie o arquivo `.env` com sua chave de API
- Verifique se a variável está corretamente nomeada

**Erro de permissão no setup.sh**
- Execute: `chmod +x setup.sh` antes de rodar

## 📝 Timestamp
Data de atualização: 30 de março de 2026
