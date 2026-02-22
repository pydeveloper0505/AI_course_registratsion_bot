from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.filters import Command
from states.register_state import RegisterState
from keyboard.reply.reply_kb import share_contact, occupation, experience_level, goals, seriousness_level, payment, confirm_kb
from utils.db.database import User, session

register_router = Router()


@register_router.message(Command('register'))
async def register_handler(message: Message, state: FSMContext):
    await message.answer("To'liq ismingizni kiriting:")
    await state.set_state(RegisterState.full_name)

@register_router.message(RegisterState.full_name)
async def full_name_handler(message: Message, state: FSMContext):
    await state.update_data(full_name = message.text)
    await message.answer("Telefon raqamingiz:", reply_markup=share_contact())
    await state.set_state(RegisterState.phone_number)

@register_router.message(RegisterState.phone_number)
async def phone_handler(message: Message, state: FSMContext):
    phone_number = message.text
    if message.contact:
        phone_number = message.contact.phone_number
    await state.update_data(phone_number = phone_number)
    await message.answer("Yoshingizni kiritng: ", reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegisterState.age)

@register_router.message(RegisterState.age)
async def age_handler(message: Message, state: FSMContext):
    await state.update_data(age = message.text)
    await message.answer(
        "📊 Hozirda qaysi yo‘nalishda faoliyat yuritasiz?\n\n"
        "Bu ma’lumot bizga siz uchun mos tavsiyalar berishga yordam beradi.\n",
        reply_markup=occupation()
    )
    await state.set_state(RegisterState.occupation)

@register_router.message(RegisterState.occupation)
async def occupation_handler(message: Message, state: FSMContext):
    await state.update_data(occupation = message.text)
    await message.answer(
        "🚀 AI va dasturlashda qaysi bosqichdasiz?\n\n"
        "Shunga qarab sizga mos o‘quv yo‘l xaritasini tavsiya qilamiz 👇",
        reply_markup=experience_level()
    )
    await state.set_state(RegisterState.experience_level)

@register_router.message(RegisterState.experience_level)
async def experience_level_handler(message: Message, state: FSMContext):
    await state.update_data(experience_level = message.text)
    await message.answer("🎯 Kursga qo'shilishdan asosiy maqsadingiz nima?",
                         reply_markup=goals())
    await state.set_state(RegisterState.goal)

@register_router.message(RegisterState.goal)
async def goal_handler(message: Message, state: FSMContext):
    await state.update_data(goal = message.text)
    await message.answer("🔥 Kursga qo‘shilish bo‘yicha qaroringiz qanchalik jiddiy?",
                         reply_markup=seriousness_level())
    await state.set_state(RegisterState.seriousness_level)

@register_router.message(RegisterState.seriousness_level)
async def seriousness_handler(message: Message, state: FSMContext):
    await state.update_data(seriousness_level = message.text)
    await message.answer("💰 Ta'limga qancha miqdorda sarmoya ajratishni rejalashtiryapsiz?",
                         reply_markup=payment())
    await state.set_state(RegisterState.payment)

@register_router.message(RegisterState.payment)
async def payment_handler(message: Message, state: FSMContext):
    await state.update_data(payment = message.text)
    await message.answer("Yuqoridagi malumotlaringizni tasdiqlaysizmi?", reply_markup=confirm_kb())
    await state.set_state(RegisterState.confirm)

@register_router.message(RegisterState.confirm)
async def confirm_handler(message: Message, state: FSMContext):
    if message.text.casefold() == "yo'q":
        await message.answer("Qayta ro'yxatdan o'tish uchun 👉 /register tugmasini bosing!!!", reply_markup=ReplyKeyboardRemove())
    elif message.text.casefold() == "ha":
        datas = await state.get_data()
        chat_id = message.from_user.id
        full_name = datas.get("full_name")
        phone_number = datas.get("phone_number")
        age = datas.get("age")
        occupation = datas.get("occupation")
        experience_level = datas.get("experience_level")
        goal = datas.get("goal")
        seriousness_level = datas.get("seriousness_level")
        payment = datas.get("payment")

        user = User(chat_id=chat_id,
                    full_name=full_name,
                    phone_number=phone_number,
                    age=age,
                    occupation=occupation,
                    experience_level=experience_level,
                    goal=goal,
                    seriousness_level=seriousness_level,
                    payment=payment
                    )
        user.save(session)
        session.close()
        await message.answer("Muvaffaqiyatli ro'yxatdan o'tdingiz!\n"
                             "Botimizdan foydalanishga xush kelibsiz!", reply_markup=ReplyKeyboardRemove())
    else:
        await message.answer("Iltimos faqat tugmalardan foydalaning!", reply_markup=confirm_kb())






















