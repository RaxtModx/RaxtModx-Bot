from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

# --- Comando /start ---
async def say_hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(text="Precios 💵", callback_data="btn_hola"),
            InlineKeyboardButton(text="Créditos 🥷🏻", callback_data="btn_feo"),
            InlineKeyboardButton(text="Compra 👇", callback_data="btn_temazo"),
        ]
    ])

    # 🔹 URL o ruta local de la imagen (puedes cambiarla)
    image_url = "https://i.postimg.cc/Gm3PpXBM/Chat-GPT-Image-5-nov-2025-02-19-58-p-m.png"  # Ejemplo: usa tu propia imagen si quieres

    # 🔹 Enviar la imagen con el texto y los botones
    await update.message.reply_photo(
        photo=image_url,
        caption="👋 ¡Bienvenido a *Raxt Mods*!\nSelecciona una opción del menú:",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )



# --- Controlador de botones ---
from telegram import InputFile

async def button_controller(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    if data == "btn_hola":
        # 📸 Imagen remota o local (elige una)
        image_url = "https://i.postimg.cc/L6vSfsXs/Raxt-Modx-Amarillo.png"  # ✅ cambia por tu URL o usa una imagen local
        await query.message.reply_photo(
            photo=image_url,
            caption=(
                "💵 *Precios de las páginas:*\n"
                "• Páginas ya hechas → **5 USD**\n"
                "• Páginas personalizadas (color, nombre, sistema de admi y dueño, etc.) → **11 USD**"
            ),
            parse_mode="Markdown"
        )

    elif data == "btn_feo":
        image_url = "https://i.postimg.cc/PrJ33fyh/Raxt-Modx-Azul.png"
        await query.message.reply_photo(
            photo=image_url,
            caption=(
                "🥷🏻*Creditos*\n"
                "• Este bot fue desarrollado por el equipo de desarrollo *VIP*.\n"
                "• © 2025 Todos los derechos reservados."
            ),
            parse_mode="Markdown"
        )

    elif data == "btn_temazo":
        image_url = "https://i.postimg.cc/Dy4Q4S5G/Raxtmodx-azul.png"
        await query.message.reply_photo(
            photo=image_url,
            caption=(
                "👇 *Compra :*\n"
                "• Recuerda Utlizar el codigo de tu *creador* \n"
                "• @zxzxmlt"
            ),
            parse_mode="Markdown"
        )

    else:
        await query.message.reply_text(f"Recibido: {data}")

    # ✅ Siempre responde al callback para evitar el 'loading' infinito
    await query.answer()




# --- Comando /link ---
async def send_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) < 2:
        await update.message.reply_text("Uso correcto: /link <nombre_boton> <url>")
        return

    button_name = context.args[0]
    link = context.args[1]

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(button_name, url=link)]
    ])
    await update.message.reply_text("Ve a este sitio!!!", reply_markup=keyboard)
