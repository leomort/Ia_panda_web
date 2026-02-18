#!/bin/bash
# Torna executável
chmod +x main_whatsappweb.py

# Instala dependências do playwright
playwright install --with-deps

# Roda o bot
python main_whatsappweb.py
