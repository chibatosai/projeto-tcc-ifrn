@echo off
REM Script de instalação de dependências para Windows
REM Este script instala todas as dependências necessárias para executar a aplicação

echo 🔧 Instalando dependências do projeto...
echo.

REM Verificar se o ambiente virtual existe
if not exist "ven" if not exist "venv" (
    echo ⚠️  Nenhum ambiente virtual encontrado.
    echo 📝 Criando ambiente virtual...
    python -m venv ven
    echo ✅ Ambiente virtual criado em .\ven
    echo.
)

REM Ativar o ambiente virtual
if exist "ven" (
    call ven\Scripts\activate.bat
) else if exist "venv" (
    call venv\Scripts\activate.bat
)

echo 📦 Upgrading pip...
python -m pip install --upgrade pip

echo.
echo 📥 Instalando dependências de requirements.txt...
pip install -r requirements.txt

echo.
echo ✅ Instalação concluída com sucesso!
echo.
echo 📌 Para usar a aplicação:
echo    - app.py: python app.py
echo    - app_streamlit.py: streamlit run app_streamlit.py
echo.
echo 🔐 Não esqueça de configurar a variável de ambiente GOOGLE_API_KEY no arquivo .env
