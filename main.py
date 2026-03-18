import telebot
import random
import os

# Замените 'YOUR_TOKEN' на реальный токен вашего бота, полученный от @BotFather
# Либо используйте переменную окружения BOT_TOKEN
bot = telebot.TeleBot("8109340763:AAGWRG_gjNhfdEB-3UcnY0tJv60V0EpPWxg")

# Список топ-команд мира (можно расширить)
top_teams = [
        {
        'name': 'Ювентус',
        'country': 'Италия',
        'stadium': 'Альянц',
        'coach': 'Массимилиано Аллегри',
        'titles': '2 Лиги чемпионов, 36 Серий А',
        'best_player': 'Алессандро Дель Пьеро'
    },
    {
        'name': 'Барселона',
        'country': 'Испания',
        'stadium': 'Камп Ноу',
        'coach': 'Хави',
        'titles': '5 Лиг чемпионов, 27 Ла Лиг',
        'best_player': 'Лионель Месси'
    },
    {
        'name': 'Бавария',
        'country': 'Германия',
        'stadium': 'Альянц Арена',
        'coach': 'Томас Тухель',
        'titles': '6 Лиг чемпионов, 33 Бундеслиги',
        'best_player': 'Франц Беккенбауэр'
    },
    {
        'name': 'Реал Мадрид',
        'country': 'Испания',
        'stadium': 'Сантьяго Бернабеу',
        'coach': 'Карло Анчелотти',
        'titles': '14 Лиг чемпионов, 35 Ла Лиг',
        'best_player': 'Криштиану Роналду'
    },
    {
        'name': 'Манчестер Юнайтед',
        'country': 'Англия',
        'stadium': 'Олд Траффорд',
        'coach': 'Эрик тен Хаг',
        'titles': '3 Лиги чемпионов, 20 АПЛ',
        'best_player': 'Криштиану Роналду'
    },
    {
        'name': 'Ливерпуль',
        'country': 'Англия',
        'stadium': 'Энфилд',
        'coach': 'Юрген Клопп',
        'titles': '6 Лиг чемпионов, 19 АПЛ',
        'best_player': 'Стивен Джеррард'
    },
    {
        'name': 'Челси',
        'country': 'Англия',
        'stadium': 'Стэмфорд Бридж',
        'coach': 'Маурисио Почеттино',
        'titles': '2 Лиги чемпионов, 6 АПЛ',
        'best_player': 'Фрэнк Лэмпард'
    },
    {
        'name': 'Арсенал',
        'country': 'Англия',
        'stadium': 'Эмирейтс',
        'coach': 'Микель Артета',
        'titles': '0 Лиг чемпионов, 13 АПЛ',
        'best_player': 'Тьерри Анри'
    },
    {
        'name': 'Манчестер Сити',
        'country': 'Англия',
        'stadium': 'Этихад',
        'coach': 'Пеп Гвардиола',
        'titles': '1 Лига чемпионов, 10 АПЛ',
        'best_player': 'Серхио Агуэро'
    },
    {
        'name': 'ПСЖ',
        'country': 'Франция',
        'stadium': 'Парк де Пренс',
        'coach': 'Луис Энрике',
        'titles': '0 Лиг чемпионов, 11 Лиг 1',
        'best_player': 'Златан Ибрагимович'
    },
    {
        'name': 'Интер',
        'country': 'Италия',
        'stadium': 'Сан-Сиро',
        'coach': 'Симоне Индзаги',
        'titles': '3 Лиги чемпионов, 20 Серий А',
        'best_player': 'Хавьер Дзанетти'
    },
    {
        'name': 'Милан',
        'country': 'Италия',
        'stadium': 'Сан-Сиро',
        'coach': 'Стефано Пиоли',
        'titles': '7 Лиг чемпионов, 19 Серий А',
        'best_player': 'Паоло Мальдини'
    },
    {
        'name': 'Атлетико Мадрид',
        'country': 'Испания',
        'stadium': 'Метрополитано',
        'coach': 'Диего Симеоне',
        'titles': '0 Лиг чемпионов, 11 Ла Лиг',
        'best_player': 'Фернандо Торрес'
    },
    {
        'name': 'Боруссия Дортмунд',
        'country': 'Германия',
        'stadium': 'Сигнал Идуна Парк',
        'coach': 'Эдин Терзич',
        'titles': '1 Лига чемпионов, 8 Бундеслиг',
        'best_player': 'Марко Ройс'
    },
    {
        'name': 'Аякс',
        'country': 'Нидерланды',
        'stadium': 'Йохан Кройф Арена',
        'coach': 'Морис Стейн',
        'titles': '4 Лиги чемпионов, 36 Эредивизи',
        'best_player': 'Йохан Кройф'
    },
    {
        'name': 'Сантос',
        'country': 'Бразилия',
        'stadium': 'Вила Белмиро',
        'coach': 'Фабио Карилье',
        'titles': '3 Кубка Либертадорес, 8 чемпионатов',
        'best_player': 'Пеле'
    },
    {
        'name': 'Сан-Паулу',
        'country': 'Бразилия',
        'stadium': 'Морумби',
        'coach': 'Тьяго Карпини',
        'titles': '3 Кубка Либертадорес, 6 чемпионатов',
        'best_player': 'Рожерио Сени'
    },
    {
        'name': 'Зенит',
        'country': 'Россия',
        'stadium': 'Газпром Арена',
        'coach': 'Сергей Семак',
        'titles': '1 Кубок УЕФА, 10 чемпионств',
        'best_player': 'Андрей Аршавин'
    },
    {
        'name': 'Спартак Москва',
        'country': 'Россия',
        'stadium': 'Открытие Банк Арена',
        'coach': 'Гильермо Абаскаль',
        'titles': '12 чемпионств',
        'best_player': 'Фёдор Черенков'
    },
    {
        'name': 'ЦСКА Москва',
        'country': 'Россия',
        'stadium': 'ВЭБ Арена',
        'coach': 'Владимир Федотов',
        'titles': '1 Кубок УЕФА, 13 чемпионств',
        'best_player': 'Игорь Акинфеев'
    },
    {
        'name': 'Локомотив Москва',
        'country': 'Россия',
        'stadium': 'РЖД Арена',
        'coach': 'Михаил Галактионов',
        'titles': '3 чемпионства',
        'best_player': 'Дмитрий Лоськов'
    },
    {
        'name': 'Динамо Москва',
        'country': 'Россия',
        'stadium': 'ВТБ Арена',
        'coach': 'Марцел Личка',
        'titles': '11 чемпионств СССР',
        'best_player': 'Лев Яшин'
    },
    {
        'name': 'Краснодар',
        'country': 'Россия',
        'stadium': 'Краснодар Стадион',
        'coach': 'Владимир Ивич',
        'titles': '0 чемпионств',
        'best_player': 'Фёдор Смолов'
    },
    {
        'name': 'Рубин Казань',
        'country': 'Россия',
        'stadium': 'Ак Барс Арена',
        'coach': 'Рашид Рахимов',
        'titles': '2 чемпионства',
        'best_player': 'Алехандро Домингес'
    },
    {
        'name': 'Ростов',
        'country': 'Россия',
        'stadium': 'Ростов Арена',
        'coach': 'Валерий Карпин',
        'titles': '0 чемпионств',
        'best_player': 'Сердар Азмун'
    }
]

