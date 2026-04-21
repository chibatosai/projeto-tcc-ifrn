#!/bin/bash

# Script de instalação de dependências
# Este script instala todas as dependências necessárias para executar a aplicação

echo "🔧 Instalando dependências do projeto..."
echo ""

# Verificar se o ambiente virtual existe
if [ ! -d "ven" ] && [ ! -d "venv" ]; then
    echo "⚠️  Nenhum ambiente virtual encontrado."
    echo "📝 Criando ambiente virtual..."
    python3 -m venv ven
    echo "✅ Ambiente virtual criado em ./ven"
    echo ""
fi

# Ativar o ambiente virtual
if [ -d "ven" ]; then
    source ven/bin/activate
elif [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "📦 Upgrading pip..."
pip install --upgrade pip

echo ""
echo "📥 Instalando dependências de requirements.txt..."
pip install -r requirements.txt

echo ""
echo "✅ Instalação concluída com sucesso!"
echo ""
echo "📌 Para usar a aplicação:"
echo "   - app.py: python app.py"
echo "   - app_streamlit.py: streamlit run app_streamlit.py"
echo ""
echo "🔐 Não esqueça de configurar a variável de ambiente GOOGLE_API_KEY no arquivo .env"
