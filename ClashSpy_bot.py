import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ConversationHandler,
    ContextTypes,
)

# ✅ ВСТАВЬ СЮДА СВОЙ ТОКЕН (реальный, от BotFather)
BOT_TOKEN = "8519668689:AAH36WN707E2Asv-TFsf33lxp-XAQWeL9j8"


CARD_IMAGES = {
    "Арбалетчик": "https://clashroyale.fandom.com/wiki/Archer_Queen",
    "Лучницы": "https://clashroyale.fandom.com/wiki/Archers",
    "Гоблины": "https://clashroyale.fandom.com/wiki/Goblins",
    "Гоблин с копьём": "https://clashroyale.fandom.com/wiki/Spear_Goblins",
    "Варвары": "https://clashroyale.fandom.com/wiki/Barbarians",
    "Темный принц": "https://clashroyale.fandom.com/wiki/Dark_Prince",
    "Рыцарь": "https://clashroyale.fandom.com/wiki/Knight",
    "Мега рыцарь": "https://clashroyale.fandom.com/wiki/Mega_Knight",
    "Гигант": "https://clashroyale.fandom.com/wiki/Giant",
    "Гигант-скелет": "https://clashroyale.fandom.com/wiki/Giant_Skeleton",
    "Инфернальный дракон": "https://clashroyale.fandom.com/wiki/Inferno_Dragon",
    "Ледяной духов": "https://clashroyale.fandom.com/wiki/Ice_Spirit",
    "Ледяной маг": "https://clashroyale.fandom.com/wiki/Ice_Wizard",
    "Принц": "https://clashroyale.fandom.com/wiki/Prince",
    "Принцесса": "https://clashroyale.fandom.com/wiki/Princess",
    "Мега миньон": "https://clashroyale.fandom.com/wiki/Mega_Minion",
    "Миньоны": "https://clashroyale.fandom.com/wiki/Minions",
    "Орда миньонов": "https://clashroyale.fandom.com/wiki/Minion_Horde",
    "Скелеты": "https://clashroyale.fandom.com/wiki/Skeletons",
    "Скелетная армия": "https://clashroyale.fandom.com/wiki/Skeleton_Army",
    "Бомбер": "https://clashroyale.fandom.com/wiki/Bomber",
    "Боллер": "https://clashroyale.fandom.com/wiki/Bowler",
    "Боевой лекарь": "https://clashroyale.fandom.com/wiki/Battle_Healer",
    "Боевой таран": "https://clashroyale.fandom.com/wiki/Battle_Ram",
    "Охотник": "https://clashroyale.fandom.com/wiki/Hunter",
    "Шахтер": "https://clashroyale.fandom.com/wiki/Miner",
    "Королевский гигант": "https://clashroyale.fandom.com/wiki/Royal_Giant",
    "Королевские кабаны": "https://clashroyale.fandom.com/wiki/Royal_Hogs",
    "Королевские рекруты": "https://clashroyale.fandom.com/wiki/Royal_Recruits",
    "Тройные мушкетёры": "https://clashroyale.fandom.com/wiki/Three_Musketeers",
    "Хог-наездник": "https://clashroyale.fandom.com/wiki/Hog_Rider",
    "Молния": "https://clashroyale.fandom.com/wiki/Lightning",
    "Бревно": "https://clashroyale.fandom.com/wiki/The_Log",
    "Зап": "https://clashroyale.fandom.com/wiki/Zap",
    "Стрелы": "https://clashroyale.fandom.com/wiki/Arrows",
    "Огненный шар": "https://clashroyale.fandom.com/wiki/Fireball",
    "Ракета": "https://clashroyale.fandom.com/wiki/Rocket",
    "Заморозка": "https://clashroyale.fandom.com/wiki/Freeze",
    "Яд": "https://clashroyale.fandom.com/wiki/Poison",
    "Торнадо": "https://clashroyale.fandom.com/wiki/Tornado",
    "Клон": "https://clashroyale.fandom.com/wiki/Clone",
    "Зеркало": "https://clashroyale.fandom.com/wiki/Mirror",
    "Пушка": "https://clashroyale.fandom.com/wiki/Cannon",
    "Тесла": "https://clashroyale.fandom.com/wiki/Tesla",
    "X-лук": "https://clashroyale.fandom.com/wiki/X-Bow",
    "Мортира": "https://clashroyale.fandom.com/wiki/Mortar",
    "Печь": "https://clashroyale.fandom.com/wiki/Furnace",
    "Сборщик эликсира": "https://clashroyale.fandom.com/wiki/Elixir_Collector",
    "Снежный гигант": "https://clashroyale.fandom.com/wiki/Giant_Snowball",
    "Баллон": "https://clashroyale.fandom.com/wiki/Balloon",
    "Лавовый ловец": "https://clashroyale.fandom.com/wiki/Lava_Hound",
    "Электроволшебник": "https://clashroyale.fandom.com/wiki/Electro_Wizard",
    "Электродракон": "https://clashroyale.fandom.com/wiki/Electro_Dragon",
    "Гоблинский бурильщик": "https://clashroyale.fandom.com/wiki/Goblin_Drill",
    "Хижина варваров": "https://clashroyale.fandom.com/wiki/Barbarian_Hut",
    "Хижина гоблинов": "https://clashroyale.fandom.com/wiki/Goblin_Hut",
    "Клетка с гоблином": "https://clashroyale.fandom.com/wiki/Goblin_Cage",
    "Ведьма": "https://clashroyale.fandom.com/wiki/Witch",
    "Колдун": "https://clashroyale.fandom.com/wiki/Wizard",
    "Скелет-король": "https://clashroyale.fandom.com/wiki/Skeleton_King",
    "Файер спирит": "https://clashroyale.fandom.com/wiki/Fire_Spirits",
    "Проклятие гоблинов": "https://clashroyale.fandom.com/wiki/Goblin_Curse",
    "Гибкий голем": "https://clashroyale.fandom.com/wiki/Earthquake",

    # Special (твои кастомные)
    "Роналдо": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Cristiano_Ronaldo_2018.jpg",
    "🕵️‍♂️ Шпион": "https://uxwing.com/wp-content/themes/uxwing/download/crime-security-military-law/spy-icon.png",
    "Скелет с дубиной": "cards/skeleton_club.png"
}

