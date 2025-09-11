#Data import
import os
from dotenv import load_dotenv
#TG api libraries
from telethon import TelegramClient, events
from telethon.tl.types import Channel
from utils import mention_all_users


# loading data from .env (u should create it yourself)
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_HASH = os.getenv("API_HASH")
API_TOKEN = os.getenv("API_TOKEN")

# Bot client creating
bot = TelegramClient('bot', int(API_KEY), API_HASH).start(bot_token=API_TOKEN)

# Main functional
@bot.on(events.NewMessage(pattern='/start'))
async def start(event):
    await event.respond('Hi! This is Oleg, bot for chat organisation. How can I help you?')

@bot.on(events.NewMessage(pattern=r'(?i).*@all.*'))
async def mention_all_text(event):
    chat = await event.get_chat()
    if not isinstance(chat, Channel):
        await event.reply("This request only works in groups.")
        return
    await event.delete()  # Удаление сообщения пользователя
    chat_id = chat.id
    bot = await event.client.get_me()
    bot_id = bot.id
    await mention_all_users(event.client, chat_id, bot_id, event, use_lightning_format=False)

@bot.on(events.NewMessage(pattern=r'(?i).*@everyone.*'))
async def mention_all_lightning_text(event):
    chat = await event.get_chat()
    if not isinstance(chat, Channel):
        await event.reply("This request only works in groups.")
        return
    await event.delete()  # Удаление сообщения пользователя
    chat_id = chat.id
    bot = await event.client.get_me()
    bot_id = bot.id
    await mention_all_users(event.client, chat_id, bot_id, event, use_lightning_format=True)

# Bot launching
def main():
    print("Bot launched...")
    bot.run_until_disconnected()

if __name__ == '__main__':
    main()