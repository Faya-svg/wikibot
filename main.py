import wikipedia
import asyncio
import  logging
import sys
from aiogram import  Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message


from database import Database

TOKEN = "8444694742:AAGesob7-bsT4NsRZhUwpnKtnfAYT6GtK_E"
db = Database("wikipedia.db")
dp = Dispatcher()
wikipedia.set_lang("uz")


@dp.message(CommandStart())
async def command_start(message: Message, bot: Bot):
    print(message.from_user.username)
    print(message.from_user.full_name)
    print(message.from_user.first_name)
    user_id = message.from_user.id
    print(user_id)
    await message.answer(f"Assalomu aleykum {message.from_user.first_name}\n\nNima izlamoqchisiz?",
                         parse_mode="markdown")
    await bot.send_message(chat_id=user_id,text=f"Assalomu aleykum {message.from_user.first_name}")



@dp.message()
async def reaction_wikipedia(message:Message):
    try:
        message_text = message.text
        result = wikipedia.summary(message_text)
        if result:
            db.insert_info(message_text,result)
        await message.reply(f"{result}", parse_mode='markdown')
    except Exception as e:
        print(e)
        await message.reply("Afsuski bunday ma'lumot topilmadi",parse_mode='markdown')




async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,stream=sys.stdout)
    asyncio.run(main())