def get_random_team():
    """Возвращает случайную команду из списка."""
    return random.choice(top_teams)

def format_team_info(team):
    """Форматирует информацию о команде в виде строки."""
    return (
        f"⚽ *{team['name']}*\n"
        f"🌍 Страна: {team['country']}\n"
        f"🏟️ Стадион: {team['stadium']}\n"
        f"👔 Тренер: {team['coach']}\n"
        f"🏆 Титулы: {team['titles']}"
        f"    лучший игрок: {team.get('best_player')}"
    )

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Создаём клавиатуру с одной inline-кнопкой
    markup = telebot.types.InlineKeyboardMarkup()
    button = telebot.types.InlineKeyboardButton(
        text="Случайная команда",
        callback_data="random_team"
    )
    markup.add(button)
    bot.send_message(
        message.chat.id,
        "Привет! Я бот, который покажет тебе информацию о топ-командах мира.\n"
        "Нажми кнопку ниже, чтобы узнать случайную команду.",
        reply_markup=markup
    )

# Обработчик нажатий на inline-кнопки
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "random_team":
        team = get_random_team()
        info = format_team_info(team)
        # Отправляем новое сообщение с информацией о команде
        bot.send_message(
            call.message.chat.id,
            info,
            parse_mode="Markdown"
        )
        # Можно также обновить предыдущее сообщение, но оставим просто отправку нового

# Запуск бота (синхронный polling)
if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()