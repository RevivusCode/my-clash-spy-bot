import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

# 🔐 Вставь сюда свой токен
BOT_TOKEN = "8519668689:AAH36WN707E2Asv-TFsf33lxp-XAQWeL9j8"


#######################################
# 📦 Словари карт
#######################################

# 1) Все стандартные карты Clash Royale
BASE_CARDS = {
    "Knight": "https://clashroyale.fandom.com/wiki/Knight",
    "Archers": "https://clashroyale.fandom.com/wiki/Archers",
    "Goblins": "https://clashroyale.fandom.com/wiki/Goblins",
    "Giant": "https://clashroyale.fandom.com/wiki/Giant",
    "P.E.K.K.A": "https://clashroyale.fandom.com/wiki/P.E.K.K.A.",
    "Minions": "https://clashroyale.fandom.com/wiki/Minions",
    "Balloon": "https://clashroyale.fandom.com/wiki/Balloon",
    "Witch": "https://clashroyale.fandom.com/wiki/Witch",
    "Barbarians": "https://clashroyale.fandom.com/wiki/Barbarians",
    "Golem": "https://clashroyale.fandom.com/wiki/Golem",
    "Skeletons": "https://clashroyale.fandom.com/wiki/Skeletons",
    "Valkyrie": "https://clashroyale.fandom.com/wiki/Valkyrie",
    "Skeleton Army": "https://clashroyale.fandom.com/wiki/Skeleton_Army",
    "Bomber": "https://clashroyale.fandom.com/wiki/Bomber",
    "Musketeer": "https://clashroyale.fandom.com/wiki/Musketeer",
    "Baby Dragon": "https://clashroyale.fandom.com/wiki/Baby_Dragon",
    "Prince": "https://clashroyale.fandom.com/wiki/Prince",
    "Mini P.E.K.K.A": "https://clashroyale.fandom.com/wiki/Mini_P.E.K.K.A",
    "Spear Goblins": "https://clashroyale.fandom.com/wiki/Spear_Goblins",
    "Giant Skeleton": "https://clashroyale.fandom.com/wiki/Giant_Skeleton",
    "Hog Rider": "https://clashroyale.fandom.com/wiki/Hog_Rider",
    "Minion Horde": "https://clashroyale.fandom.com/wiki/Minion_Horde",
    "Ice Wizard": "https://clashroyale.fandom.com/wiki/Ice_Wizard",
    "Royal Giant": "https://clashroyale.fandom.com/wiki/Royal_Giant",
    "Guards": "https://clashroyale.fandom.com/wiki/Guards",
    "Princess": "https://clashroyale.fandom.com/wiki/Princess",
    "Dark Prince": "https://clashroyale.fandom.com/wiki/Dark_Prince",
    "Three Musketeers": "https://clashroyale.fandom.com/wiki/Three_Musketeers",
    "Lava Hound": "https://clashroyale.fandom.com/wiki/Lava_Hound",
    "Ice Spirit": "https://clashroyale.fandom.com/wiki/Ice_Spirit",
    "Fire Spirit": "https://clashroyale.fandom.com/wiki/Fire_Spirit",
    "Miner": "https://clashroyale.fandom.com/wiki/Miner",
    "Sparky": "https://clashroyale.fandom.com/wiki/Sparky",
    "Bowler": "https://clashroyale.fandom.com/wiki/Bowler",
    "Lumberjack": "https://clashroyale.fandom.com/wiki/Lumberjack",
    "Battle Ram": "https://clashroyale.fandom.com/wiki/Battle_Ram",
    "Inferno Dragon": "https://clashroyale.fandom.com/wiki/Inferno_Dragon",
    "Ice Golem": "https://clashroyale.fandom.com/wiki/Ice_Golem",
    "Mega Minion": "https://clashroyale.fandom.com/wiki/Mega_Minion",
    "Dart Goblin": "https://clashroyale.fandom.com/wiki/Dart_Goblin",
    "Goblin Gang": "https://clashroyale.fandom.com/wiki/Goblin_Gang",
    "Electro Wizard": "https://clashroyale.fandom.com/wiki/Electro_Wizard",
    "Elite Barbarians": "https://clashroyale.fandom.com/wiki/Elite_Barbarians",
    "Hunter": "https://clashroyale.fandom.com/wiki/Hunter",
    "Executioner": "https://clashroyale.fandom.com/wiki/Executioner",
    "Bandit": "https://clashroyale.fandom.com/wiki/Bandit",
    "Royal Recruits": "https://clashroyale.fandom.com/wiki/Royal_Recruits",
    "Night Witch": "https://clashroyale.fandom.com/wiki/Night_Witch",
    "Bats": "https://clashroyale.fandom.com/wiki/Bats",
    "Royal Ghost": "https://clashroyale.fandom.com/wiki/Royal_Ghost",
    "Ram Rider": "https://clashroyale.fandom.com/wiki/Ram_Rider",
    "Zappies": "https://clashroyale.fandom.com/wiki/Zappies",
    "Rascals": "https://clashroyale.fandom.com/wiki/Rascals",
    "Cannon Cart": "https://clashroyale.fandom.com/wiki/Cannon_Cart",
    "Mega Knight": "https://clashroyale.fandom.com/wiki/Mega_Knight",
    "Skeleton Barrel": "https://clashroyale.fandom.com/wiki/Skeleton_Barrel",
    "Flying Machine": "https://clashroyale.fandom.com/wiki/Flying_Machine",
    "Wall Breakers": "https://clashroyale.fandom.com/wiki/Wall_Breakers",
    "Goblin Giant": "https://clashroyale.fandom.com/wiki/Goblin_Giant",
    "Fisherman": "https://clashroyale.fandom.com/wiki/Fisherman",
    "Magic Archer": "https://clashroyale.fandom.com/wiki/Magic_Archer",
    "Electro Dragon": "https://clashroyale.fandom.com/wiki/Electro_Dragon",
    "Firecracker": "https://clashroyale.fandom.com/wiki/Firecracker",
    "Mighty Miner": "https://clashroyale.fandom.com/wiki/Mighty_Miner",
    "Battle Healer": "https://clashroyale.fandom.com/wiki/Battle_Healer",
    "Skeleton King": "https://clashroyale.fandom.com/wiki/Skeleton_King",
    "Archer Queen": "https://clashroyale.fandom.com/wiki/Archer_Queen",
    "Golden Knight": "https://clashroyale.fandom.com/wiki/Golden_Knight",
    "Monk": "https://clashroyale.fandom.com/wiki/Monk",
    "Skeleton Dragons": "https://clashroyale.fandom.com/wiki/Skeleton_Dragons",
    "Mother Witch": "https://clashroyale.fandom.com/wiki/Mother_Witch",
    "Electro Spirit": "https://clashroyale.fandom.com/wiki/Electro_Spirit",
    "Electro Giant": "https://clashroyale.fandom.com/wiki/Electro_Giant",
    "Phoenix": "https://clashroyale.fandom.com/wiki/Phoenix",
    "Little Prince": "https://clashroyale.fandom.com/wiki/Little_Prince",
    "Goblin Demolisher": "https://clashroyale.fandom.com/wiki/Goblin_Demolisher",
    "Goblin Machine": "https://clashroyale.fandom.com/wiki/Goblin_Machine",
    "Suspicious Bush": "https://clashroyale.fandom.com/wiki/Suspicious_Bush",
    "Goblinstein": "https://clashroyale.fandom.com/wiki/Goblinstein",
    "Rune Giant": "https://clashroyale.fandom.com/wiki/Rune_Giant",
    "Berserker": "https://clashroyale.fandom.com/wiki/Berserker",
    "Boss Bandit": "https://clashroyale.fandom.com/wiki/Boss_Bandit",

    # BUILDINGS
    "Cannon": "https://clashroyale.fandom.com/wiki/Cannon",
    "Goblin Hut": "https://clashroyale.fandom.com/wiki/Goblin_Hut",
    "Mortar": "https://clashroyale.fandom.com/wiki/Mortar",
    "Inferno Tower": "https://clashroyale.fandom.com/wiki/Inferno_Tower",
    "Bomb Tower": "https://clashroyale.fandom.com/wiki/Bomb_Tower",
    "Barbarian Hut": "https://clashroyale.fandom.com/wiki/Barbarian_Hut",
    "Tesla": "https://clashroyale.fandom/wiki/Tesla",
    "Elixir Collector": "https://clashroyale.fandom.com/wiki/Elixir_Collector",
    "X-Bow": "https://clashroyale.fandom.com/wiki/X-Bow",
    "Tombstone": "https://clashroyale.fandom.com/wiki/Tombstone",
    "Furnace": "https://clashroyale.fandom.com/wiki/Furnace",
    "Goblin Cage": "https://clashroyale.fandom.com/wiki/Goblin_Cage",
    "Goblin Drill": "https://clashroyale.fandom.com/wiki/Goblin_Drill",

    # SPELLS
    "Fireball": "https://clashroyale.fandom.com/wiki/Fireball",
    "Arrows": "https://clashroyale.fandom.com/wiki/Arrows",
    "Rage": "https://clashroyale.fandom.com/wiki/Rage",
    "Rocket": "https://clashroyale.fandom.com/wiki/Rocket",
    "Freeze": "https://clashroyale.fandom.com/wiki/Freeze",
    "Poison": "https://clashroyale.fandom.com/wiki/Poison",
    "Graveyard": "https://clashroyale.fandom.com/wiki/Graveyard",
    "The Log": "https://clashroyale.fandom.com/wiki/The_Log",
    "Tornado": "https://clashroyale.fandom.com/wiki/Tornado",
    "Mirror": "https://clashroyale.fandom.com/wiki/Mirror",
    "Lightning": "https://clashroyale.fandom.com/wiki/Lightning",
    "Earthquake": "https://clashroyale.fandom.com/wiki/Earthquake",
    "Barbarian Barrel": "https://clashroyale.fandom.com/wiki/Barbarian_Barrel",
    "Heal Spirit": "https://clashroyale.fandom.com/wiki/Heal_Spirit",
    "Royal Delivery": "https://clashroyale.fandom.com/wiki/Royal_Delivery"
}

