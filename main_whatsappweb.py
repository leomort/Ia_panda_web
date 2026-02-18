import time
from pathlib import Path
from playwright.sync_api import sync_playwright
from flask import Flask
from threading import Thread
import os

# =======================
# CONFIGURAÇÃO PRINCIPAL
# =======================
GRUPO_ALVO = "Panda Promoções"       # Nome exato do grupo do WhatsApp
MENSAGEM = "🚀 Olá pessoal! Promoções fresquinhas do Panda IA chegando! 🐼"  # Mensagem
INTERVALO = 60                        # Tempo entre envios em segundos
WHATSAPP_STATE_FILE = "whatsapp_state.json"

# =======================
# FUNÇÃO DE ENVIO
# =======================
def enviar_whatsapp_web(context):
    page = context.new_page()
    page.goto("https://web.whatsapp.com/")
    time.sleep(10)  # espera carregar QR ou conversa
    try:
        page.locator(f'span[title="{GRUPO_ALVO}"]').click()
        time.sleep(1)
        page.locator('div[contenteditable="true"]').fill(MENSAGEM)
        page.keyboard.press("Enter")
        print(f"✅ Mensagem enviada para {GRUPO_ALVO}")
    except Exception as e:
        print(f"❌ Erro ao enviar: {e}")
    page.close()

# =======================
# FUNÇÃO PRINCIPAL DO BOT
# =======================
def iniciar_bot():
    with sync_playwright() as p:
        if Path(WHATSAPP_STATE_FILE).exists():
            context = p.chromium.launch_persistent_context(
                user_data_dir="whatsapp_session",
                headless=True,  # HEADLESS para cloud
                storage_state=WHATSAPP_STATE_FILE
            )
            print("📌 Sessão carregada com sucesso")
        else:
            context = p.chromium.launch_persistent_context(
                user_data_dir="whatsapp_session",
                headless=True
            )
            print("🚨 Faça login no WhatsApp Web localmente")
            input("📌 Pressione ENTER após escanear o QR code localmente")
            context.storage_state(path=WHATSAPP_STATE_FILE)
            print("✅ Sessão salva para próximas execuções!")

        while True:
            enviar_whatsapp_web(context)
            time.sleep(INTERVALO)

# =======================
# FLASK PARA MANTER CONTAINER ATIVO
# =======================
app = Flask(__name__)

@app.route("/")
def home():
    return "Panda IA Web Online 🐼"

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    print("🚀 Iniciando Panda IA WhatsApp Web")
    Thread(target=iniciar_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 5000))  # Railway usa variável PORT
    app.run(host="0.0.0.0", port=port)

