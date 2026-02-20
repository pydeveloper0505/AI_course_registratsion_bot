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
        input_field_placeholder="Tugmadan foydalaning!"
    )
    return kb


def occupation():
    keyboards = [
        [
            KeyboardButton(text="Talaba")
        ],
        [
            KeyboardButton(text="Ishchi")
        ],

        [
            KeyboardButton(text="Yo'nalishni o'zgartirmoqchi")
        ],

    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
        input_field_placeholder="Tugmadan foydalaning!" )
    return kb

def experience_level():
    keyboards = [
        [
            KeyboardButton(text="Hali tajriba yo'q")
        ],
        [
            KeyboardButton(text="Boshlang'ich bilimlar(video ko'rganman, ba'zi texnologiyalar)")
        ],
        [
            KeyboardButton(text="Qisman amaliyot bor")
        ],
        [
            KeyboardButton(text="Tajribali/allaqachon ishlayman")
        ],[
            KeyboardButton(text="O'zingiz haqingizda batafsil malumotni yozishingiz ham mumkin")
        ]

    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
    )
    return kb

def goals():
    keyboards = [
        [
            KeyboardButton(text="Career growth / increase income")
        ],
        [
            KeyboardButton(text="Learn practical AI skills")
        ],
        [
            KeyboardButton(text="Help with studies")
        ],
        [
            KeyboardButton(text="Start freelancing")
        ],
        [
            KeyboardButton(text="Build AI projects")
        ],

    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
        input_field_placeholder="Tugmadan foydalaning!"
    )
    return kb

def seriousness_level():
    keyboards = [
        [
            KeyboardButton(text="🔥 Ready to join this month")
        ],
        [
            KeyboardButton(text="📅 Maybe next month")
        ],
        [
            KeyboardButton(text="🤔 Just exploring for now")
        ],

    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
        input_field_placeholder="Tugmadan foydalaning!"
    )
    return kb

def payment():
    keyboards = [
        [
            KeyboardButton(text="1 000 000 dan oshiq to'lashga ham tayyorman")
        ],
        [
            KeyboardButton(text="500 000 dan 1 000 000 gacha to'lay olaman")
        ],
        [
            KeyboardButton(text="500 000 dan arzon bo'lsa to'lay olaman")
        ],
        [
            KeyboardButton(text="Kursni o'tilishiga bog'liq")
        ],
        [
            KeyboardButton(text="Manga tekin kurslar kerak edi")
        ],

    ]
    kb = ReplyKeyboardMarkup(
        keyboard=keyboards,
        resize_keyboard=True,
        input_field_placeholder="Tugmadan foydalaning!"
    )
    return kb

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



