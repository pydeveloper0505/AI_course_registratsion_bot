from aiogram.fsm.state import StatesGroup, State

from utils.db.database import User


class RegisterState(StatesGroup):
    full_name = State()
    phone_number = State()
    age = State()
    occupation = State()
    experience_level = State()
    goal = State()
    seriousness_level = State()
    payment = State()
    confirm = State()









