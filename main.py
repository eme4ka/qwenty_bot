# pip install pyTelegramBotAPI

import telebot
from telebot import types

TOKEN = "8750466739:AAGmxtno7yXIc7aji-MjdB1a5eMml4NyQAc"

bot = telebot.TeleBot(TOKEN)


# ==========================================
# START
# ==========================================
@bot.message_handler(commands=['start'])
def start(message):

    markup = types.InlineKeyboardMarkup()

    btn1 = types.InlineKeyboardButton(
        "Открыть меню",
        callback_data="main_menu"
    )

    markup.add(btn1)

    bot.send_message(
        message.chat.id,
        "Здесь собраны все необходимые ресурсы для комфортного ворка.\n\nИспользуйте кнопки ниже для навигации.",
        reply_markup=markup
    )


# ==========================================
# ГЛАВНОЕ МЕНЮ
# ==========================================
@bot.callback_query_handler(func=lambda call: call.data == "main_menu")
def main_menu(call):

    markup = types.InlineKeyboardMarkup(row_width=2)

    # ДЛИННАЯ КНОПКА 2
    btn2 = types.InlineKeyboardButton(
        "Чат воркеров",
        url="https://t.me/+ZCZOJ6J6SOwwYjAy"
    )

    # СРАЗУ ПЕРЕХОД НА САЙТ
    btn3 = types.InlineKeyboardButton(
        "Мануал",
        url="https://telegra.ph/MANUAL-PRYAMIKI-PRYAMYE-PEREVODY-05-09"
    )

    btn4 = types.InlineKeyboardButton(
        "Модели",
        callback_data="section_4"
    )

    btn5 = types.InlineKeyboardButton(
        "Полезное",
        callback_data="section_5"
    )

    # TG аккаунт
    btn6 = types.InlineKeyboardButton(
        "Поддержка",
        url="https://t.me/qwenty_worked"
    )

    btn7 = types.InlineKeyboardButton(
        "Правила",
        callback_data="section_7"
    )

    # КНОПКА 2 ОТДЕЛЬНО = длинная
    markup.add(btn2)

    # Остальные по 2 в ряд
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    markup.add(btn7)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Выбери раздел:",
        reply_markup=markup
    )


# ==========================================
# РАЗДЕЛ 4
# ==========================================
@bot.callback_query_handler(func=lambda call: call.data == "section_4")
def section_4(call):

    markup = types.InlineKeyboardMarkup(row_width=2)

    ch1 = types.InlineKeyboardButton(
        "Модель 1",
        url="https://t.me/+8Sv1Hl4Mi9cyMDk6"
    )

    ch2 = types.InlineKeyboardButton(
        "Модель 2",
        url="https://t.me/+KTKRdwbOmoQxOWYy"
    )

    ch3 = types.InlineKeyboardButton(
        "Модель 3",
        url="https://t.me/+S1kNbFW95qU4MTZi"
    )

    ch4 = types.InlineKeyboardButton(
        "Модель 4",
        url="https://t.me/+O-nvzv4BuMY1OTA6"
    )

    back = types.InlineKeyboardButton(
        "⬅ Назад",
        callback_data="main_menu"
    )

    markup.add(ch1, ch2, ch3, ch4)
    markup.add(back)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Каналы:",
        reply_markup=markup
    )


# ==========================================
# РАЗДЕЛ 5
# ==========================================
@bot.callback_query_handler(func=lambda call: call.data == "section_5")
def section_5(call):

    markup = types.InlineKeyboardMarkup()

    text_btn = types.InlineKeyboardButton(
        "Актуальные реквизиты",
        callback_data="text_page"
    )

    ch1 = types.InlineKeyboardButton(
        "Голосовые",
        url="https://t.me/+yTCY0wBKCtVkYTFi"
    )

    ch2 = types.InlineKeyboardButton(
        "Кружки",
        url="https://t.me/+EdGFFbxULtIyMjdi"
    )

    back = types.InlineKeyboardButton(
        "⬅ Назад",
        callback_data="main_menu"
    )

    markup.add(text_btn)
    markup.add(ch1)
    markup.add(ch2)
    markup.add(back)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Полезное",
        reply_markup=markup
    )


# ==========================================
# ТЕКСТ ИЗ РАЗДЕЛА 5
# ==========================================
@bot.callback_query_handler(func=lambda call: call.data == "text_page")
def text_page(call):

    markup = types.InlineKeyboardMarkup()

    back = types.InlineKeyboardButton(
        "⬅ Вернуться",
        callback_data="section_5"
    )

    markup.add(back)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="""
💳 страны для получения реквизитов:

🇷🇺 РФ —  выдача через тех. поддержку (карта).
🇺🇦 УКР — выдача через тех. поддержку (карта).

Тех. поддержка - @qwenty_worked
""",
        reply_markup=markup
    )


# ==========================================
# РАЗДЕЛ 7
# ==========================================
@bot.callback_query_handler(func=lambda call: call.data == "section_7")
def section_7(call):

    markup = types.InlineKeyboardMarkup()

    back = types.InlineKeyboardButton(
        "⬅ Вернуться",
        callback_data="main_menu"
    )

    markup.add(back)

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="""
❗️ Правила Qwenty

Запрещено:
⛔ Распространение запрещённых материалов, 18+ GIF/Стикеров/Видео/Фото
⛔ Попрошайничество
⛔ Реклама сторонних проектов и/или услуг (чеки с переводом на каналы)
⛔ Приём платежей на свои реквизиты
⛔ Оскорбления национальности/высказывание своих полит взглядов
⛔ Упоминание в нике рекламы (Чек БИО) и т.п. (призыв на подписку, перевод в личные сообщения)
⛔ Угрозы деанона / свата / слив личной инфы
⛔ Чрезмерный негатив
⛔ Провокация на споры / конфликты
⛔ Необоснованные оскорбления в сторону воркеров
⛔ Необоснованные оскорбления в сторону администрации
⛔ Спам
⛔ Капс в больших количествах
⛔ Использование твинков
⛔ Многократные повторные нарушения


С уважением: Qwenty
""",
        reply_markup=markup
    )


print("Бот запущен!")
bot.infinity_polling()