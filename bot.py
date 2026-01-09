import telebot
from telebot import types
from datetime import datetime
import json
from collections import Counter
import io, time
import logging

# --- 1. КОНФИГУРАЦИЯ БОТА И АДМИНИСТРАЦИИ ---

# ⚠️ ВАЖНО: ЗАМЕНИТЕ ЭТИ ЗНАЧЕНИЯ!
BOT_TOKEN = '8559998221:AAHWZBm5OiITBZHRkoq1Zm9qbTGUAWq8yG4' 
ADMIN_ID = 8318867685  # ⬅️ ПРОВЕРЬТЕ СВОЙ ЛИЧНЫЙ ID!
DATA_FILE = 'users_data.json'
PRESIDENT_USERNAME = "@tigovanews" 

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
bot = telebot.TeleBot(BOT_TOKEN, parse_mode='Markdown')

# --- 2. ГЛОБАЛЬНЫЕ ДАННЫЕ И БАЗА ДАННЫХ ---

JOBS_LIST = ["Программист", "Аналитик", "Инженер", "Врач", "Учитель", "Строитель", "Электрик", "Повар", "Водитель", "Менеджер", "Маркетолог", "Дизайнер", "Архитектор", "Бухгалтер", "Юрист", "Фитнес-тренер", "Парикмахер", "Курьер", "Сварщик", "Медсестра"]
USER_PROFILES = {}
REGISTRATION_STATE = {} 
ADMIN_ACTION_STATE = {} 
# Ключ: int (admin_msg_id), Значение: {'user_id': uid, 'question': text, 'status': 'new'}
ACTIVE_QUESTIONS = {} 

# --- КОНСТАНТЫ ДЛЯ ИНФОРМАЦИОННОГО ЦЕНТРА (Полное наполнение) ---
ANTHEM_TEXT = "🎶 **ГИМН ГОСУДАРСТВА ТИГОВА** 🎶\n---------------------------------------\n**(Куплет 1)**\nВелика Тигова, страна великая,\nСлавная и могучая, во имя её красоты.\nГоры, реки, и леса зеленые,\nМы воздаем тебе почести, о, великая Тигова.\n\n**(Припев)**\n**Тигова, Тигова, мощь твоя велика,**\n**Слава тебе, наша родина, вечно ты цвети.**\n**Тигова, Тигова, земля надежная,**\n**Пусть гордость и сила твоя всегда с нами будет.**\n\n**(Куплет 2)**\nТвои поля золотые и небеса голубые,\nТвоя история велика, твой народ сильный.\nВ борьбе за свободу и мир нерушимый,\nТигова, мы всегда за тебя, наша страна могучая.\n\n**(Припев)**\n**Тигова, Тигова, мощь твоя велика,**\n**Слава тебе, наша родина, вечно ты цвети.**\n**Тигова, Тигова, земля надежная,**\n**Пусть гордость и сила твоя всегда с нами будет.**\n\n**(Мост)**\nМы возвеличим тебя, о великая Тигова,\nС любовью и преданностью, всегда наша родина.\nМы будем с тобой, навсегда и вечно,\nТигова, Тигова, мощь твоя велика.\n\n**(Припев)**\n**Тигова, Тигова, мощь твоя велика,**\n**Слава тебе, наша родина, вечно ты цвети.**\n**Тигова, Тигова, земля надежная,**\n**Пусть гордость и сила твоя всегда с нами будет.**"

LAWS_TEXT = "⚖️ **ЗАКОНЫ ГОСУДАРСТВА ТИГОВА (КОДЕКС)**\n---------------------------------------\n**Статья 1. Мелкая кража:** 5 минут лишения свободы. Побег/отказ 2х срок + снижение званием.\n**Статья 1.2. Кража:** 10 минут лишения свободы. Побег/отказ 2х срок + снижение званием.\n**Статья 1.3. Огромная кража (оружие, рюкзаки и т.д.):** 30 минут лишения свободы. Побег/отказ 2х срок + понижение в звании (2х).\n\n**Статья 2. Маты/курение в запрещённых местах:** Предупреждение. 3 предупреждения = 5 минут лишения свободы. Побег/отказ 2х срок + понижение в звании.\n\n**Статья 3. Избиение человека:** 20 минут лишения свободы. Побег/отказ 2х срок + понижение в звании.\n**Статья 4. Оскорбление родины:** 50 минут лишения свободы. Побег/отказ 2х срок + понижение в звании.\n**Статья 5. Разрушение построек:** 20 минут лишения свободы. Побег/отказ 2х срок + понижение в звании.\n**Статья 6. Непослушание людям высших званий (в профессии):** Предупреждение. 3 предупреждения = понижение в звании.\n**Статья 7. Помеха человеку:** 5 минут лишения свободы. Побег/отказ 2х срок + понижение в звании.\n**Статья 8. Предательством родины:** 60 минут лишения свободы. Побег/отказ 2х срок + лишение гражданства.\n**Статья 9. Унижение человека:** 30 минут лишения свободы. Побег/отказ 2х срок + понижение в звании/штрафом 1000 тиг.\n**Статья 10. Брать вещи без спроса:** 5 минут лишения свободы/штраф 100 тиг. Отказ выполнять наказание = 2х срок/штраф + понижение в звании.\n"

CONSTITUTION_TEXT = "📜 **КОНСТИТУЦИЯ ГОСУДАРСТВА ТИГОВА**\n---------------------------------------\n**Глава I. Основы конституционного строя.**\n**Статья 1.** Тигова есть суверенное, демократическое, правовое государство.\n**Статья 2.** Человек, его права и свободы являются высшей ценностью.\n**Статья 3.** Единственным источником власти является народ Тиговы.\n**Статья 4.** Государственный язык Тиговы – Тиговский.\n\n**Глава II. Права и свободы человека и гражданина.**\n**Статья 17.** В Тигове признаются и гарантируются права и свободы человека и гражданина согласно общепризнанным принципам.\n**Статья 20.** Каждый имеет право на жизнь.\n**Статья 23.** Каждый имеет право на неприкосновенность частной жизни.\n**Статья 26.** Каждый имеет право на образование.\n\n**Глава IV. Президент Тиговы.**\n**Статья 80.** Президент является главой государства, гарантом Конституции.\n**Статья 81.** Президент избирается гражданами сроком на 5 лет.\n**Статья 87.** Президент издает указы и распоряжения, которые обязательны для исполнения на всей территории Тиговы."

TIGOVA_LANGUAGE_TEXT = "🗣️ **ТИГОВСКОЙ ЯЗЫК (ОСНОВНЫЕ ПРАВИЛА)**\n---------------------------------------\nТиговский язык — это язык, на котором говорят в Государстве Тигова.\n\n**1. Свобода слова:** Разрешено использование как русского, так и других языков, но официальные обращения и документы ведутся на русском языке, считающемся основой Тиговского.\n**2. Обращение к Президенту:** При обращении к Президенту или высокопоставленным чиновникам обязательно использование вежливой формы (Вы, Ваше Превосходительство).\n**3. Запрет на оскорбления:** Строго запрещено использование оскорблений в адрес государства, его символов и граждан (см. **Законы Тиговы**).\n**4. Приветствие:** Стандартное приветствие: «Слава Тигове!» (ответ: «Слава!»)."

ABOUT_TIGOVA_TEXT = "🛡️ **О ГОСУДАРСТВЕ ТИГОВА**\n---------------------------------------\n**История:** Государство Тигова было основано 2023 году, Президентом является @tigovanews. Изначально это было небольшое поселение, но благодаря усилиям граждан и мудрому руководству, оно превратилось в сильное и независимое государство.\n\n**Города:**\n1. **Тигр-Сити (Tigr-City):** Столица и крупнейший экономический центр. Здесь расположены главные административные здания, включая Резиденцию Президента.\n2. **Зеленый Порт (Green Port):** Главный морской и торговый узел, известный своими экологическими программами.\n3. **Горный Форпост (Mountain Outpost):** Военный и научный центр, расположенный в горах, специализируется на обороне и исследованиях.\n\n**Территория:** Тигова занимает обширную виртуальную территорию, отличающуюся разнообразным ландшафтом: от зеленых лесов и рек до высоких гор."

def load_data():
    global USER_PROFILES, ACTIVE_QUESTIONS
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Убедимся, что ключи - это int
            USER_PROFILES = {int(k): v for k, v in data.get('profiles', {}).items() if str(k).isdigit()}
            raw_questions = data.get('active_questions', {})
            ACTIVE_QUESTIONS = {int(k): v for k, v in raw_questions.items() if str(k).isdigit()}
        logging.info(f"✅ Данные загружены. Профилей: {len(USER_PROFILES)}, Активных вопросов: {len(ACTIVE_QUESTIONS)}")
    except (FileNotFoundError, json.JSONDecodeError):
        logging.warning("⚠️ Файл БД не найден или поврежден. Начинаем с пустой БД.")
    except Exception as e:
        logging.error(f"❌ Ошибка при загрузке: {e}")

def save_data():
    global USER_PROFILES, ACTIVE_QUESTIONS
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            # При сохранении ключи в JSON должны быть строками
            json.dump({
                'profiles': {str(k): v for k, v in USER_PROFILES.items()},
                'active_questions': {str(k): v for k, v in ACTIVE_QUESTIONS.items()}
            }, f, indent=4, ensure_ascii=False)
    except Exception as e:
        logging.error(f"❌ Критическая ошибка при сохранении: {e}")

load_data()

# --- 3. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ И ИНТЕРФЕЙСЫ ---

def is_admin_check(user_id):
    return user_id == ADMIN_ID

def escape_markdown(text):
    """
    Строго экранирует все служебные символы MarkdownV2.
    """
    if text is None:
        return ""
    text = str(text)
    # Полный список символов, которые нужно экранировать в MarkdownV2
    escape_chars = r'_*[]()~`>#+-=|{}.!'
    # Экранируем каждый из этих символов
    for char in escape_chars:
        text = text.replace(char, f'\\{char}')
    return text


