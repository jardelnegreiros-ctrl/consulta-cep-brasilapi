@echo off
cd /d C:\Projetos\consulta_cep_brasilapi
call .venv\Scripts\activate
python -m streamlit run app.py
pause