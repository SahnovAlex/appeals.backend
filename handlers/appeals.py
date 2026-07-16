from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from states.states import AppealForm
from keyboards.menus import sub_meny
from database.models import save_appeal
from pathlib import Path
import uuid
import core.constants as constants

router = Router()

@router.callback_query(F.data.startswith("cat_"))
async def choos_category(callback: CallbackQuery, state: FSMContext):
    category = callback.data.split("_")[1]
    await state.update_data(category=category)
    await state.set_state(AppealForm.category)
    
    await callback.message.edit_text(
        "Выберете подкатегорию",
        reply_markup=sub_meny(category)
    )

@router.callback_query(F.data.startswith("sub_"))
async def choose_subcategory(callback: CallbackQuery, state: FSMContext):
    subcategory = callback.data.split("_")[1]
    await state.update_data(subcategory=subcategory)
    await state.set_state(AppealForm.text)
    
    await callback.message.edit_text("Опишите вашу проблему:")
    
@router.message(AppealForm.text)
async def save_text(message: Message, state: FSMContext):
    await state.update_data(text=message.text)
    await state.set_state(AppealForm.file)
    
    await message.answer(
        "Прикрепите файл или отправьте '-' если файл не нужен."
    )
    
@router.message(
    AppealForm.file,
    F.document | F.photo | F.video | F.voice | F.audio | F.video_note | F.animation)
async def save_document(
    message: Message,
    state: FSMContext,
    bot
):
    media_type = None
    
    for media_name in constants.MEDIA_TYPES:
        if getattr(message, media_name):
            media_type = media_name
            break
        
    if media_type is None:
        await message.answer(
            "Неподдерживаемый тип вложения"
        )
        
    file_id = constants.MEDIA_TYPES[media_type]["file_id"](message)
    ext = constants.MEDIA_TYPES[media_type]["extension"](message)

    file = await bot.get_file(file_id)

    Path("uploads").mkdir(exist_ok=True)

    filename = f"{uuid.uuid4()}{ext}"
    filepath = f"uploads/{filename}"

    await bot.download_file(
        file.file_path,
        destination=filepath
    )

    data = await state.get_data()

    save_appeal(
        user_id=message.from_user.id,
        category=data["category"],
        subcategory=data["subcategory"],
        text=data["text"],
        file_path=filepath
    )

    await message.answer(
        "Обращение и вложение успешно сохранены."
    )

    await state.clear()
    
@router.message(AppealForm.file, F.text == "-")
async def save_without_file(
    message: Message,
    state: FSMContext
):
    data = await state.get_data()
    
    save_appeal(
        user_id=message.from_user.id,
        category=data["category"],
        subcategory=data["subcategory"],
        text=data["text"],
        file_path=None
    )
    
    await message.answer(
        "Обращение отправлено."
    )
    
    await state.clear()