def get_all_commands(is_admin):
    commands = [
        ("`/start`", "Начать регистрацию / Показать анкету / Панель Админа"),
        ("`/profile`", "Показать вашу текущую анкету"),
        ("`/avgage`", "Узнать средний возраст граждан Государства Тигова"),
        ("`/question`", "Задать вопрос Президенту/Администрации"),
        ("`/help`", "Показать этот список команд"),
    ]
    if is_admin:
        admin_commands = [
            ("`/broadcast [текст]`", "Мгновенная рассылка (от имени Новостей)"),
            ("`/edit [user_id]`", "Начать редактирование профиля по ID"),
            ("`/delete [user_id] [причина]`", "Удалить анкету по ID"),
        ]
        commands.extend(admin_commands)
    # Здесь используется escape_markdown для описаний, но сами команды в обратных кавычках уже безопасны
    return "\n".join([f"• **{cmd}:** {escape_markdown(desc)}" for cmd, desc in commands])

def set_all_commands():
    commands = [
        types.BotCommand("/start", "Начать / Показать анкету / Панель Админа"),
        types.BotCommand("/profile", "Показать мою анкету"),
        types.BotCommand("/question", "Задать вопрос Президенту/Администрации"),
        types.BotCommand("/help", "Список команд"),
        types.BotCommand("/avgage", "Средний возраст граждан Государства Тигова"), 
    ]
    try:
        bot.set_my_commands(commands)
    except telebot.apihelper.ApiTelegramException as e:
        logging.error(f"Ошибка установки команд: {e}")

def get_edit_field_markup(target_id):
    """Меню выбора поля для редактирования администратором."""
    markup = types.InlineKeyboardMarkup(row_width=2)
    # Формат: edit_field_[FieldKey]_[UserID]
    markup.add(types.InlineKeyboardButton("ФИО", callback_data=f'edit_field_ФИО_{target_id}'),
               types.InlineKeyboardButton("Год рождения", callback_data=f'edit_field_ГодРождения_{target_id}'))
    markup.add(types.InlineKeyboardButton("Номер телефона", callback_data=f'edit_field_НомерТелефона_{target_id}'),
               types.InlineKeyboardButton("Место работы", callback_data=f'edit_field_МестоРаботы_{target_id}'))
    markup.add(types.InlineKeyboardButton("❌ Отмена", callback_data='admin_back_main'))
    return markup

def get_job_markup(page=1, items_per_page=12):
    """Меню для выбора места работы с пагинацией."""
    if page < 1: page = 1 
    start = (page - 1) * items_per_page
    end = min(start + items_per_page, len(JOBS_LIST))
    markup = types.InlineKeyboardMarkup(row_width=3)
    
    for i in range(start, end):
        if i < len(JOBS_LIST):
             # Формат: job_select_[Index]
             markup.add(types.InlineKeyboardButton(JOBS_LIST[i], callback_data=f'job_select_{i}'))
    
    nav_buttons = []
    # Формат: job_page_[PageNumber]
    if page > 1: nav_buttons.append(types.InlineKeyboardButton("⬅️ Назад", callback_data=f'job_page_{page-1}'))
    if end < len(JOBS_LIST): nav_buttons.append(types.InlineKeyboardButton(f"Вперед ({page+1}) ➡️", callback_data=f'job_page_{page+1}'))
    if nav_buttons: markup.add(*nav_buttons)
    
    # Формат: reg_job_manual
    markup.add(types.InlineKeyboardButton("✍️ Нет в списке (Ввести вручную)", callback_data='reg_job_manual'))
    return markup

def get_info_center_markup(is_admin=False):
    """Меню информационного центра."""
    markup = types.InlineKeyboardMarkup(row_width=1)
    # Формат: info_[SectionKey]_[AdminOrUser]
    admin_tag = '_admin' if is_admin else '_user'
    
    markup.add(types.InlineKeyboardButton("🛡️ О ГОСУДАРСТВЕ ТИГОВА (История, Города)", callback_data='info_about_tigova'+admin_tag))
    markup.add(types.InlineKeyboardButton("📜 КОНСТИТУЦИЯ (Ключе положения)", callback_data='info_constitution'+admin_tag))
    markup.add(types.InlineKeyboardButton("⚖️ ЗАКОНЫ ГОСУДАРСТВА ТИГОВА", callback_data='info_laws'+admin_tag))
    markup.add(types.InlineKeyboardButton("🗣️ ТИГОВСКОЙ ЯЗЫК (Правила)", callback_data='info_language'+admin_tag))
    markup.add(types.InlineKeyboardButton("🎶 ГИМН ГОСУДАРСТВА ТИГОВА (Текст)", callback_data='info_anthem'+admin_tag))
    
    back_callback = 'admin_back_main' if is_admin else 'user_back_profile'
    markup.add(types.InlineKeyboardButton("⬅️ Назад", callback_data=back_callback))
    return markup

def calculate_analytics():
    """Вычисляет статистику для панели администратора."""
    global USER_PROFILES
    total = len(USER_PROFILES)
    if total == 0: 
        return {"total": 0, "Мужчина": 0.0, "Женщина": 0.0, "avg_age": 0.0, "military_percent": 0.0, "top_jobs": ["Нет данных: 0"]}

    counts = Counter({'total_age': 0, 'valid_age_count': 0, 'military_count': 0})
    gender_counts, job_counts = Counter(), Counter()
    current_year = datetime.now().year

    for profile in USER_PROFILES.values():
        gender_counts[profile.get('Пол', 'Мужчина')] += 1
        try:
            year_of_birth = int(profile.get('ГодРождения', current_year))
            # Проверка, чтобы исключить слишком старые или нереалистично молодые даты
            if 1925 <= year_of_birth <= current_year - 5: 
                counts['total_age'] += (current_year - year_of_birth)
                counts['valid_age_count'] += 1
        except: pass
        if profile.get('Военнослужащий') == 'Да': counts['military_count'] += 1
        job_counts[profile.get('МестоРаботы', 'Не указано')] += 1

    avg_age = round(counts['total_age'] / counts['valid_age_count'], 1) if counts['valid_age_count'] > 0 else 0.0
    
    return {
        "total": total,
        "Мужчина": round((gender_counts.get('Мужчина', 0) / total) * 100, 1),
        "Женщина": round((gender_counts.get('Женщина', 0) / total) * 100, 1),
        "avg_age": avg_age,
        "military_percent": round((counts['military_count'] / total) * 100, 1),
        "top_jobs": [f"{job}: {count}" for job, count in job_counts.most_common(5)]
    }

def get_admin_main_markup(user_id):
    """Главное меню панели администратора, включая кнопку регистрации, если профиль отсутствует."""
    data = calculate_analytics()
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    # 1. Кнопка регистрации для администратора, если его профиля нет
    if user_id not in USER_PROFILES:
        markup.add(types.InlineKeyboardButton("📝 Зарегистрироваться как Гражданин", callback_data='admin_start_registration'))
        markup.add(types.InlineKeyboardButton("---", callback_data='ignore')) # Разделитель
        
    # 2. Основные кнопки
    # Формат: admin_[ActionKey]
    markup.row(
        types.InlineKeyboardButton("👁️ База Данных (Просмотр)", callback_data='admin_db_view'),
        types.InlineKeyboardButton(f"👥 Контакты ({data['total']})", callback_data='admin_contacts_page_1')
    )
    markup.row(
        types.InlineKeyboardButton("🆔 Список ID Пользователей", callback_data='admin_id_list_page_1'),
        types.InlineKeyboardButton("🛠️ РЕДАКТИРОВАТЬ ПРОФИЛЬ", callback_data='admin_edit_start')
    )
    markup.row(
        types.InlineKeyboardButton("💬 Новая Рассылка (Новости)", callback_data='admin_broadcast_start'),
        types.InlineKeyboardButton("📜 ИНФОРМАЦИОННЫЙ ЦЕНТР", callback_data='info_center_admin') 
    )
    
    unread_questions = len([q for q in ACTIVE_QUESTIONS.values() if q.get('status') == 'new'])
    q_text = f"💡 Вопросы Граждан ({unread_questions})" if unread_questions > 0 else "💡 Вопросы Граждан"
    markup.row(types.InlineKeyboardButton(q_text, callback_data='admin_view_questions'))
    
    markup.row(types.InlineKeyboardButton("🔍 Поиск по ФИО", callback_data='admin_search_start'), 
               types.InlineKeyboardButton("⬇️ Скачать БД (JSON)", callback_data='admin_export_db'))
    markup.row(types.InlineKeyboardButton("💣 Сброс Базы Данных", callback_data='admin_reset_confirm'))
    return markup

def get_profile_text(user_id):
    """Формирует текст профиля для гражданина."""
    global USER_PROFILES
    profile = USER_PROFILES.get(user_id, {})
    if not profile: return "❌ Ваш профиль не найден\\. Начните регистрацию с /start\\." # Экранируем точки
    
    # --- СТРОГОЕ ЭКРАНИРОВАНИЕ ВСЕХ ПОЛЬЗОВАТЕЛЬСКИХ ДАННЫХ ---
    fio_safe = escape_markdown(profile.get('ФИО', 'Не заполнено'))
    job_safe = escape_markdown(profile.get('МестоРаботы', 'Не заполнено'))
    city_safe = escape_markdown(profile.get('Город', 'Не заполнено'))
    
    # Номер телефона обернут в моноширинный блок (`...`)
    phone_safe = escape_markdown(profile.get('НомерТелефона', 'Не заполнено'))
    
    username_val = profile.get('Username')
    username_info = f"@{username_val}" if username_val else "Нет"
    username_display = escape_markdown(username_info)
    
    return (
        "💼 \\*\\*ВАША АНКЕТА ГРАЖДАНИНА ГОСУДАРСТВА ТИГОВА\\*\\*\n" 
        "---------------------------------------\n"
        f"\\*\\*ФИО:\\*\\* {fio_safe}\n"
        f"\\*\\*Пол:\\*\\* {escape_markdown(profile.get('Пол', 'Не заполнено'))}\n" # Пол тоже экранируем
        f"\\*\\*Год рождения:\\*\\* {escape_markdown(profile.get('ГодРождения', 'Не заполнено'))}\n"
        f"\\*\\*📞 Номер телефона:\\*\\* `{phone_safe}`\n"
        f"\\*\\*📍 Город:\\*\\* {city_safe}\n"
        f"\\*\\*🎖️ Военнослужащий:\\*\\* {escape_markdown(profile.get('Военнослужащий', 'Не заполнено'))}\n" # Военнослужащий тоже экранируем
        "---------------------------------------\n"
        f"\\*\\*🛠️ Место работы:\\*\\* {job_safe}\n"
        f"\\*\\*🌐 Юзернейм:\\*\\* {username_display}\n" 
    )

