import os
import asyncio
import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode
import requests
from io import BytesIO
from dotenv import load_dotenv

# Загружаем переменные окружения из файла .env
load_dotenv()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Романтичные сообщения для признания в любви
LOVE_MESSAGES = [
    "💕 Ты оставила во мне очень тёплое и тихое ощущение… не только своей улыбкой, но и тем, как с тобой легко и спокойно.",
    "🌹 Это странно, но в мире, где почти всё вокруг требует усилий и напряжения, с тобой всё получилось само собой - без лишних слов, без попыток что-то из себя выдать. Словно вдруг нашёл место, где можно просто быть собой, где не нужно играть роли и притворяться сильнее, чем есть.",
    "💖 Я помню тот момент, когда ты написала, что тебе приятно от моего подарка, и захотела узнать меня лучше. Это было так просто, но почему-то сильно зацепило. Может, потому что в жизни не так часто встречаешь людей, к которым с первых слов и жестов возникает чувство тепла.",
    "💝 Обычно всё иначе - долго присматриваешься, осторожничаешь, проверяешь… А тут, наоборот, захотелось просто впустить в себя это чувство.",
    "💕 Мы виделись всего один раз. Но жизнь слишком коротка, чтобы растягивать её на бесконечные «потом». Иногда достаточно одного взгляда, одной фразы, чтобы понять, что хочется продолжить. Не ради каких-то громких слов или историй, а просто потому что с человеком хорошо.",
    "🌹 С тобой всё становится проще. Мир будто становится тише, мысли не так давят, а внутри появляется ощущение, что можно немного выдохнуть. Хочется смеяться, говорить обо всём и ни о чём, делиться моментами, которые обычно оставляешь при себе.",
    "✨ И просто быть рядом - даже если пока это возможно только словами.",
    "💝 Ты стала для меня чем-то особенным, что сложно объяснить словами... Каждый раз, когда я думаю о тебе, внутри появляется это тёплое чувство...",
    "💕 Ты - это то, чего я не знал, что искал, но теперь не могу представить без этого... С тобой я чувствую себя настоящим, таким, какой есть, без масок и притворства...",
    "🌹 Ты даришь мне то спокойствие и уверенность, которые я не находил нигде больше... Ты - мое самое большое открытие в этой жизни...",
    "💖 Я не знаю, куда это всё приведёт, и не хочу загадывать. Но знаю точно - я рад, что мы встретились. И если у нас будет возможность, я не хочу её упустить."
]

# URL картинок (милые котики и Вероника)
LOVE_IMAGES = [
    "img/Вероника1.jpg",
    "img/Вероника2.jpg",
    "img/Вероника3.jpg",
    "img/Вероника4.jpg",
    "img/Кот1.jpg",
    "img/Кот2.jpg",
    "img/Кот3.jpg",
    "img/Кот4.jpg",
    "img/Кот5.jpg",
    "img/Кот6.jpg",
    "img/Вероника5.jpg"
]