# 2) Твои кастомные карты
CUSTOM_CARDS = {
    "Роналдо": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Cristiano_Ronaldo_2018.jpg",
    "🕵️‍♂️ Шпион": "https://uxwing.com/wp-content/themes/uxwing/download/crime-security-military-law/spy-icon.png",
    "Скелет с дубиной": "https://masterpiecer-images.s3.yandex.net/3a1bb42842a311ee9ac206311dffedfc:upscaled",
    "Кот Леаперд": "https://avatars.mds.yandex.net/i?id=5f9a696fb3a53b643d21338072da1315_l-12892887-images-thumbs&n=13",
    "Аликсей Зеленый": "https://avatars.mds.yandex.net/i?id=fe3d50314da6aef0a99833565b55af39ff44ee14-5877739-images-thumbs&n=13",
    "Дисерт Тыгл": "https://static.wikia.nocookie.net/standoff-2/images/7/7b/Превью_—_Desert_Eagle_%22Aureate%22.png/revision/latest?cb=20240810204225&path-prefix=ru",
    "Леон": "https://i.pinimg.com/originals/82/22/81/822281d242a5840d454c4bd0200b2ba2.jpg?nii=t",
    "Эль Примо": "https://klev.club/uploads/posts/2023-10/thumbs/1698491303_klev-club-p-risunki-bravo-stars-el-primo-1.png"
}