def get_admin_question_markup(admin_msg_id):
    """Генерирует кнопки для ответа на вопрос."""
    markup = types.InlineKeyboardMarkup(row_width=2)
    # Формат: admin_reply_start_[AdminMsgID]
    markup.add(
        types.InlineKeyboardButton("📝 ОТВЕТИТЬ ЛИЧНО", callback_data=f'admin_reply_start_{admin_msg_id}'),
        # Формат: admin_question_status_[AdminMsgID]_[Status]
        types.InlineKeyboardButton("✅ ПРИНЯТЬ (В работе)", callback_data=f'admin_question_status_{admin_msg_id}_in_work')
    )
    markup.add(
        types.InlineKeyboardButton("❌ ОТКЛОНИТЬ (Закрыть)", callback_data=f'admin_question_status_{admin_msg_id}_dismissed')
    )
    return markup

def update_admin_question_message(admin_msg_id, new_status):
    """Обновляет сообщение администратора после принятия/отклонения и уведомляет пользователя."""
    try:
        admin_msg_id = int(admin_msg_id) # Гарантируем INT
    except ValueError:
        logging.error(f"Не удалось преобразовать ID сообщения {admin_msg_id} в число.")
        return 

    q_data = ACTIVE_QUESTIONS.get(admin_msg_id) 
    if not q_data: 
        logging.warning(f"Данные вопроса с ID {admin_msg_id} не найдены.")
        return
    
    q_data['status'] = new_status
    save_data()
    
    user_id = q_data['user_id']
    citizen_name = USER_PROFILES.get(user_id, {}).get('ФИО', 'Неизвестно')
    
    status_emoji = {'new': '🗣️', 'in_work': '✅', 'dismissed': '❌', 'answered': '👑'}.get(new_status, '❓')
    status_text = {'new': 'НОВЫЙ', 'in_work': 'В РАБОТЕ', 'dismissed': 'ОТКЛОНЕН', 'answered': 'ОТВЕЧЕН'}.get(new_status, 'НЕИЗВЕСТНО')
    
    # Экранирование имени гражданина и текста вопроса, а также ID
    safe_citizen_name = escape_markdown(citizen_name)
    # Сохраняем неэкранированный оригинал в ACTIVE_QUESTIONS, но экранируем для отображения
    safe_question = escape_markdown(q_data['question']) 
    safe_user_id = escape_markdown(str(user_id))
    
    new_text = (
        f"{status_emoji} \\*\\*ВОПРОС ГРАЖДАНИНА \\(СТАТУС: {status_text}\\)\\*\\*\n" # Экранируем скобки и звездочки
        "---------------------------------------\n"
        f"\\*\\*От Гражданина:\\*\\* {safe_citizen_name}\n"
        f"\\*\\*ID:\\*\\* `{safe_user_id}`\n"
        f"\\*\\*Контакт:\\*\\* @{USER_PROFILES.get(user_id, {}).get('Username', 'Нет')}\n"
        "---------------------------------------\n"
        f"\\*\\*СООБЩЕНИЕ:\\*\\*\n{safe_question}"
    )
    
    # Отправляем уведомление пользователю
    if new_status != 'answered':
        # Экранируем вопрос для уведомления
        notification_question_part = escape_markdown(q_data['question'][:30]) 
        user_notification = f"🔔 \\*\\*УВЕДОМЛЕНИЕ ПО ВАШЕМУ ВОПРОСУ\\*\\*\n\nВаш вопрос \\('{notification_question_part}'\\.\\.\\.\\) был переведен в статус: \\*\\*{status_text}\\*\\*\\."
        try: bot.send_message(user_id, user_notification, parse_mode='Markdown')
        except Exception: logging.warning(f"Не удалось уведомить пользователя ID {user_id} о смене статуса.")

    # Обновляем сообщение администратора
    markup = get_admin_question_markup(admin_msg_id) if new_status not in ['dismissed', 'answered'] else None
    
    try:
        bot.edit_message_text(new_text, ADMIN_ID, admin_msg_id, reply_markup=markup, parse_mode='Markdown')
    except telebot.apihelper.ApiTelegramException as e:
        if "message is not modified" in str(e): return
        logging.error(f"Не удалось обновить сообщение с вопросом {admin_msg_id}: {e}")
        
    return new_text


# --- 4. ОБРАБОТЧИК КОМАНД (/start, /profile, /help, /avgage, /question) ---

@bot.message_handler(commands=['start', 'profile', 'help', 'avgage', 'question'])
def handle_start_profile_help(message):
    global REGISTRATION_STATE, ADMIN_ACTION_STATE, USER_PROFILES
    user_id = message.from_user.id
    command = message.text.split()[0]
    
    # 4.0. КОМАНДА: /question 
    if command == '/question':
        if user_id not in USER_PROFILES:
            return bot.send_message(user_id, "❌ Вы не зарегистрированы как гражданин\\. Используйте /start\\.", parse_mode='Markdown')
        
        # Проверяем, не находится ли админ в процессе ответа на вопрос
        if is_admin_check(user_id) and ADMIN_ACTION_STATE.get(user_id, {}).get('state', '') == 'awaiting_reply_text':
             return bot.send_message(user_id, "❌ Вы сейчас отвечаете на другой вопрос\\. Сначала завершите ответ или используйте кнопку '❌ Отмена'\\.", parse_mode='Markdown')
             
        ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_question'}
        # Кнопка: user_back_profile
        markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("❌ Отмена", callback_data='user_back_profile'))
        return bot.send_message(user_id, "💬 \\*\\*Введите ваш вопрос Президенту/Администрации Тиговы\\.\\*\\*\n\n\\*\\(Ваш вопрос будет отправлен анонимно, если у вас нет Username\\)\\*", reply_markup=markup, parse_mode='Markdown')
        
    data = calculate_analytics()
    
    # 4.1. /avgage
    if command == '/avgage':
        # avg_age - число, безопасно для Markdown
        return bot.send_message(user_id, f"📊 \\*\\*Статистика Государства Тигова\\*\\*\n\n\\*\\*Средний возраст\\*\\* зарегистрированных граждан: \\*\\*{data['avg_age']}\\*\\* лет\\.", parse_mode='Markdown')
        
    # 4.2. /help
    if command == '/help':
        is_admin = is_admin_check(user_id)
        help_text = (f"📋 \\*\\*СПИСОК КОМАНД БОТА ГОСУДАРСТВА ТИГОВА\\*\\*\n" 
                     "------------------------------------------\n" + get_all_commands(is_admin))
        return bot.send_message(user_id, help_text, parse_mode='Markdown')

    # 4.3. ЛОГИКА АДМИНИСТРАТОРА (/start)
    if is_admin_check(user_id):
        REGISTRATION_STATE.pop(user_id, None)
        
        current_state = ADMIN_ACTION_STATE.get(user_id, {}).get('state', '')
        
        # Сброс всех состояний, кроме тех, которые должны быть сохранены
        if not current_state.startswith('reg_') and current_state != 'awaiting_reply_text':
             ADMIN_ACTION_STATE.pop(user_id, None)
             
        # Все численные данные безопасны, но top_jobs нужно экранировать
        text = (
            f"👑 \\*\\*ПАНЕЛЬ АДМИНИСТРАЦИИ ГОСУДАРСТВА ТИГОВА\\*\\*\n"
            f"---------------------------------------\n"
            f"\\*\\*Всего граждан:\\*\\* `{data['total']}`\n"
            f"\\*\\*Средний возраст:\\*\\* `{data['avg_age']}` лет\n"
            f"\\*\\*Мужчин:\\*\\* `{data['Мужчина']}\\%` \\| \\*\\*Женщин:\\*\\* `{data['Женщина']}\\%`\n" # Экранируем %
            f"\\*\\*Военнослужащие:\\*\\* `{data['military_percent']}\\%`\n" # Экранируем %
            f"---------------------------------------\n"
            f"\\*\\*Топ 5 профессий:\\*\\*\n• " + "\n• ".join([escape_markdown(j) for j in data['top_jobs']])
        )
        return bot.send_message(user_id, text, reply_markup=get_admin_main_markup(user_id), parse_mode='Markdown')

    # 4.4. ЛОГИКА ПОЛЬЗОВАТЕЛЯ (Зарегистрирован /profile, /start)
    if user_id in USER_PROFILES:
        REGISTRATION_STATE.pop(user_id, None)
        ADMIN_ACTION_STATE.pop(user_id, None) 
        markup = types.InlineKeyboardMarkup(row_width=1)
        # Кнопки: info_center_user, user_ask_question, edit_job
        markup.add(types.InlineKeyboardButton("📜 Информация о Государстве", callback_data='info_center_user')) 
        markup.add(types.InlineKeyboardButton("💬 Задать Вопрос Президенту", callback_data='user_ask_question')) 
        markup.add(types.InlineKeyboardButton("🔄 Изменить Место Работы", callback_data='edit_job'))
        return bot.send_message(user_id, get_profile_text(user_id), reply_markup=markup, parse_mode='Markdown')

    # 4.5. ЛОГИКА ПОЛЬЗОВАТЕЛЯ (Начало регистрации /start)
    if user_id not in USER_PROFILES and command == '/start':
        REGISTRATION_STATE[user_id] = {'step': 'ФИО'}
        
        # Экранируем текст предупреждения
        warning_text = ("⚠️ \\*\\*ВАЖНОЕ ПРЕДУПРЕЖДЕНИЕ\\*\\*\n------------------------------------------\n"
                        "\\*\\*Здравствуйте\\!\\*\\* Просим вводить \\*\\*правильные и настоящие данные\\*\\* для регистрации в качестве \\*\\*гражданина Государства Тигова\\*\\*\\.")
        
        bot.send_message(user_id, warning_text, parse_mode='Markdown') 
        return bot.send_message(user_id, "🤝 \\*\\*Добро пожаловать\\!\\*\\* Введите ваше \\*\\*ФИО\\*\\* \\(Полностью\\)\\.", parse_mode='Markdown')