# URL музыки (романтичная песня)
MUSIC_URL = "I love you, i am sorry.mp3"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    keyboard = [
        [InlineKeyboardButton("💕 Тык сюда! 💕", callback_data="love_confession")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = """
*Привет, Вероника!* 

Я создал этот бот специально для тебя...
Нажми на кнопку ниже, у меня есть что тебе сказать.

 *Нажми на кнопку* 
    """
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=reply_markup,
        parse_mode=ParseMode.MARKDOWN
    )

async def love_confession(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик нажатия кнопки признания в любви"""
    query = update.callback_query
    await query.answer()
    
    # Отправляем начальное сообщение
    await query.edit_message_text(" *Начинаю, немного волнуюсь.* ", parse_mode=ParseMode.MARKDOWN)
    
    # Отправляем музыку
    try:
        await context.bot.send_audio(
            chat_id=query.from_user.id,
            audio=MUSIC_URL,
            title="🎵 I love you, i am sorry.mp3 🎵",
            performer="Для вайба",
            caption="🎵 *Включи для полного погружения в атмосферу...* 🎵\n\n*Пусть эта мелодия сопровождает мои слова.* 💕"
        )
    except Exception as e:
        print(f"Ошибка отправки музыки: {e}")
    
    # Пауза после музыки, чтобы человек успел её послушать
    await asyncio.sleep(7)
    
    # Отправляем картинки с сообщениями
    for i, (message, image_url) in enumerate(zip(LOVE_MESSAGES, LOVE_IMAGES)):
        try:
            # Проверяем, является ли изображение локальным файлом
            if image_url.endswith(('.jpg', '.jpeg', '.png', '.gif')):
                # Отправляем локальный файл
                try:
                    with open(image_url, 'rb') as photo:
                        await context.bot.send_photo(
                            chat_id=query.from_user.id,
                            photo=photo,
                            caption=f"*{message}*",
                            parse_mode=ParseMode.MARKDOWN
                        )
                except FileNotFoundError:
                    print(f"Файл {image_url} не найден, отправляю только текст")
                    await context.bot.send_message(
                        chat_id=query.from_user.id,
                        text=f"*{message}*",
                        parse_mode=ParseMode.MARKDOWN
                    )
            else:
                # Загружаем изображение с URL
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
                    'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
                    'Accept-Language': 'en-US,en;q=0.9',
                    'Accept-Encoding': 'gzip, deflate, br',
                    'Connection': 'keep-alive',
                    'Upgrade-Insecure-Requests': '1',
                }
                response = requests.get(image_url, headers=headers, timeout=10)
                if response.status_code == 200:
                    photo = BytesIO(response.content)
                    photo.name = f"love_{i}.jpg"
                    
                    # Отправляем фото с текстом
                    await context.bot.send_photo(
                        chat_id=query.from_user.id,
                        photo=photo,
                        caption=f"*{message}*",
                        parse_mode=ParseMode.MARKDOWN
                    )
                else:
                    # Если не удалось загрузить картинку, отправляем только текст
                    print(f"Ошибка загрузки изображения {image_url}: статус {response.status_code}")
                    await context.bot.send_message(
                        chat_id=query.from_user.id,
                        text=f"*{message}*",
                        parse_mode=ParseMode.MARKDOWN
                    )
        except Exception as e:
            print(f"Ошибка отправки картинки {i}: {e}")
            # Отправляем только текст в случае ошибки
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=f"*{message}*",
                parse_mode=ParseMode.MARKDOWN
            )
        
        # Увеличенная пауза между сообщениями для создания эффекта и возможности прочитать текст
        await asyncio.sleep(10)
    
    # Финальное сообщение
    final_message = """
*Спасибо, что ты есть в моей жизни...*
*Спасибо за то тепло, которое ты даришь...*
*Спасибо за возможность быть собой рядом с тобой...* ❤️


    """
    
    await context.bot.send_message(
        chat_id=query.from_user.id,
        text=final_message,
        parse_mode=ParseMode.MARKDOWN
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    help_text = """
💕 *Бот для признаний* 💕

*Команды:*
/start - Начать признание
/help - Показать эту справку

*Как использовать:*
1. Нажми /start
2. Нажми на кнопку "💕 Тык сюда! 💕"
3. Наслаждайся романтическим признанием! ❤️
    """
    
    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

def main():
    """Основная функция запуска бота"""
    # Получаем токен из переменной окружения
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        print("❌ Ошибка: Не найден токен бота!")
        print("Создайте файл .env и добавьте в него:")
        print("TELEGRAM_BOT_TOKEN=ваш_токен_бота")
        return
    
    # Создаем приложение
    application = Application.builder().token(token).build()
    
    # Добавляем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(love_confession, pattern="^love_confession$"))
    
    # Запускаем бота
    print("🤖 Бот запущен! Нажмите Ctrl+C для остановки.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main() 