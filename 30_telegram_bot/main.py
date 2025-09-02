from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

API_TOKEN: Final[str] = "8497568268:AAEn33KKsnhjDZ8aewIJFSNvAICAMyPgmS0"
BOT_CHAT_ID: Final = "tolyan3_bot"


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  await update.message.reply_text("Welcome to the Weather Bot!")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  await update.message.reply_text("Help: You can ask me about the weather!")

async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  await update.message.reply_text("This is a custom command!")


def handle_response(text: str) -> str:
  process: str = text.lower()
  # Process the response text and return a meaningful reply
  if 'hello' in process:
    return "Hey there!"

  if 'how are you' in process:
    return "I'm just a bot, but thanks for asking!"

  if 'i love python' in process:
    return "Python is great! What do you love about it?"

  return "I'm sorry, I didn't understand that."

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  message_type: str = update.message.chat.type
  text: str = update.message.text

  # Log
  print(f'User ({update.message.chat.id}) in {message_type}: {text}')

  if message_type == 'group':
    if BOT_CHAT_ID in text:
      new_text: str = text.replace(BOT_CHAT_ID, '').strip()
      handle_response: str = handle_response(new_text)
    else:
      return
  else:
    handle_response: str = handle_response(text)


  # Reply
  await update.message.reply_text(handle_response)

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
  # await update.message.reply_text("An error occurred.")
  print(f'Update {update} caused error {context.error}')

def main():
  print('Starting bot...')

  app=Application.builder().token(API_TOKEN).build()

  # Commands
  app.add_handler(CommandHandler("start", start_command))
  app.add_handler(CommandHandler("help", help_command))
  app.add_handler(CommandHandler("custom", custom_command))

  # Messages
  app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
  app.add_error_handler(error)

  # Errors
  app.add_error_handler(error)  

  print('Polling....')
  app.run_polling(poll_interval=5)

if __name__ == "__main__":
  main() 