# --- 5. ОБРАБОТЧИК АДМИН-КОМАНД (/broadcast, /delete, /edit) ---
@bot.message_handler(commands=['broadcast', 'delete', 'edit'], func=lambda message: is_admin_check(message.from_user.id))
def handle_admin_commands(message):
    user_id = message.from_user.id
    command_text = message.text.split(maxsplit=1)
    command = command_text[0]
    
    if command == '/edit' and len(command_text) > 1:
        try:
            target_id = int(command_text[1].split()[0])
            if target_id not in USER_PROFILES:
                return bot.send_message(user_id, f"❌ Профиль ID `{target_id}` не найден\\.", parse_mode='Markdown')
            
            ADMIN_ACTION_STATE[user_id] = {'state': 'editing', 'target_id': target_id}
            # ID обернут в обратные кавычки
            return bot.send_message(user_id, f"🛠️ \\*\\*РЕДАКТИРОВАНИЕ ПРОФИЛЯ:\\*\\* ID `{target_id}`\\. Выберите поле:", reply_markup=get_edit_field_markup(target_id), parse_mode='Markdown')
        except ValueError:
            return bot.send_message(user_id, "❌ Неверный формат ID\\. Используйте: `/edit [user_id]`", parse_mode='Markdown')
    
    elif command == '/delete' and len(command_text) > 1:
        parts = command_text[1].split(maxsplit=1)
        try:
            target_id = int(parts[0])
            reason = parts[1] if len(parts) > 1 else "Причина не указана"
            
            if target_id not in USER_PROFILES:
                 return bot.send_message(user_id, f"❌ Профиль ID `{target_id}` не найден\\.", parse_mode='Markdown')
                 
            profile = USER_PROFILES.pop(target_id)
            save_data()
            
            # Экранируем причину удаления
            safe_reason = escape_markdown(reason)
            notification_text = (f"💥 \\*\\*ВНИМАНИЕ\\!\\*\\* Администрация Государства Тигова удалила вашу анкету\\.\n"
                                 f"\\*\\*Причина:\\*\\* {safe_reason}")
            try: bot.send_message(target_id, notification_text, parse_mode='Markdown')
            except Exception: logging.warning(f"Не удалось уведомить пользователя ID {target_id} об удалении.")
            
            # ID обернут в обратные кавычки
            return bot.send_message(user_id, f"✅ Профиль ID `{target_id}` \\(\\*\\*{escape_markdown(profile.get('ФИО', 'Неизвестно'))}\\*\\*\\) удален\\. Причина: \\*{safe_reason}\\*", parse_mode='Markdown')
        except ValueError:
            return bot.send_message(user_id, "❌ Неверный формат ID\\. Используйте: `/delete [user_id] [причина]`", parse_mode='Markdown')
    
    elif command == '/broadcast' and len(command_text) > 1:
        # Текст рассылки не экранируем, так как предполагается, что админ сам контролирует Markdown
        broadcast_text = f"📣 **НОВОСТИ ГОСУДАРСТВА ТИГОВА** 📣\n-----------------------------------------\n{command_text[1].strip()}" 
        success_count = 0
        for uid in USER_PROFILES:
            try: 
                bot.send_message(uid, broadcast_text, disable_notification=False, disable_web_page_preview=True, parse_mode='Markdown')
                success_count += 1
            except Exception: pass
        
        return bot.send_message(user_id, f"✅ Рассылка завершена\\. Отправлено {success_count} из {len(USER_PROFILES)}\\.", reply_markup=get_admin_main_markup(user_id), parse_mode='Markdown')
        
    else:
        if command == '/edit':
            ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_edit_id'}
            return bot.send_message(user_id, "Введите \\*\\*ID\\*\\* пользователя для редактирования:", parse_mode='Markdown')
        if command == '/broadcast':
             ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_broadcast_text'}
             return bot.send_message(user_id, "Введите \\*\\*текст\\*\\* рассылки:", parse_mode='Markdown')

# --- 6. ОБРАБОТЧИКИ ТЕКСТА И КОНТАКТОВ (ПОШАГОВАЯ ЛОГИКА) ---

