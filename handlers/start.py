from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
import database.models as models
from keyboards.menus import main_menu, admin_menu
from states.states import AdminAuth, UserFlow
import keyboards.menus as menus

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await state.clear()
    
    telegram_id = message.from_user.id
    admin = models.find_admin_by_id(telegram_id) 
    
    if admin:
        await message.answer(
            "Вы зарегистрированы как администратор. Выберите режим работы:",
            reply_markup=menus.role_selection_menu()
        )
        return
    
    await state.set_state(UserFlow.menu)
    await state.update_data(mode="user")
    
    await message.answer(
        "Выберите категорию обращения:",
        reply_markup=main_menu()
    )

@router.callback_query(F.data == "user_mode")
async def casual_user_menu(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    
    await state.set_state(UserFlow.menu)
    await state.update_data(mode="user")
    
    await callback.message.edit_text(
        "Выберите категорию обращения:",
        reply_markup=main_menu()
    )
    
    await callback.answer()

@router.callback_query(F.data == "admin_login")
async def admin_login(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminAuth.waiting_password)
    
    await callback.message.answer(
        "Введите пароль администратора:"
        )
    
    await callback.answer()
    
@router.message(AdminAuth.waiting_password)
async def process_password(message: Message, state: FSMContext):
    
    telegram_id = message.from_user.id
    admin = models.find_admin_by_id(telegram_id)
    
    try:
        await message.delete()
    except:
        pass
    
    if not admin:
        await message.answer("Администратор не найден.")
        await state.clear()
        return
    
    if admin.verify_password(
        message.text,
        admin.password_hash,
        admin.password_salt
    ):
        await state.clear()
        
        await state.set_state(UserFlow.menu)
        await state.update_data(mode="admin")
        
        await message.answer(
            "Авторизация выполнена успешно.",
            reply_markup=admin_menu()
        )
    
    else:
        await message.answer(
            "Неверный пароль."
        )