SPECIAL_CARD = "Роналдо"
SPY_CARD = "🕵️‍♂️ Шпион"

CHOOSING = 0


def generate_cards(player_count: int):
    if random.random() < 0.0015:
        main_card = SPECIAL_CARD
    else:
        normal_cards = [k for k in CARD_IMAGES if k not in (SPECIAL_CARD, SPY_CARD)]
        main_card = random.choice(normal_cards)

    cards = [main_card] * player_count
    cards[random.randrange(player_count)] = SPY_CARD
    return cards


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup.from_row([
        InlineKeyboardButton("3", callback_data="choose_3"),
        InlineKeyboardButton("4", callback_data="choose_4"),
        InlineKeyboardButton("5", callback_data="choose_5"),
    ])

    await update.message.reply_text(
        "🎮 Выберите количество игроков:",
        reply_markup=keyboard
    )
    return CHOOSING


async def choose_players(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    count = int(query.data.split("_")[1])

    context.user_data["cards"] = generate_cards(count)
    context.user_data["idx"] = 0
    context.user_data["total"] = count

    await query.message.delete()
    await ask_next(update, context)

    return CHOOSING


async def ask_next(update: Update, context: ContextTypes.DEFAULT_TYPE):
    idx = context.user_data["idx"]
    total = context.user_data["total"]

    if idx >= total:
        await context.bot.send_message(
            update.effective_chat.id,
            "✅ Все карты раскрыты!\nНапиши /start чтобы сыграть снова."
        )
        return ConversationHandler.END

    keyboard = InlineKeyboardMarkup.from_row([
        InlineKeyboardButton("Раскрыть карту", callback_data="reveal_card")
    ])

    await context.bot.send_message(
        update.effective_chat.id,
        f"👤 Игрок {idx + 1}, раскрой свою карту:",
        reply_markup=keyboard
    )

    return CHOOSING


async def reveal_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    idx = context.user_data["idx"]
    card_name = context.user_data["cards"][idx]
    photo_url = CARD_IMAGES.get(card_name)

    try:
        await query.message.delete()
    except:
        pass

    keyboard = InlineKeyboardMarkup.from_row([
        InlineKeyboardButton("Скрыть карту", callback_data="hide_card")
    ])

    if photo_url:
        await context.bot.send_photo(
            update.effective_chat.id,
            photo=photo_url,
            caption=f"🎴 {card_name}",
            reply_markup=keyboard
        )
    else:
        await context.bot.send_message(
            update.effective_chat.id,
            f"🎴 {card_name}",
            reply_markup=keyboard
        )

    return CHOOSING


async def hide_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    try:
        await query.message.delete()
    except:
        pass

    context.user_data["idx"] += 1
    await ask_next(update, context)

    return CHOOSING


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Игра отменена.")
    return ConversationHandler.END


if __name__ == "__main__":
    if BOT_TOKEN == "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН":
        raise RuntimeError("Вставь настоящий токен в BOT_TOKEN!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
        states={
            CHOOSING: [
                CallbackQueryHandler(choose_players, pattern="^choose_"),
                CallbackQueryHandler(reveal_card, pattern="^reveal_card$"),
                CallbackQueryHandler(hide_card, pattern="^hide_card$"),
            ]
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(conv)
    app.add_handler(CommandHandler("start", start))

    print("🤖 Бот запущен...")
    app.run_polling()
