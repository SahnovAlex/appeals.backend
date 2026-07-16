from aiogram.fsm.state import StatesGroup, State

class AppealForm(StatesGroup):
    category = State()
    subcategory = State()
    text = State()
    file = State()
    
class AdminAuth(StatesGroup):
    waiting_password = State()
    
class UserFlow(StatesGroup):
    menu = State()