@bot.message_handler(content_types=['text', 'contact'], func=lambda message: message.from_user.id in REGISTRATION_STATE or message.from_user.id in ADMIN_ACTION_STATE)
def handle_registration_or_admin_text(message):
    global REGISTRATION_STATE, ADMIN_ACTION_STATE, USER_PROFILES, ACTIVE_QUESTIONS
    user_id = message.from_user.id
    
    # 6.0. ПРОВЕРКА ОТМЕНЫ ДЕЙСТВИЯ (если админ вводит '❌ Отмена')
    if is_admin_check(user_id) and message.content_type == 'text' and message.text.strip() == "❌ Отмена":
        if ADMIN_ACTION_STATE.get(user_id, {}).get('state') == 'awaiting_reply_text':
             # Если отменяем ответ на вопрос, просто сбрасываем состояние и возвращаемся в меню
             ADMIN_ACTION_STATE.pop(user_id)
             bot.send_message(user_id, "❌ Ответ на вопрос отменен\\. Возврат в Админ-Меню\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
             bot.send_message(user_id, '/start', parse_mode='Markdown')
             return
        
    # 6.1. ЛОГИКА АДМИНИСТРАТОРА И ВОПРОСЫ
    if user_id in ADMIN_ACTION_STATE:
        state_data = ADMIN_ACTION_STATE[user_id]
        state = state_data.get('state')
        
        # Обработка вопроса от гражданина (Шаг 2)
        if state == 'awaiting_question':
            question_text = message.text.strip()
            citizen_name = USER_PROFILES.get(user_id, {}).get('ФИО', 'Неизвестно')
            citizen_username = f"@{message.from_user.username}" if message.from_user.username else "Нет Username"
            
            # Экранируем данные
            safe_citizen_name = escape_markdown(citizen_name)
            safe_question_text = escape_markdown(question_text)
            safe_user_id = escape_markdown(str(user_id))
            
            notification_to_admin = (
                "🗣️ \\*\\*НОВЫЙ ВОПРОС ПРЕЗИДЕНТУ/АДМИНИСТРАЦИИ \\(СТАТУС: НОВЫЙ\\)\\*\\*\n" # Экранируем
                "---------------------------------------\n"
                f"\\*\\*От Гражданина:\\*\\* {safe_citizen_name}\n"
                f"\\*\\*ID:\\*\\* `{safe_user_id}`\n"
                f"\\*\\*Контакт:\\*\\* {citizen_username}\n"
                "---------------------------------------\n"
                f"\\*\\*СООБЩЕНИЕ:\\*\\*\n{safe_question_text}"
            )
            
            try: 
                admin_msg = bot.send_message(ADMIN_ID, notification_to_admin, parse_mode='Markdown') 
                admin_msg_id = admin_msg.message_id
                
                ACTIVE_QUESTIONS[admin_msg_id] = {
                    'user_id': user_id, 
                    'question': question_text, # Сохраняем неэкранированный оригинал
                    'status': 'new',
                    'timestamp': datetime.now().isoformat()
                }
                save_data()
                bot.edit_message_reply_markup(ADMIN_ID, admin_msg_id, reply_markup=get_admin_question_markup(admin_msg_id))
                
            except Exception as e: 
                logging.error(f"Не удалось отправить или сохранить вопрос администратору: {e}")
                
            bot.send_message(user_id, "✅ \\*\\*Ваш вопрос успешно отправлен\\!\\*\\*\n\nАдминистрация Государства Тигова рассмотрит его в ближайшее время\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
            ADMIN_ACTION_STATE.pop(user_id)
            return
            
        # Обработка ответа от Администратора (Шаг 3)
        if state == 'awaiting_reply_text':
            reply_text = message.text.strip()
            target_user_id = state_data['target_user_id']
            admin_msg_id = state_data['admin_msg_id']
            
            original_question = ACTIVE_QUESTIONS.get(admin_msg_id, {}).get('question', 'Неизвестно')
            
            # Экранируем данные ответа и вопроса
            safe_reply_text = escape_markdown(reply_text)
            safe_original_question = escape_markdown(original_question[:100])
            
            response_to_citizen = (
                f"👑 \\*\\*ОТВЕТ АДМИНИСТРАЦИИ ГОСУДАРСТВА ТИГОВА\\*\\*\n"
                f"---------------------------------------\n"
                f"\\*\\*Ваш вопрос:\\*\\* \\_{safe_original_question}\\.\\.\\.\n" 
                f"\\*\\*ОТВЕТ:\\*\\*\n{safe_reply_text}" 
            )
            
            try:
                bot.send_message(target_user_id, response_to_citizen, parse_mode='Markdown')
                
                ACTIVE_QUESTIONS[admin_msg_id]['status'] = 'answered'
                save_data()
                
                citizen_name = USER_PROFILES.get(target_user_id, {}).get('ФИО', 'Неизвестно')
                new_admin_text = (
                    f"👑 \\*\\*ВОПРОС ГРАЖДАНИНА \\(СТАТУС: ОТВЕЧЕН\\)\\*\\*\n"
                    f"---------------------------------------\n"
                    f"\\*\\*Гражданин:\\*\\* {escape_markdown(citizen_name)} \\(ID: `{target_user_id}`\\)\n"
                    f"\\*\\*Ответ администрации:\\*\\* {safe_reply_text[:100]}\\.\\.\\.\n" 
                    f"\\*\\*Дата ответа:\\*\\* {datetime.now().strftime('%Y-%m-%d %H:%M')}"
                )
                
                # Обновляем сообщение администратора
                bot.edit_message_text(new_admin_text, ADMIN_ID, admin_msg_id, reply_markup=None, parse_mode='Markdown')
                
                bot.send_message(user_id, f"✅ Ответ успешно отправлен гражданину ID `{target_user_id}`\\. Возврат в меню\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
            except Exception as e:
                bot.send_message(user_id, f"❌ Не удалось отправить ответ гражданину ID `{target_user_id}`\\. Ошибка: {escape_markdown(str(e))}", parse_mode='Markdown')
            
            ADMIN_ACTION_STATE.pop(user_id)
            return

        # Логика администратора: Рассылка без команды
        if state == 'awaiting_broadcast_text':
            broadcast_text = f"📣 **НОВОСТИ ГОСУДАРСТВА ТИГОВА** 📣\n-----------------------------------------\n{message.text.strip()}" 
            success_count = 0
            for uid in USER_PROFILES:
                try: 
                    bot.send_message(uid, broadcast_text, disable_notification=False, disable_web_page_preview=True, parse_mode='Markdown')
                    success_count += 1
                except Exception: pass
            
            bot.send_message(user_id, f"✅ Рассылка завершена\\. Отправлено {success_count} из {len(USER_PROFILES)}\\.", reply_markup=get_admin_main_markup(user_id), parse_mode='Markdown')
            ADMIN_ACTION_STATE.pop(user_id)
            return
            
        # Логика администратора: Поиск по ФИО
        if state == 'awaiting_search_query':
            query = message.text.strip().lower()
            ADMIN_ACTION_STATE.pop(user_id)
            
            results = []
            for uid, profile in USER_PROFILES.items():
                if query in profile.get('ФИО', '').lower():
                    fio_safe = escape_markdown(profile.get('ФИО', 'Нет ФИО'))
                    results.append(f"• \\*\\*{fio_safe}\\*\\* \\(ID: `{uid}`, @{profile.get('Username', 'Нет')}\\)") # Экранируем

            if results:
                query_safe = escape_markdown(query)
                result_text = f"🔍 \\*\\*Результаты поиска по '{query_safe}' \\({len(results)} найдено\\):\\*\\*\n\n" + "\n".join(results)
            else:
                result_text = f"🔍 \\*\\*Поиск по '{escape_markdown(query)}'\\*\\*\n\n❌ Ничего не найдено\\."
            
            bot.send_message(user_id, result_text, reply_markup=get_admin_main_markup(user_id), parse_mode='Markdown')
            return
            
        # Логика администратора: Редактирование значения
        if state == 'awaiting_new_value':
            target_id = state_data['target_id']
            field = state_data['field']
            new_value = message.text.strip() if message.content_type == 'text' else None
            
            if field == 'НомерТелефона' and message.content_type == 'contact':
                new_value = message.contact.phone_number
            elif field == 'НомерТелефона' and message.content_type != 'contact':
                 return bot.send_message(user_id, "❌ Для номера телефона ожидалось нажатие кнопки 'Поделиться Номером Телефона'\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
            
            if not new_value: 
                 return bot.send_message(user_id, f"❌ Введите корректное значение для поля \\*\\*{field}\\*\\*\\.", parse_mode='Markdown')
            
            old_value = USER_PROFILES[target_id].get(field, 'Не указано')
            
            if field == 'ГодРождения':
                current_year = datetime.now().year
                if not new_value.isdigit() or len(new_value) != 4 or not (1925 <= int(new_value) <= current_year - 5): 
                    return bot.send_message(user_id, "❌ Некорректный год \\(1925\\-\\.\\.\\.\\)\\.", parse_mode='Markdown')
                new_value = int(new_value)
            
            USER_PROFILES[target_id][field] = new_value
            save_data()
            
            ADMIN_ACTION_STATE.pop(user_id)
            
            # Экранируем старое и новое значение
            safe_old_value = escape_markdown(str(old_value))
            safe_new_value = escape_markdown(str(new_value))
            
            notification_text = (
                f"⚠️ \\*\\*УВЕДОМЛЕНИЕ АДМИНИСТРАЦИИ ГОСУДАРСТВА ТИГОВА\\*\\*\n" 
                f"Ваш профиль был изменен администратором:\n"
                f"\\*\\*Поле:\\*\\* {field}\n"
                f"\\*\\*Старое значение:\\*\\* \\*{safe_old_value}\\*\n"
                f"\\*\\*Новое значение:\\*\\* \\*\\*{safe_new_value}\\*\\*"
            )
            try: bot.send_message(target_id, notification_text, parse_mode='Markdown')
            except Exception: logging.warning(f"Не удалось уведомить пользователя ID {target_id} об изменении профиля.")
                
            # ID обернут в обратные кавычки
            bot.send_message(user_id, f"✅ Поле \\*\\*{field}\\*\\* для ID `{target_id}` успешно обновлено на \\*\\*{safe_new_value}\\*\\*\\.\n\nВозврат в главное меню\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
            # Отправка команды для обновления меню
            bot.send_message(user_id, '/start', parse_mode='Markdown')
            return
            
        # Логика администратора: Ввод ID для редактирования
        if state == 'awaiting_edit_id' and message.text and message.text.isdigit():
            target_id = int(message.text.strip())
            
            if target_id not in USER_PROFILES:
                return bot.send_message(user_id, f"❌ Профиль ID `{target_id}` не найден\\.", parse_mode='Markdown')
            
            ADMIN_ACTION_STATE.pop(user_id) # Сбрасываем, так как переходим к inline-меню
            ADMIN_ACTION_STATE[user_id] = {'state': 'editing', 'target_id': target_id}
            
            # ID обернут в обратные кавычки
            bot.send_message(user_id, f"🛠️ \\*\\*РЕДАКТИРОВАНИЕ ПРОФИЛЯ:\\*\\* ID `{target_id}`\\. Выберите поле:", reply_markup=get_edit_field_markup(target_id), parse_mode='Markdown')
            return
            
        # 🐛 FIX (Ошибка 1): Если админ-действие не обработано (например, неверный ID), сбрасываем состояние
        bot.send_message(user_id, "❌ Некорректный ввод\\. Пожалуйста, следуйте инструкциям или используйте /start для возврата в меню\\.", parse_mode='Markdown')
        ADMIN_ACTION_STATE.pop(user_id, None) 
        return

    # 6.2. ЛОГИКА РЕГИСТРАЦИИ ПОЛЬЗОВАТЕЛЯ 
    is_admin_reg = user_id in ADMIN_ACTION_STATE and ADMIN_ACTION_STATE[user_id].get('state', '').startswith('reg_')
    
    if user_id in REGISTRATION_STATE or is_admin_reg:
        state_data = ADMIN_ACTION_STATE[user_id] if is_admin_reg else REGISTRATION_STATE[user_id]
             
        step = state_data['step']
        value = message.text.strip() if message.content_type == 'text' else None
        
        if step == 'ФИО':
            if not value or len(value.split()) < 2: return bot.send_message(user_id, "❌ Введите полное ФИО\\.", parse_mode='Markdown')
            state_data['ФИО'] = value
            # Инициализация профиля происходит здесь, после успешного ввода ФИО
            if user_id not in USER_PROFILES:
                USER_PROFILES[user_id] = {'Username': message.from_user.username if message.from_user.username else None}
            state_data['step'] = 'reg_Пол' # Используем префикс для админского состояния
            
            # Кнопки: reg_gender_[Gender]
            markup = types.InlineKeyboardMarkup(row_width=2).add(types.InlineKeyboardButton("Мужчина", callback_data='reg_gender_Мужчина'), types.InlineKeyboardButton("Женщина", callback_data='reg_gender_Женщина'))
            bot.send_message(user_id, "Укажите ваш \\*\\*Пол\\*\\*:", reply_markup=markup, parse_mode='Markdown')
            
        elif step == 'reg_ГодРождения':
            current_year = datetime.now().year
            if not value.isdigit() or len(value) != 4 or not (1925 <= int(value) <= current_year - 5): return bot.send_message(user_id, "❌ Некорректный год \\(1925\\-\\.\\.\\.\\)\\.", parse_mode='Markdown')
            state_data['ГодРождения'] = int(value); state_data['step'] = 'reg_НомерТелефона'
            markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True, one_time_keyboard=True).add(types.KeyboardButton(text="📱 Поделиться Номером Телефона", request_contact=True))
            bot.send_message(user_id, "Нажмите кнопку, чтобы \\*\\*поделиться Номером Телефона\\*\\*\\.", reply_markup=markup, parse_mode='Markdown')
            
        elif step == 'reg_НомерТелефона' and message.content_type == 'contact':
            state_data['НомерТелефона'] = message.contact.phone_number
            state_data['step'] = 'reg_Город'
            bot.send_message(user_id, "✅ Номер сохранен\\.", reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')
            bot.send_message(user_id, "Введите ваш \\*\\*Город Проживания\\*\\*\\.", parse_mode='Markdown')
        
        elif step == 'reg_Город':
            if not value or len(value) < 3: return bot.send_message(user_id, "❌ Слишком короткое название города\\.", parse_mode='Markdown')
            state_data['Город'] = value; state_data['step'] = 'reg_Военнослужащий'
            # Кнопки: reg_military_[Status]
            markup = types.InlineKeyboardMarkup(row_width=2).add(types.InlineKeyboardButton("Да", callback_data='reg_military_Да'), types.InlineKeyboardButton("Нет", callback_data='reg_military_Нет'))
            bot.send_message(user_id, "Вы являетесь \\*\\*Военнослужащим\\*\\*?", reply_markup=markup, parse_mode='Markdown')
            
        elif step == 'reg_МестоРаботы_Вручную':
            if not value or len(value) < 2: return bot.send_message(user_id, "❌ Введите название работы\\.", parse_mode='Markdown')
            state_data['МестоРаботы'] = value
            
            # 7.2. ЗАВЕРШЕНИЕ РЕГИСТРАЦИИ (Вручную)
            for key, val in state_data.items():
                if not key.startswith('reg_') and key != 'step' and key != 'state': USER_PROFILES[user_id][key] = val
            
            if is_admin_reg:
                ADMIN_ACTION_STATE.pop(user_id)
                # Админ возвращается в админ-меню
                bot.send_message(user_id, "✅ \\*\\*Регистрация Админа завершена\\!\\*\\* Возврат в Админ-Меню\\.", parse_mode='Markdown')
                bot.send_message(user_id, '/start', parse_mode='Markdown')
            else:
                 REGISTRATION_STATE.pop(user_id)
                 bot.send_message(user_id, f"✅ \\*\\*Регистрация завершена\\!\\*\\* Ваша работа: \\*\\*{escape_markdown(value)}\\*\\*\nВаша анкета: /profile", parse_mode='Markdown')

            save_data()
            
            # Уведомление Админа (если регистрировался не он сам)
            if not is_admin_reg and is_admin_check(ADMIN_ID):
                profile = USER_PROFILES[user_id]
                text = (f"🟢 \\*\\*НОВЫЙ ГРАЖДАНИН ГОСУДАРСТВА ТИГОВА\\*\\*\n" 
                        f"\\*\\*ID:\\*\\* `{user_id}` \\(@{profile.get('Username', 'Нет')}\\)\n"
                        f"\\*\\*ФИО:\\*\\* {escape_markdown(profile.get('ФИО'))}\n"
                        f"\\*\\*Работа:\\*\\* {escape_markdown(value)}\n"
                        f"\\*\\*УДАЛЕНИЕ:\\*\\* /delete `{user_id}` [причина]")
                try: bot.send_message(ADMIN_ID, text, parse_mode='Markdown')
                except Exception: pass
            
        else:
            if message.content_type == 'text':
                 bot.send_message(user_id, "❌ Неожиданный ввод\\. Пожалуйста, следуйте инструкциям или используйте /start для сброса\\.", parse_mode='Markdown')
            elif step == 'reg_НомерТелефона':
                 # Если не контакт, то ошибка
                 bot.send_message(user_id, "❌ Ожидался контакт\\. Нажмите кнопку 'Поделиться Номером Телефона'\\.", parse_mode='Markdown')

    # 🐛 FIX (Ошибка 1): Явно возвращаем, чтобы не попасть в Fallback, если обработчик сработал, но не дошел до return
    return

# --- 7. ОБРАБОТЧИК INLINE КНОПОК ---

@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call: types.CallbackQuery):
    global REGISTRATION_STATE, ADMIN_ACTION_STATE, USER_PROFILES, ACTIVE_QUESTIONS
    user_id, data = call.from_user.id, call.data
    
    # 💥 ФИКС ТАЙМАУТА: Отправляем подтверждение немедленно!
    try:
        bot.answer_callback_query(call.id)
    except telebot.apihelper.ApiTelegramException as e:
        if "query is too old" in str(e):
            logging.warning(f"❌ Callback Query (ID: {user_id}, Data: {data}) уже устарел. Пропускаем обработку.")
            return # Выходим, чтобы избежать двойной ошибки
        else:
            logging.error(f"❌ Ошибка при подтверждении callback (answer_callback_query): {e}")
            return # Выходим при критической ошибке answer_callback_query

    try:
        is_admin = is_admin_check(user_id)
        is_admin_reg = is_admin and ADMIN_ACTION_STATE.get(user_id, {}).get('state', '').startswith('reg_')
        
        # 7.1. ОБРАБОТКА АДМИНА
        if is_admin:
            if data == 'admin_back_main':
                ADMIN_ACTION_STATE.pop(user_id, None)
                if call.message and call.message.message_id:
                    try: 
                        # Удаляем старое сообщение (если возможно)
                        bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                    except Exception: 
                        pass
                # Перезапуск главного меню админа через команду /start
                bot.send_message(user_id, '/start', parse_mode='Markdown')
                return
            
            # --- Логика регистрации для админа (admin_start_registration) ---
            if data == 'admin_start_registration' and user_id not in USER_PROFILES:
                # Запуск регистрации через состояние ADMIN_ACTION_STATE
                ADMIN_ACTION_STATE[user_id] = {'state': 'reg_ФИО', 'step': 'ФИО'} 
                
                warning_text = ("⚠️ \\*\\*ВАЖНОЕ ПРЕДУПРЕЖДЕНИЕ\\*\\*\n------------------------------------------\n"
                                "\\*\\*Здравствуйте\\!\\*\\* Просим вводить \\*\\*правильные и настоящие данные\\*\\* для регистрации\\.")
                
                bot.send_message(user_id, warning_text, parse_mode='Markdown') 
                bot.send_message(user_id, "🤝 \\*\\*Начинаем регистрацию\\!\\*\\* Введите ваше \\*\\*ФИО\\*\\* \\(Полностью\\)\\.", parse_mode='Markdown')
                return
            
            # --- Логика вопросов (admin_view_questions, admin_reply_start, admin_question_status) ---
            if data == 'admin_view_questions':
                new_questions_ids = [k for k, v in ACTIVE_QUESTIONS.items() if v.get('status') == 'new']
                
                if call.message and call.message.message_id:
                    try: 
                        # Удаляем старое сообщение (меню), чтобы избежать ошибки "message is not modified"
                        bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                    except Exception: 
                        pass
                
                if not new_questions_ids:
                    bot.send_message(user_id, "✅ На данный момент нет \\*\\*новых\\*\\* вопросов от граждан\\.", parse_mode='Markdown')
                    # Отправляем новое сообщение с кнопкой назад
                    markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Назад в Админ-Меню", callback_data='admin_back_main'))
                    bot.send_message(user_id, "Вернуться в меню:", reply_markup=markup, parse_mode='Markdown')
                    return
                
                for admin_msg_id in new_questions_ids:
                    q_data = ACTIVE_QUESTIONS[admin_msg_id]
                    user_id_q = q_data['user_id']
                    citizen_name = USER_PROFILES.get(user_id_q, {}).get('ФИО', 'Неизвестно')
                    
                    # Экранируем данные
                    safe_citizen_name = escape_markdown(citizen_name)
                    safe_question = escape_markdown(q_data['question'])
                    safe_user_id_q = escape_markdown(str(user_id_q))
                    
                    text = (
                        f"🗣️ \\*\\*НОВЫЙ ВОПРОС ГРАЖДАНИНА\\*\\*\n"
                        f"\\*\\*От:\\*\\* {safe_citizen_name} \\(ID: `{safe_user_id_q}`\\)\n"
                        f"\\*\\*Вопрос:\\*\\* {safe_question}"
                    )
                    
                    bot.send_message(user_id, text, reply_markup=get_admin_question_markup(admin_msg_id), parse_mode='Markdown')
                
                # Добавляем кнопку "Назад" после отправки всех вопросов
                markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Назад в Админ-Меню", callback_data='admin_back_main'))
                bot.send_message(user_id, "⬆️ Выше представлены все новые вопросы\\.", reply_markup=markup, parse_mode='Markdown')
                return 
                
            elif data.startswith('admin_reply_start_'):
                try:
                    # FIX: Используем rsplit('_', 1) для надежного парсинга ID в конце
                    admin_msg_id = int(data.rsplit('_', 1)[-1]) 
                except ValueError:
                    return bot.send_message(user_id, "❌ Не удалось определить ID сообщения\\.", parse_mode='Markdown')

                q_data = ACTIVE_QUESTIONS.get(admin_msg_id)
                if not q_data: return bot.send_message(user_id, "❌ Вопрос не найден\\.", parse_mode='Markdown')
                
                target_user_id = q_data['user_id']
                
                ADMIN_ACTION_STATE[user_id] = {
                    'state': 'awaiting_reply_text',
                    'target_user_id': target_user_id,
                    'admin_msg_id': admin_msg_id
                }
                
                update_admin_question_message(admin_msg_id, 'in_work')
                
                # Добавляем кнопку отмены
                markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True, one_time_keyboard=True).add(types.KeyboardButton("❌ Отмена"))
                citizen_fio = escape_markdown(USER_PROFILES.get(target_user_id, {}).get('ФИО', 'Неизвестно'))
                # ID обернут в обратные кавычки
                return bot.send_message(user_id, f"📝 \\*\\*Введите ответ для гражданина ID `{target_user_id}`\\*\\* \\(ФИО: {citizen_fio}\\):\n\n\\*Вопрос будет автоматически помечен как 'Отвечен' после отправки\\.\\*", reply_markup=markup, parse_mode='Markdown')
            
            elif data.startswith('admin_question_status_'):
                # 🛡️ FIX (Безопасность): Используем rsplit('_', 1) для надежного парсинга ID и статуса
                parts = data.rsplit('_', 2) 
                if len(parts) < 3:
                     logging.error(f"Некорректный формат callback: {data}")
                     return bot.send_message(user_id, "❌ Ошибка парсинга статуса вопроса\\.", parse_mode='Markdown')
                
                new_status = parts[-1] 
                admin_msg_id_str = parts[-2]
                
                try: 
                    admin_msg_id = int(admin_msg_id_str)
                except ValueError:
                    logging.error(f"Не удалось преобразовать ID вопроса: {admin_msg_id_str}")
                    return bot.send_message(user_id, "❌ Некорректный ID вопроса\\.", parse_mode='Markdown')

                update_admin_question_message(admin_msg_id, new_status)
                return 

            # --- Логика БД и редактирования (admin_db_view, admin_contacts_page_1, admin_edit_start, edit_field_*) ---
            if data == 'admin_db_view':
                analytics_data = calculate_analytics()
                
                text = (
                    f"\\*\\*АНАЛИТИКА БАЗЫ ДАННЫХ\\*\\*\n"
                    f"\\*\\*Всего граждан:\\*\\* `{analytics_data['total']}`\n"
                    f"\\*\\*Топ 5 профессий:\\*\\*\n• " + "\n• ".join([escape_markdown(j) for j in analytics_data['top_jobs']])
                )
                markup = types.InlineKeyboardMarkup(row_width=1)
                markup.add(types.InlineKeyboardButton("⬅️ Назад", callback_data='admin_back_main'))
                if call.message and call.message.message_id:
                    try:
                        return bot.edit_message_text(text, user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException as e:
                        if "message is not modified" in str(e): return
                bot.send_message(user_id, text, reply_markup=markup, parse_mode='Markdown')
                return

            elif data == 'admin_contacts_page_1':
                 text = (
                    f"📞 \\*\\*СПИСОК КОНТАКТОВ ГРАЖДАН\\*\\*\n"
                    f"---------------------------------------\n"
                 )
                 # Итерируем по профилям и экранируем содержимое
                 # Пока используется только первая страница (10 записей)
                 for i, (uid, profile) in enumerate(list(USER_PROFILES.items())[:10]): 
                     fio_safe = escape_markdown(profile.get('ФИО', 'N/A'))
                     # Номер телефона обернут в моноширинный блок (`...`), поэтому экранируем его
                     phone_safe = escape_markdown(profile.get('НомерТелефона', 'Нет')) 
                     username_display = escape_markdown(profile.get('Username', 'Нет'))
                     
                     # ФИКС: Все строки экранированы
                     text += (
                         f"{i+1}\\. \\*\\*{fio_safe}\\*\\*\n"
                         f"   ID: `{escape_markdown(str(uid))}`, @{username_display}\n" 
                         f"   📞: `{phone_safe}`\n"
                         f"\\--\\-\n"
                     )
                 text += "Полный список контактов доступен через команду `/edit` или `/delete` с указанием ID, либо через экспорт БД\\."
                 
                 markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Назад", callback_data='admin_back_main'))
                 
                 if call.message and call.message.message_id:
                     try:
                        return bot.edit_message_text(text, user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                     except telebot.apihelper.ApiTelegramException as e:
                        if "message is not modified" in str(e): return
                 # Если не удалось отредактировать, отправляем новое сообщение
                 bot.send_message(user_id, text, reply_markup=markup, parse_mode='Markdown')
                 return


            elif data == 'admin_edit_start':
                ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_edit_id'}
                markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("❌ Отмена", callback_data='admin_back_main'))
                if call.message and call.message.message_id:
                    try:
                        return bot.edit_message_text("🛠️ \\*\\*РЕДАКТИРОВАНИЕ:\\*\\* Введите \\*\\*ID\\*\\* пользователя, которого хотите редактировать:", user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException: pass
                bot.send_message(user_id, "🛠️ \\*\\*РЕДАКТИРОВАНИЕ:\\*\\* Введите \\*\\*ID\\*\\* пользователя, которого хотите редактировать:", reply_markup=markup, parse_mode='Markdown')
                return
            
            elif data.startswith('edit_field_'):
                # 🛡️ FIX (Безопасность): Используем rsplit('_', 1) для надежного парсинга ID
                parts = data.rsplit('_', 1)
                if len(parts) < 2:
                     logging.error(f"Некорректный формат callback: {data}")
                     return bot.send_message(user_id, "❌ Ошибка парсинга поля для редактирования\\.", parse_mode='Markdown')
                     
                target_id_str = parts[-1]
                # Получаем поле, удаляя префикс и ID
                field = data.replace(f'edit_field_', '').replace(f'_{target_id_str}', '')
                
                try: 
                    target_id = int(target_id_str)
                except ValueError:
                    logging.error(f"Не удалось преобразовать ID цели: {target_id_str}")
                    return bot.send_message(user_id, "❌ Некорректный ID пользователя\\.", parse_mode='Markdown')
                
                if target_id not in USER_PROFILES:
                    return bot.send_message(user_id, f"❌ Профиль ID `{target_id}` не найден\\.", parse_mode='Markdown')

                ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_new_value', 'target_id': target_id, 'field': field}
                
                # Экранируем текущее значение
                current_value_safe = escape_markdown(str(USER_PROFILES[target_id].get(field, 'Не указано')))
                prompt = f"Введите новое значение для поля \\*\\*{field}\\*\\* \\(текущее: {current_value_safe}\\):"
                
                if field == 'НомерТелефона':
                    markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True, one_time_keyboard=True).add(types.KeyboardButton(text="📱 Поделиться Номером Телефона", request_contact=True))
                    bot.send_message(user_id, prompt, reply_markup=markup, parse_mode='Markdown')
                else:
                    bot.send_message(user_id, prompt, reply_markup=types.ReplyKeyboardRemove(), parse_mode='Markdown')

                return
            
            # --- Сервисные кнопки админа (admin_search_start, admin_export_db, admin_reset_confirm, admin_reset_execute) ---
            
            elif data == 'admin_search_start':
                ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_search_query'}
                markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("❌ Отмена", callback_data='admin_back_main'))
                if call.message and call.message.message_id:
                    try:
                        return bot.edit_message_text("🔍 \\*\\*ПОИСК ПО ФИО:\\*\\* Введите \\*\\*часть ФИО\\*\\* или \\*\\*полное имя\\*\\* для поиска:", user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException: pass
                bot.send_message(user_id, "🔍 \\*\\*ПОИСК ПО ФИО:\\*\\* Введите \\*\\*часть ФИО\\*\\* или \\*\\*полное имя\\*\\* для поиска:", reply_markup=markup, parse_mode='Markdown')
                return

            elif data == 'admin_export_db':
                save_data()
                with open(DATA_FILE, 'rb') as f:
                    bot.send_document(user_id, f, caption="⬇️ \\*\\*База Данных\\*\\* граждан Государства Тигова \\(JSON\\)\\.", parse_mode='Markdown')
                if call.message and call.message.message_id:
                    try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                    except: pass
                return

            elif data == 'admin_reset_confirm':
                markup = types.InlineKeyboardMarkup(row_width=1)
                markup.add(types.InlineKeyboardButton("💣 ПОДТВЕРДИТЬ ПОЛНЫЙ СБРОС БД", callback_data='admin_reset_execute'))
                markup.add(types.InlineKeyboardButton("❌ Отмена", callback_data='admin_back_main'))
                if call.message and call.message.message_id:
                    try:
                        return bot.edit_message_text("⚠️ \\*\\*ВНИМАНИЕ\\!\\*\\* Вы уверены, что хотите \\*\\*ПОЛНОСТЬЮ СБРОСИТЬ\\*\\* всю базу данных граждан\\?\n\n\\*Это действие необратимо\\!\\*", user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException: pass
                bot.send_message(user_id, "⚠️ \\*\\*ВНИМАНИЕ\\!\\*\\* Вы уверены, что хотите \\*\\*ПОЛНОСТЬЮ СБРОСИТЬ\\*\\* всю базу данных граждан\\?\n\n\\*Это действие необратимо\\!\\*", reply_markup=markup, parse_mode='Markdown')
                return

            elif data == 'admin_reset_execute':
                USER_PROFILES.clear()
                ACTIVE_QUESTIONS.clear()
                save_data()
                bot.send_message(user_id, "✅ База Данных \\*\\*ПОЛНОСТЬЮ СБРОШЕНА\\*\\*\\.", parse_mode='Markdown')
                if call.message and call.message.message_id:
                    try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                    except: pass
                return

        # 7.2. ОБРАБОТКА ИНФОРМАЦИОННОГО ЦЕНТРА (info_*)
        if data.startswith('info_'):
            parts = data.rsplit('_', 2) # [info_section, section, admin/user]
            if len(parts) < 3: return
            
            info_type = parts[1]
            is_admin_mode = parts[2] == 'admin'
            
            content_map = {
                'about': ABOUT_TIGOVA_TEXT,
                'constitution': CONSTITUTION_TEXT,
                'language': TIGOVA_LANGUAGE_TEXT,
                'anthem': ANTHEM_TEXT, 
                'laws': LAWS_TEXT       
            }
            text = content_map.get(info_type, "Информация не найдена\\.")
            
            back_callback = 'info_center_admin' if is_admin_mode else 'user_back_profile'
            markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Назад к разделам", callback_data=back_callback))
            
            if call.message and call.message.message_id:
                try: 
                    bot.edit_message_text(text, user_id, call.message.message_id, reply_markup=markup, parse_mode='Markdown')
                except telebot.apihelper.ApiTelegramException as e: 
                     if "message is not modified" in str(e): return
                     bot.send_message(user_id, text, reply_markup=markup, parse_mode='Markdown')
                     try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                     except: pass
            else:
                bot.send_message(user_id, text, reply_markup=markup, parse_mode='Markdown')
            return
            
        # 7.3. ЛОГИКА ПОЛЬЗОВАТЕЛЯ И РЕГИСТРАЦИИ
        
        # Общая логика для inline-кнопок регистрации (reg_gender_*, reg_military_*)
        if data.startswith('reg_gender_') or data.startswith('reg_military_'):
            # Проверяем, находится ли пользователь в состоянии регистрации (обычной или админской)
            if not (user_id in REGISTRATION_STATE or is_admin_reg):
                return
            
            state_data = ADMIN_ACTION_STATE[user_id] if is_admin_check(user_id) else REGISTRATION_STATE[user_id]
            
            if data.startswith('reg_gender_'):
                gender = data.split('_')[-1]
                state_data['Пол'] = gender
                state_data['step'] = 'reg_ГодРождения'
                if call.message and call.message.message_id:
                    try: bot.edit_message_text(f"Пол: \\*\\*{gender}\\*\\*", user_id, call.message.message_id, reply_markup=None, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException: pass 
                bot.send_message(user_id, "Введите \\*\\*Год Вашего Рождения\\*\\* \\(например, 1990\\)\\.", parse_mode='Markdown')

            elif data.startswith('reg_military_'):
                military_status = data.split('_')[-1]
                state_data['Военнослужащий'] = military_status
                state_data['step'] = 'reg_МестоРаботы'
                if call.message and call.message.message_id:
                    try: bot.edit_message_text(f"Военнослужащий: \\*\\*{military_status}\\*\\*", user_id, call.message.message_id, reply_markup=None, parse_mode='Markdown')
                    except telebot.apihelper.ApiTelegramException: pass 
                bot.send_message(user_id, "Выберите ваше \\*\\*Место Работы\\*\\*:", reply_markup=get_job_markup(page=1), parse_mode='Markdown')
        
        # Общая логика для inline-кнопок выбора работы (job_select_*, reg_job_manual, job_page_*)
        elif data.startswith('job_select_') or data == 'reg_job_manual' or data.startswith('job_page_'):
            
            # Проверяем, находится ли пользователь в состоянии выбора работы
            is_selecting_job = False
            state_data = None
            
            if user_id in REGISTRATION_STATE and REGISTRATION_STATE[user_id].get('step', '').startswith('reg_МестоРаботы'):
                 state_data = REGISTRATION_STATE[user_id]
                 is_selecting_job = True
            # FIX: Корректно проверяем админскую регистрацию
            elif is_admin_reg and ADMIN_ACTION_STATE[user_id].get('step', '').startswith('reg_МестоРаботы'):
                 state_data = ADMIN_ACTION_STATE[user_id]
                 is_selecting_job = True
            
            # Кнопка изменения работы (edit_job) также приводит сюда, но она не ставит state.
            # Если это просто смена работы (кнопка 'edit_job'), то state_data не будет, но USER_PROFILES[user_id] есть.
            is_job_edit_only = data.startswith('job_') and user_id in USER_PROFILES and not is_selecting_job
            
            if not (is_selecting_job or is_job_edit_only): return # Не в состоянии выбора работы

            if data.startswith('job_select_'):
                 try: job_index = int(data.split('_')[-1]); job = JOBS_LIST[job_index]
                 except Exception: return bot.send_message(user_id, "❌ Ошибка при выборе работы\\. Начните /start", parse_mode='Markdown')
                 
                 if user_id not in USER_PROFILES: USER_PROFILES[user_id] = {}
                     
                 USER_PROFILES[user_id]['МестоРаботы'] = job
                 
                 # Если это регистрация (обычная или админская)
                 if is_selecting_job:
                     # 7.1. ЗАВЕРШЕНИЕ РЕГИСТРАЦИИ (Выбор из списка)
                     is_admin_finishing = is_admin and user_id in ADMIN_ACTION_STATE
                     
                     for key, val in state_data.items():
                        if not key.startswith('reg_') and key != 'step' and key != 'state': USER_PROFILES[user_id][key] = val
                     
                     if is_admin_finishing:
                         ADMIN_ACTION_STATE.pop(user_id)
                     else:
                         REGISTRATION_STATE.pop(user_id)
                     
                     save_data()
                     
                     safe_job = escape_markdown(job)
                     final_text = f"✅ \\*\\*{'Регистрация завершена' if not is_admin_finishing else 'Профиль создан'}\\*\\* на: \\*\\*{safe_job}\\*\\*"
                     
                     # Уведомление админа о новом гражданине
                     if not is_admin_finishing and is_admin_check(ADMIN_ID): 
                          profile = USER_PROFILES[user_id]
                          text = (f"🟢 \\*\\*НОВЫЙ ГРАЖДАНИН ГОСУДАРСТВА ТИГОВА\\*\\*\n" 
                                 f"\\*\\*ID:\\*\\* `{user_id}` \\(@{profile.get('Username', 'Нет')}\\)\n"
                                 f"\\*\\*ФИО:\\*\\* {escape_markdown(profile.get('ФИО'))}\n"
                                 f"\\*\\*Работа:\\*\\* {safe_job}\n"
                                 f"\\*\\*УДАЛЕНИЕ:\\*\\* /delete `{user_id}` [причина]")
                          try: bot.send_message(ADMIN_ID, text, parse_mode='Markdown')
                          except Exception: pass
                 
                 # Если это просто смена работы через 'edit_job'
                 elif is_job_edit_only:
                     save_data()
                     safe_job = escape_markdown(job)
                     final_text = f"✅ \\*\\*Место работы обновлено\\*\\* на: \\*\\*{safe_job}\\*\\*"
                     
                 if call.message and call.message.message_id:
                    try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                    except: pass
                 
                 bot.send_message(user_id, final_text, parse_mode='Markdown')
                 bot.send_message(user_id, '/start', parse_mode='Markdown')
                 
                 return
                 
            elif data == 'reg_job_manual':
                 # Если это регистрация
                 if is_selecting_job:
                     state_data['step'] = 'reg_МестоРаботы_Вручную'
                 # Если это смена работы, то ставим временное состояние
                 elif is_job_edit_only:
                     ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_new_value_job', 'target_id': user_id, 'field': 'МестоРаботы'}
                     
                 if call.message and call.message.message_id:
                     try: bot.edit_message_text(chat_id=user_id, message_id=call.message.message_id, text="✍️ \\*\\*Введите вашу профессию/место работы вручную:\\*\\*", reply_markup=None, parse_mode='Markdown')
                     except telebot.apihelper.ApiTelegramException: pass
                 else:
                     bot.send_message(user_id, "✍️ \\*\\*Введите вашу профессию/место работы вручную:\\*\\*", parse_mode='Markdown')
                 return

            elif data.startswith('job_page_'):
                 try: page = int(data.split('_')[-1])
                 except: page = 1
                 if call.message and call.message.message_id:
                     try: bot.edit_message_text(chat_id=user_id, message_id=call.message.message_id, text=f"Выберите работу \\(Стр\\. {page}\\):", reply_markup=get_job_markup(page), parse_mode='Markdown')
                     except telebot.apihelper.ApiTelegramException: pass
                 return


        # --- Прочие кнопки пользователя (user_ask_question, user_back_profile, edit_job, restart_registration) ---
        elif data == 'user_ask_question':
            if user_id not in USER_PROFILES:
                if call.message and call.message.message_id:
                    return bot.edit_message_text("❌ Вы не зарегистрированы\\. Начните /start\\.", user_id, call.message.message_id, parse_mode='Markdown')
                return bot.send_message(user_id, "❌ Вы не зарегистрированы\\. Начните /start\\.", parse_mode='Markdown')

            # Сброс, чтобы избежать конфликтов
            REGISTRATION_STATE.pop(user_id, None)
            ADMIN_ACTION_STATE.pop(user_id, None) 
            
            ADMIN_ACTION_STATE[user_id] = {'state': 'awaiting_question'}
            markup = types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("❌ Отмена", callback_data='user_back_profile'))
            
            if call.message and call.message.message_id:
                try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                except: pass
            
            bot.send_message(user_id, "💬 \\*\\*Введите ваш вопрос Президенту/Администрации Тиговы\\.\\*\\*\n\n\\*\\(Используйте /start для возврата в профиль\\)\\*", reply_markup=markup, parse_mode='Markdown')
            return

        elif data == 'user_back_profile':
            REGISTRATION_STATE.pop(user_id, None)
            ADMIN_ACTION_STATE.pop(user_id, None) 
            
            # Отправка в профиль, как в 4.4
            markup = types.InlineKeyboardMarkup(row_width=1)
            markup.add(types.InlineKeyboardButton("📜 Информация о Государстве", callback_data='info_center_user')) 
            markup.add(types.InlineKeyboardButton("💬 Задать Вопрос Президенту", callback_data='user_ask_question'))
            markup.add(types.InlineKeyboardButton("🔄 Изменить Место Работы", callback_data='edit_job'))
            
            if call.message and call.message.message_id:
                try: bot.edit_message_text(chat_id=user_id, message_id=call.message.message_id, 
                                      text=get_profile_text(user_id), 
                                      reply_markup=markup, parse_mode='Markdown')
                except telebot.apihelper.ApiTelegramException as e: 
                     # Это может быть "message is not modified"
                     if "message is not modified" in str(e): return
                     bot.send_message(user_id, get_profile_text(user_id), reply_markup=markup, parse_mode='Markdown')
                     try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                     except: pass
            else:
                bot.send_message(user_id, get_profile_text(user_id), reply_markup=markup, parse_mode='Markdown')
            return
        
        elif data == 'edit_job':
             REGISTRATION_STATE.pop(user_id, None) 
             ADMIN_ACTION_STATE.pop(user_id, None)
             
             if call.message and call.message.message_id:
                 try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                 except: pass
                 
             bot.send_message(user_id, "🔄 \\*\\*Выберите новое место работы:\\*\\*", reply_markup=get_job_markup(page=1), parse_mode='Markdown')

        elif data == 'restart_registration':
             REGISTRATION_STATE.pop(user_id, None)
             ADMIN_ACTION_STATE.pop(user_id, None)
             if call.message and call.message.message_id:
                 # 🐛 ИСПРАВЛЕНИЕ СИНТАКСИЧЕСКОЙ ОШИБКИ: message.message_id -> message_id=call.message.message_id
                 try: bot.delete_message(chat_id=user_id, message_id=call.message.message_id)
                 except: pass
             bot.send_message(user_id, '/start', parse_mode='Markdown') 
                
    except Exception as e:
        error_message = str(e)
        logging.error(f"❌ КРИТИЧЕСКАЯ ОШИБКА В CALLBACK (ID: {user_id}, Data: {data}): {e}")

        # Попытка уведомить пользователя об ошибке
        try: 
            if "can't parse entities" in error_message:
                bot.send_message(user_id, "⚠️ Произошла внутренняя ошибка форматирования\\. Пожалуйста, используйте /start\\.", parse_mode='Markdown')
            else:
                bot.send_message(user_id, "⚠️ Произошла внутренняя ошибка при обработке кнопки\\. Пожалуйста, используйте /start\\.", parse_mode='Markdown')
        except Exception: 
            pass 

# --- 8. ОБРАБОТЧИК НЕОЖИДАННЫХ СООБЩЕНИЙ (Fallback) ---
@bot.message_handler(func=lambda message: True, content_types=['text', 'photo', 'video', 'document', 'audio', 'contact'])
def handle_unexpected(message):
    global REGISTRATION_STATE, ADMIN_ACTION_STATE
    user_id = message.from_user.id
    
    # 8.1. Если пользователь находится в процессе регистрации или админ-действия
    if user_id in REGISTRATION_STATE or user_id in ADMIN_ACTION_STATE: 
        # Дополнительная проверка для ручного ввода работы
        if ADMIN_ACTION_STATE.get(user_id, {}).get('state') == 'awaiting_new_value_job' and message.content_type == 'text':
             target_id = ADMIN_ACTION_STATE[user_id]['target_id']
             new_value = message.text.strip()
             USER_PROFILES[target_id]['МестоРаботы'] = new_value
             save_data()
             ADMIN_ACTION_STATE.pop(user_id)
             bot.send_message(user_id, f"✅ \\*\\*Место работы обновлено\\*\\* на: \\*\\*{escape_markdown(new_value)}\\*\\*\\.", parse_mode='Markdown')
             bot.send_message(user_id, '/start', parse_mode='Markdown')
             return

        # 🐛 FIX (Ошибка 1): Явно вызываем обработчик, чтобы он мог сбросить состояние, если ввод некорректен
        return handle_registration_or_admin_text(message)

    # 8.2. ЛОГИКА АДМИНИСТРАТОРА (Пересылка сообщений)
    if is_admin_check(user_id):
        if message.text and message.text.startswith('/'):
            return bot.send_message(user_id, "❌ Неизвестная команда\\. Используйте /start или /help\\.", parse_mode='Markdown')
        
        # Пересылка сообщений админу
        try:
            bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
            return bot.send_message(user_id, "Сообщение получено\\. Ожидайте ответа\\.", parse_mode='Markdown')
        except Exception: 
            pass 
            
    # 8.3. ЛОГИКА ПОЛЬЗОВАТЕЛЯ (Пересылка всех сообщений админу)
    if not is_admin_check(user_id):
        if message.text and message.text.startswith('/'):
            return bot.send_message(user_id, "❌ Неизвестная команда\\. Используйте /start или /help\\.", parse_mode='Markdown')
        
        try:
            # Пересылаем все медиа/текст админу
            bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
            return bot.send_message(user_id, "Сообщение получено\\. Ожидайте ответа\\.", parse_mode='Markdown')
        except Exception: 
            pass 
            

# --- 9. ЗАПУСК БОТА ---

if __name__ == '__main__':
    set_all_commands() 
    
    try:
        # Экранируем текст уведомления
        bot.send_message(ADMIN_ID, f"🚀 Бот \\*\\*Государства Тигова\\*\\* v23\\.13 \\*\\*запущен \\(Исправлена синтаксическая ошибка\\)\\*\\*\\.", parse_mode='Markdown') 
    except telebot.apihelper.ApiTelegramException:
        logging.warning("Не удалось отправить уведомление админу\\.")
        
    logging.info("✅ Бот Тигове v23.13 запущен (Long Polling).")
    
    while True:
        try:
            # Увеличен таймаут для polling
            bot.polling(none_stop=True, interval=2, timeout=180) 
        except Exception as e:
            logging.error(f"Критическая ошибка при работе бота (переподключение через 5с): {e}")
            time.sleep(5)