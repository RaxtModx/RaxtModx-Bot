from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler
from Menu import say_hello, button_controller, send_link

# 🔑 Coloca aquí tu nuevo token (válido)
TOKEN = "8377134061:AAG_IawANAmXdXloRalHAYMQ70MhZx9Yz64"

# --- Inicialización del bot ---
application = ApplicationBuilder().token(TOKEN).build()

# --- Handlers ---
application.add_handler(CommandHandler("start", say_hello))
application.add_handler(CommandHandler("link", send_link))
application.add_handler(CallbackQueryHandler(button_controller))

# --- Ejecutar el bot ---
if __name__ == "__main__":
    print("🤖 Bot en ejecución. Presiona Ctrl+C para detenerlo.")
    application.run_polling()
