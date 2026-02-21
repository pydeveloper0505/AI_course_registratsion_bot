from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def share_contact():
    keyboards = [
        [
            KeyboardButton(text="Share your contact", request_contact=True)
        ]
    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
    )
    return kb


def occupation():
    keyboard = [
        [KeyboardButton(text="🎓 Talabaman (universitet / institut)")],
        [KeyboardButton(text="🏫 Maktab o‘quvchisiman")],
        [KeyboardButton(text="💼 Ofis xodimiman")],
        [KeyboardButton(text="🛠 Ishlab chiqarish / texnik sohada ishlayman")],
        [KeyboardButton(text="💻 IT sohasida ishlayman")],
        [KeyboardButton(text="🚀 IT ga kirishni xohlayman (boshlovchi)")],
        [KeyboardButton(text="🔄 Kasbimni o‘zgartirmoqchiman")],
        [KeyboardButton(text="🏠 Hozircha ishlamayman")],
        [KeyboardButton(text="📊 Tadbirkorman / biznes qilaman")],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="O'zingizni javobingizni yozishingiz ham mumkin!"
    )

def experience_level():
    keyboard = [
        [KeyboardButton(text="🟢 0-daraja — Umuman boshlamaganman")],
        [KeyboardButton(text="🟡 Boshlang‘ich — Video ko‘rganman / nazariy bilim bor")],
        [KeyboardButton(text="🔵 Junior — Kichik loyihalar qilganman")],
        [KeyboardButton(text="🟣 O‘rta daraja — Amaliy tajriba bor")],
        [KeyboardButton(text="🔴 Tajribali — Ishlayman yoki real loyihalarda qatnashganman")],

    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="O'zingizni javobingizni yozishingiz ham mumkin!"
    )

def goals():
    keyboard = [
        [KeyboardButton(text="💰 Daromadni oshirish / yangi kasb topish")],
        [KeyboardButton(text="🚀 IT yoki AI sohasiga kirish")],
        [KeyboardButton(text="📈 Hozirgi bilimimni kuchaytirish")],
        [KeyboardButton(text="🤖 AI loyihalar yaratishni o‘rganish")],
        [KeyboardButton(text="🌍 Freelance orqali ishlash")],
        [KeyboardButton(text="🎓 O‘qishimga yordam berish")],
        [KeyboardButton(text="📊 Data / ML yo‘nalishida rivojlanish")],

    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="O'zingizni javobingizni yozishingiz ham mumkin!"
    )

def seriousness_level():
    keyboard = [
        [KeyboardButton(text="🔥 Shu oy boshlashga tayyorman")],
        [KeyboardButton(text="⚡ 1 oy ichida boshlamoqchiman")],
        [KeyboardButton(text="📅 Yaqin oylarda rejalashtiryapman")],
        [KeyboardButton(text="🤔 Hozircha ma'lumot yig‘ayapman")],
        [KeyboardButton(text="👀 Shunchaki ko‘rib chiqyapman")],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="Boshlash vaqtini tanlang 👇"
    )


def payment():
    keyboard = [
        [KeyboardButton(text="💎 1 000 000 so‘mdan yuqori sarmoya qila olaman")],
        [KeyboardButton(text="💰 700 000 – 1 000 000 so‘m oralig‘ida")],
        [KeyboardButton(text="📘 400 000 – 700 000 so‘m oralig‘ida")],
        [KeyboardButton(text="🤔 Narx va sharoitga qarab qaror qilaman")],
        [KeyboardButton(text="🎁 Hozircha bepul variantlarni ko‘rmoqchiman")],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="Byudjetni tanlang 👇"
    )

def confirm_kb():
    keyboards = [
        [
            KeyboardButton(text="Ha"),
            KeyboardButton(text="Yo'q"),
        ]
    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
        input_field_placeholder="Tugmadan foydalaning!"
    )
    return kb



