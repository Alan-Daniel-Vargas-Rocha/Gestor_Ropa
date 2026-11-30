import requests

# Pega aquí tus datos reales
TELEGRAM_TOKEN = "8649840666:AAFO7KrbPY4Fwz3uytT-5Z_EO-lit1zv-Xs"
TELEGRAM_CHAT_ID = "7850216368"

def enviar_alerta_inventario():
    mensaje = "🚨 ¡Ya se llenó tu inventario! Has alcanzado los 10 productos."
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": mensaje
    }
    
    try:
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            print("✅ Mensaje de Telegram enviado correctamente.")
        else:
            print(f"❌ Error al enviar mensaje: {response.text}")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")