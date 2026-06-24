# filepath: src/i18n/ru.py

"""Русский (Russian) catalog. Mirrors the keys in `en.py`. Self-reviewed /
polished. Decisions: brand/role terms kept as English (Crowdjump, Jumper,
Launcher, USDT); informal address (ты); counts label-style to avoid
numeric-plural declension. Founder reviewed 2026-06-24 — approved as-is."""

STRINGS: dict[str, str] = {
    # --- core / menu ---
    "WELCOME": (
        "Добро пожаловать в <b>Crowdjump</b>!\n\n"
        "Запусти задачу — толпа берётся за неё.\n"
        "Зарабатывай, выполняя подходящие тебе задачи.\n\n"
        "Что хочешь сделать?"
    ),
    "HELP": (
        "<b>Crowdjump</b> — запусти задачу, толпа берётся за неё.\n\n"
        "/start — главное меню\n"
        "/launch — создать задачу (ты платишь, Jumper'ы выполняют)\n"
        "/browse — открытые задачи, за которые можно взяться\n"
        "/mytasks — задачи, которые ты запустил\n"
        "/myjumps — задачи, за которые ты взялся\n"
        "/profile — твой аккаунт и статус верификации\n"
        "/lang — сменить язык\n"
        "/cancel — прервать текущее действие"
    ),
    "GROUP_REJECT": "Я работаю только в личных чатах — напиши мне напрямую.",
    "CANCELLED": "Отменено. В главное меню: /start",
    "NOTHING_TO_CANCEL": "Нет активных действий. /start — меню.",
    "GENERIC_ERROR": "На моей стороне что-то пошло не так. Попробуй ещё раз.",
    "API_UNREACHABLE": "Сейчас не могу связаться с сервером Crowdjump — попробуй через минуту.",
    "API_ERROR_PREFIX": "Так нельзя: {detail}",
    "PROFILE_TEMPLATE": (
        "<b>Твой профиль</b>\n"
        "Telegram: @{handle}\n"
        "E-mail: {email}\n"
        "Верификации: {verifications}\n"
        "Рейтинг доверия: {trust}\n\n"
        "<i>Проверка личности скоро появится — верифицированные Jumper'ы получают доступ "
        "к большему числу задач.</i>"
    ),

    # --- language picker ---
    "CHOOSE_LANGUAGE": "🌐 Choose your language / Dilinizi seçin / Выберите язык:",
    "LANGUAGE_SET": "✅ Язык установлен: <b>Русский</b>.",
    "BTN_CHANGE_LANGUAGE": "🌐 Язык",

    # --- F2 onboarding explainer (shown once, after the first language pick) ---
    "EXPLAINER_INTRO": (
        "🐦 <b>Crowdjump — это рабочая сила из реальных, проверенных людей, "
        "и ты сам выбираешь, кто именно.</b>\n\n"
        "Реальные люди (возраст, город и интересы — на твой выбор) по-настоящему "
        "выполняют задачу и подтверждают это на видео — никаких ботов, никаких фейков. "
        "Поскольку вовлечённость <b>настоящая</b>, алгоритм воспринимает её как "
        "настоящую. Именно это тебя и выделяет."
    ),
    "EXPLAINER_USES": (
        "<b>С Crowdjump ты можешь:</b>\n\n"
        "📈 Получить реальные лайки, подписки и просмотры от именно той аудитории, что "
        "нужна — по возрасту, городу, даже вузу — чтобы обойти алгоритм, охватить гораздо "
        "больше людей и, возможно, попасть в <b>Рекомендации</b>.\n\n"
        "🧪 Показать своё приложение реальным пользователям — они правда его пробуют, "
        "говорят, что думают, и некоторые могут остаться.\n\n"
        "📊 Дать посту в LinkedIn или Reddit реальный охват и вовлечённость.\n\n"
        "⭐ Получить честные отзывы от реальных людей, которые действительно пользуются "
        "твоим продуктом или посещают твоё заведение.\n\n"
        "…и многое другое."
    ),
    "BTN_GOT_IT": "Понятно — поехали 🚀",

    # --- browse / jump ---
    "BROWSE_EMPTY": "Сейчас нет открытых задач — загляни попозже!",
    "BROWSE_CARD": (
        "<b>Задача {index} из {total}</b>\n\n"
        "📝 {desc}\n\n"
        "💵 Твой заработок: <b>{you_earn} USDT</b>\n"
        "🐦 Мест: {num_jumpers}\n"
        "🏷 Категория: {category}\n"
        "✅ {approval}"
    ),
    "JUMP_ACTIVE": (
        "🐦 Ты взялся за задачу <b>#{task_id}</b>! Выполни её с записью экрана, "
        "затем отправь подтверждение через /myjumps."
    ),
    "JUMP_PENDING": (
        "⏳ Заявка на задачу <b>#{task_id}</b> отправлена — Launcher одобряет Jumper'ов "
        "вручную. Результат увидишь в /myjumps."
    ),

    # --- my jumps ---
    "MY_JUMPS_EMPTY": "Ты ещё ни за что не взялся. Попробуй /browse!",
    "MY_JUMPS_HEADER": "<b>Взятые задачи</b>",
    "MY_JUMPS_TRUNCATED": "<i>…показано {shown} из {total}</i>",
    "FORFEITED_OK": "🏳️ Ты отказался от задачи #{task_id}. Место снова свободно.",

    # --- my tasks (Launcher) ---
    "MY_TASKS_EMPTY": "Ты ещё ничего не запустил. Попробуй /launch!",
    "MY_TASKS_HEADER": "<b>Запущенные тобой задачи</b>",
    "MY_TASKS_TRUNCATED": "<i>…показано {shown} из {total}</i>",
    "TASK_JUMPS_EMPTY": "У задачи #{task_id} пока нет Jumper'ов.",
    "TASK_JUMPS_HEADER": "<b>Jumper'ы задачи #{task_id}</b>",

    # --- launch flow ---
    "LAUNCH_ASK_DESC": (
        "<b>Шаг 1/6 · Описание</b>\nЧто должны делать Jumper'ы? Опиши задачу своими словами."
    ),
    "LAUNCH_DESC_INVALID": "Опиши задачу в пределах 1–5000 символов.",
    "LAUNCH_ASK_BUDGET": (
        "<b>Шаг 2/6 · Бюджет</b>\nОбщий бюджет задачи в USDT (просто число, напр. 50):"
    ),
    "LAUNCH_ASK_YOU_EARN": "<b>Шаг 2/6 · Оплата</b>\nСколько зарабатывает каждый Jumper? (напр. 5)",
    "LAUNCH_ASK_NUM_JUMPERS": "<b>Шаг 2/6 · Jumper'ы</b>\nСколько Jumper'ов тебе нужно? (напр. 10)",
    "LAUNCH_NUMBER_INVALID": "Это не похоже на положительное число — попробуй ещё раз (напр. 50):",
    "LAUNCH_COUNT_INVALID": "Введи целое число от 1 до 10000:",
    "LAUNCH_EARN_EXCEEDS_BUDGET": (
        "Один Jumper не может заработать больше, чем весь бюджет ({budget}). Введи число поменьше:"
    ),
    "LAUNCH_BUDGET_SHORT": (
        "На это нужно {total}, а твой бюджет {budget}.\n"
        "С такой оплатой ты потянешь максимум <b>{max_affordable}</b> Jumper'ов — "
        "введи число поменьше:"
    ),
    "LAUNCH_ASK_LOCATION": (
        "<b>Шаг 3/6 · Фильтры — местоположение</b>\n"
        "Откуда должны быть Jumper'ы? Пиши свободно (напр. <i>Германия</i>, "
        "<i>Стамбул</i>, <i>EMEA, кроме России</i>) — или пропусти:"
    ),
    "LAUNCH_ASK_AGE": "<b>Шаг 3/6 · Фильтры — возраст</b>\nВыбери диапазон или напиши, напр. <i>21-30</i>:",
    "LAUNCH_AGE_INVALID": (
        "Напиши возрастной диапазон, напр. <i>21-30</i> (или <i>18-</i> для 18+), или нажми кнопку:"
    ),
    "LAUNCH_ASK_GENDER": "<b>Шаг 3/6 · Фильтры — пол</b>",
    "LAUNCH_ASK_DEADLINE": (
        "<b>Шаг 4/6 · Срок</b>\nЗа сколько дней нужно выполнить задачу? "
        "Введи число дней или пропусти:"
    ),
    "LAUNCH_DEADLINE_INVALID": "Целое число дней от 1 до 365, или пропусти:",
    "LAUNCH_ASK_MANUAL": (
        "<b>Шаг 5/6 · Одобрение Jumper'ов</b>\n"
        "Автоматически принимать всех подходящих или одобрять каждого Jumper'а самому?"
    ),
    "LAUNCH_SUMMARY": (
        "<b>Шаг 6/6 · Подтверди задачу</b>\n\n"
        "📝 {desc}\n\n"
        "💰 Бюджет: {budget} USDT\n"
        "🐦 Jumper'ов: {num_jumpers} × {you_earn} USDT\n"
        "🎯 Кто: {filters}\n"
        "⏰ Срок: {deadline}\n"
        "✅ Режим: {approval}\n\n"
        "Запускаем?"
    ),
    "LAUNCH_AUDIENCE_LINE": "👥 Подходящих верифицированных Jumper'ов сейчас: <b>{audience}</b>",
    "LAUNCH_DONE": (
        "🚀 <b>Задача #{task_id} запущена!</b>\n"
        "Теперь её видят Jumper'ы (мест: {num_jumpers}).\n\n"
        "<i>Эскроу-финансирование появится вместе с платёжным модулем — пока в этой "
        "dev-сборке задачи запускаются без финансирования.</i>"
    ),

    # --- submit proof ---
    "SUBMIT_ASK_FILE": (
        "📤 <b>Отправь подтверждение для задачи #{task_id}</b>\n"
        "Отправь запись экрана видео или файлом (до {limit} МБ)."
    ),
    "FILE_TOO_BIG": (
        "Этот файл {size_mb} МБ — сейчас я принимаю максимум <b>{limit} МБ</b>.\n\n"
        "Совет: обрежь запись, оставив только саму задачу, или экспортируй в 720p. "
        "Затем отправь снова."
    ),
    "SUBMIT_RECEIVED_STUB": (
        "📨 Получил твою запись для задачи #{task_id}!\n"
        "<i>Проверка скоро появится в этой dev-сборке — файл пока не сохранён, "
        "а твоё участие остаётся активным.</i>"
    ),
    "SUBMIT_DONE": (
        "✅ Подтверждение для задачи #{task_id} отправлено!\n"
        "<i>Launcher проверит твою запись.</i>"
    ),
    "SUBMIT_NOT_A_FILE": "Отправь запись экрана видео или файлом — или /cancel.",

    # --- identity verification ---
    "VERIFY_CONSENT": (
        "🪪 <b>Подтверди свою личность</b>\n"
        "Чтобы подтвердить возраст, пол и местоположение, мы попросим фото документа "
        "и короткое селфи-видео. Оператор проверит их, запишет подтверждённые данные, "
        "а исходные файлы затем удаляются.\n\n"
        "Нажми <b>Согласен</b>, чтобы дать согласие на обработку персональных данных, или /cancel."
    ),
    "VERIFY_ASK_ID": (
        "📸 Отправь чёткое <b>фото документа</b> "
        "(паспорт, удостоверение личности или водительские права)."
    ),
    "VERIFY_ASK_SELFIE": "🤳 Теперь отправь короткое <b>селфи-видео</b> (несколько секунд).",
    "VERIFY_DONE": (
        "✅ Спасибо — подтверждения получены.\n"
        "<i>Оператор проверит их, и твои подтверждённые данные появятся в профиле.</i>"
    ),
    "VERIFY_NOT_A_PHOTO": "Отправь <b>фото</b> документа (или файл) — или /cancel.",
    "VERIFY_NOT_A_VIDEO": "Отправь короткое <b>селфи-видео</b> (или файл) — или /cancel.",

    # --- inline callback answers + flood notices ---
    "CB_APPROVED": "Одобрено ✅",
    "CB_DECLINED": "Отклонено",
    "CB_JUMPED": "Взялся! 🐦",
    "CB_CANCELLED": "Отменено",
    "CB_FORFEITED": "Отказ",
    "CB_STARTING_OVER": "Начинаем заново",
    "FLOOD_MSG": "Полегче — дай мне секунду. 🐦",
    "FLOOD_CALLBACK": "Помедленнее 🐦",
    "CLARIFY_ASK_ANSWER": "Напиши свой ответ:",
    "CLARIFY_ASK_EDIT": "Переформулируй задачу — что должны делать Jumper'ы?",
    "CARD_TASK_CREATED": "Задача создана.",
    "CARD_CANCELLED": "Отменено.",
    "CARD_CANT_LAUNCH": "Пока нельзя запустить: {detail}",

    # --- button / keyboard labels ---
    "BTN_LAUNCH": "🚀 Запустить задачу",
    "BTN_BROWSE": "👀 Смотреть задачи",
    "BTN_MY_TASKS": "📋 Мои задачи",
    "BTN_MY_JUMPS": "🐦 Мои взятые",
    "BTN_PROFILE": "👤 Профиль",
    "BTN_HELP": "❓ Помощь",
    "BTN_CANCEL": "✖️ Отмена",
    "OPT_ANYWHERE": "🌍 Где угодно (пропустить)",
    "OPT_AGE_18_25": "18–25",
    "OPT_AGE_25_35": "25–35",
    "OPT_AGE_18_PLUS": "18+",
    "OPT_AGE_ANY": "Любой возраст (пропустить)",
    "OPT_FEMALE": "Женский",
    "OPT_MALE": "Мужской",
    "OPT_GENDER_ANY": "Любой (пропустить)",
    "OPT_NO_DEADLINE": "Без срока (пропустить)",
    "OPT_AUTO_ACCEPT": "⚡ Авто-приём Jumper'ов",
    "OPT_MANUAL_APPROVE": "✅ Одобрю каждого сам",
    "OPT_LAUNCH_IT": "🚀 Запустить",
    "OPT_START_OVER": "↩️ Начать заново",

    # --- nav / per-item action buttons + dynamic labels ---
    "BTN_PREV": "⬅️ Назад",
    "BTN_NEXT": "Вперёд ➡️",
    "BTN_MENU": "↩️ Меню",
    "BTN_JUMP_ON": "🐦 Взяться",
    "BTN_FORFEIT": "🏳️ Отказаться #{id}",
    "BTN_SUBMIT_PROOF": "📤 Отправить подтверждение #{id}",
    "BTN_JUMPERS_OF": "👥 Jumper'ы #{id}",
    "BTN_APPROVE_JUMPER": "✅ Одобрить {id}",
    "BTN_DECLINE_JUMPER": "❌ Отклонить {id}",
    "CANT_JUMP_PREFIX": "Нельзя взяться: {detail}",
    "APPROVAL_MANUAL": "ручное одобрение",
    "APPROVAL_AUTO": "авто-приём",
    "CARD_LAUNCH_UNDERSTOOD": "🚀 Запустить как есть",
    "CARD_EDIT_BTN": "✏️ Изменить",
}
