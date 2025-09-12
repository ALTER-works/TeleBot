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

is_running = False

def run_check(handler):
    async def wrapper(event):
        if not is_running:
            return
        await handler(event)
    return wrapper

# Main functional
@bot.on(events.NewMessage(pattern='/start'))
async def start_command(event):
    global is_running
    is_running = True
    await event.respond('Hi! This is Oleg, bot for chat organisation. Use command /help to explore my functional.')

@bot.on(events.NewMessage(pattern='/stop'))
async def stop_command(event):
    global is_running
    is_running = False
    await event.respond('Work stopped')

@bot.on(events.NewMessage(pattern='/help'))
@run_check
async def help_command(event):
    await event.respond(
        'My functions:\n' +
        '/start - launch the bot and greet the user\n' +
        '/settings - customize your preferences (if implemented)\n' +
        '/help - get information about my available commands and my other functionality\n' +
        '/stop - stops me in your chat\n' +
        '/all - mention all users in the chat\n' +
        '/everyone - same as /all, mention everyone\n' +
        '@all - use this tag in messages to mention all users\n' +
        '@everyone - alternative tag to mention everyone\n' +
        'Use @all or @everyone tags in group chats to notify all members quickly.'
    )

@bot.on(events.NewMessage(pattern=r'(?i).*?(?:\s|^)@all(?:\s|$).*'))
@bot.on(events.NewMessage(pattern=r'^/all(?:\s+(.+))?$'))
@run_check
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

@bot.on(events.NewMessage(pattern=r'(?i).*?(?:\s|^)@everyone(?:\s|$).*'))
@bot.on(events.NewMessage(pattern=r'^/everyone(?:\s+(.+))?$'))
@run_check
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