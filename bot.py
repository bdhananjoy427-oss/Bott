from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# --- Configuration ---
TOKEN = '8830750875:AAExTHHab1hvRGJGdtaRrLB7gwb0UBJluQU'
MAIN_LINK = 'https://earnlinks.in/MAIN_ID_SAFEE'

# List of your channel usernames (ensure the bot is an admin in these channels)
CHANNELS = ['@channel1_username', '@channel2_username', '@channel3_username', '@channel4_username']

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Get user first name and convert to uppercase
    user_name = update.effective_user.first_name.upper()
    
    keyboard = [[InlineKeyboardButton("𝐕𝐄𝐑𝐈𝐅𝐘 𝐉𝐎𝐈𝐍𝐄𝐃 ✅", callback_data="check_join")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Custom Welcome Message
    welcome_message = (
        f"𝗛𝗘𝗟𝗟𝗢 𝗗𝗘𝗔𝗥 👋🫶 {user_name}\n\n"
        f"𝗙𝗜𝗥𝗦𝗧 𝗝𝗢𝗜𝗡 𝗔𝗟𝗟 𝗖𝗛𝗔𝗡𝗡𝗘𝗟 𝗧𝗛𝗔𝗡 𝗬𝗢𝗨 𝗚𝗘𝗧 𝗧𝗛𝗘 𝗟𝗜𝗡𝗞 🔗\n\n"
    )
    
    for i, ch in enumerate(CHANNELS, 1):
        welcome_message += f"𝐂𝐇𝐀𝐍𝐍𝐄𝐋 {i} 💥: {ch}\n"
        
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    all_joined = True

    for ch in CHANNELS:
        try:
            member = await context.bot.get_chat_member(chat_id=ch, user_id=user_id)
            if member.status in ['left', 'kicked']:
                all_joined = False
                break
        except Exception:
            all_joined = False
            break

    if all_joined:
        await query.edit_message_text(f"CONGRATULATIONS! YOU HAVE JOINED ALL CHANNELS.\n\nYOUR LINK: {MAIN_LINK}")
    else:
        # Custom Error Message
        await query.edit_message_text("𝗬𝗢𝗨𝗥 𝗡𝗢𝗧 𝗝𝗢𝗜𝗡 𝗔𝗟𝗟 𝗖𝗛𝗔𝗡𝗡𝗘𝗟 😤❎𝗦𝗢 𝗣𝗟𝗘𝗔𝗦𝗘 𝗝𝗢𝗜𝗡 𝗔𝗟𝗟 𝗖𝗛𝗔𝗡𝗡𝗘𝗟 👍🗿")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(check_join))
    
    application.run_polling()