ALL_CARDS = BASE_CARDS | CUSTOM_CARDS


SPECIAL_CARD = "Роналдо"
SPY_CARD = "🕵️‍♂️ Шпион"

# состояния
SELECT_MAX_SPY, SELECT_SPY_CHANCE, CUSTOM_SPY_CHANCE, CHOOSING = range(4)


# старт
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
    return SELECT_MAX_SPY


# после выбора кол-ва игроков — выбираем макс. шпионов
async def choose_max_spy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    count = int(query.data.split("_")[1])
    context.user_data["player_count"] = count

    max_spies = count - 1
    buttons = []
    for i in range(1, max_spies + 1):
        buttons.append([InlineKeyboardButton(str(i), callback_data=f"maxspy_{i}")])

    await query.message.delete()
    await query.message.reply_text(
        "📌 Сколько максимум шпионов может быть в игре?",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

    return SELECT_SPY_CHANCE


# выбор вероятности появления шпионов
async def select_spy_chance_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data.startswith("maxspy_"):
        max_spies = int(data.split("_")[1])
        context.user_data["max_spies"] = max_spies

        await query.message.delete()

        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("10%", callback_data="chance_10"),
                InlineKeyboardButton("25%", callback_data="chance_25"),
                InlineKeyboardButton("50%", callback_data="chance_50")
            ],
            [
                InlineKeyboardButton("75%", callback_data="chance_75"),
                InlineKeyboardButton("100%", callback_data="chance_100")
            ],
            [
                InlineKeyboardButton("Ваш выбор", callback_data="chance_custom")
            ]
        ])

        await query.message.reply_text(
            "🧠 Выбери шанс появления доп. шпионов:",
            reply_markup=keyboard
        )

        return CUSTOM_SPY_CHANCE


# обработка кнопок шансов
async def select_spy_chance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data.startswith("chance_") and query.data != "chance_custom":
        chance = int(query.data.split("_")[1])
        context.user_data["spy_chance"] = chance
        await query.message.delete()
        return await generate_and_start(update, context)
    else:
        await query.message.reply_text("📩 Введи процент (0–100):")
        return CUSTOM_SPY_CHANCE


# ручной ввод процента
async def custom_spy_chance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    try:
        chance = int(text)
        if chance < 0 or chance > 100:
            raise ValueError
    except ValueError:
        await update.message.reply_text("❗ Введи число от 0 до 100:")
        return CUSTOM_SPY_CHANCE

    context.user_data["spy_chance"] = chance
    return await generate_and_start(update, context)


# генерация шпионов + раунд карт
async def generate_and_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    player_count = context.user_data["player_count"]
    max_spies = context.user_data["max_spies"]
    spy_chance = context.user_data["spy_chance"]

    spies = [SPY_CARD]
    for _ in range(max_spies - 1):
        if random.randint(1, 100) <= spy_chance:
            spies.append(SPY_CARD)

    context.user_data["cards"] = generate_cards_with_spies(player_count, spies)
    context.user_data["idx"] = 0
    context.user_data["total"] = player_count

    return await ask_next(update, context)


# логика генерации карт
def generate_cards_with_spies(player_count, spies):
    cards = []

    # выбираем одну карту на раунд
    # 0.25% шанс на кастомную карту (кроме шпионов)
    if random.random() < 0.0025:
        # выбираем случайную кастомную карту (кроме шпиона)
        normal_customs = [k for k in CUSTOM_CARDS if k != SPY_CARD]
        chosen_card = random.choice(normal_customs)
    else:
        # выбираем обычную карту из ALL_CARDS (без шпионов и спец)
        normal_pool = [c for c in ALL_CARDS if c not in (SPY_CARD, SPECIAL_CARD)]
        chosen_card = random.choice(normal_pool)

    # всем игрокам по умолчанию даём эту карту
    cards = [chosen_card] * player_count

    # распределяем шпионов
    for spy in spies:
        idx = random.randrange(player_count)
        cards[idx] = spy

    return cards





# показывает следующую карту
async def ask_next(update: Update, context: ContextTypes.DEFAULT_TYPE):
    idx = context.user_data["idx"]
    total = context.user_data["total"]

    if idx >= total:
        await context.bot.send_message(
            update.effective_chat.id,                                   
            "✅ Все карты раскрыты!\nНапиши /start чтобы снова сыграть."
        )
        return ConversationHandler.END

    keyboard = InlineKeyboardMarkup.from_row([
        InlineKeyboardButton("Раскрыть карту", callback_data="reveal_card")
    ])

    await context.bot.send_message(
        update.effective_chat.id,
        f"👤 Игрок {idx+1}, раскрой свою карту:",
        reply_markup=keyboard
    )

    return CHOOSING


# показывает карту
async def reveal_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    idx = context.user_data["idx"]
    card = context.user_data["cards"][idx]
    photo_url = ALL_CARDS.get(card)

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
            caption=f"🎴 {card}",
            reply_markup=keyboard
        )
    else:
        await context.bot.send_message(
            update.effective_chat.id,
            f"🎴 {card}",
            reply_markup=keyboard
        )

    return CHOOSING


# скрываем карту и идём дальше
async def hide_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    try:
        await query.message.delete()
    except:
        pass

    context.user_data["idx"] += 1
    return await ask_next(update, context)


# отмена
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Игра отменена.")
    return ConversationHandler.END


if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            SELECT_MAX_SPY: [
                CallbackQueryHandler(choose_max_spy, pattern="^choose_")
            ],
            SELECT_SPY_CHANCE: [
                CallbackQueryHandler(select_spy_chance_buttons, pattern="^maxspy_")
            ],
            CUSTOM_SPY_CHANCE: [
                CallbackQueryHandler(select_spy_chance, pattern="^chance_"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, custom_spy_chance),
            ],
            CHOOSING: [
                CallbackQueryHandler(reveal_card, pattern="^reveal_card$"),
                CallbackQueryHandler(hide_card, pattern="^hide_card$"),
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(conv)
    app.add_handler(CommandHandler("start", start))

    print("🤖 Бот запущен...")
    app.run_polling()

