from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from datetime import datetime
from pathlib import Path
from aiogram.types import FSInputFile

import database.models as models
import keyboards.menus as menus
import core.constants as constants
from core.appeals_document import AppealReportBuilder

router = Router()

@router.callback_query(F.data == 'process_appeals')
async def process_appeals(callback: CallbackQuery):    
    await show_next_appeal(callback.message)
    await callback.answer()
    
@router.callback_query(F.data.startswith("resolve:"))
async def resolve_appeal(callback: CallbackQuery):
    appeal_id = int(callback.data.split(":")[1])
    
    models.process_appeal(
        appeal_id=appeal_id,
        resolver_user_id=callback.from_user.id,
        status="Resolved"
    )
    
    await callback.message.answer(
        "Обращение принято."
    )
    
    await show_next_appeal(callback.message)
    await callback.answer()
    
@router.callback_query(F.data.startswith("reject:"))
async def reject_appeal(callback: CallbackQuery):
    appeal_id = int(callback.data.split(":")[1])
    
    models.process_appeal(
        appeal_id=appeal_id,
        resolver_user_id=callback.from_user.id,
        status="Rejected"
    )
    
    await callback.message.answer(
        "Обращение отклонено."
    )
    
    await show_next_appeal(callback.message)
    await callback.answer()
    
@router.callback_query(F.data == "generate_report")
async def generate_report(callback: CallbackQuery):
    admin = models.find_admin_by_id(callback.from_user.id)
    
    if not admin:
        await callback.answer("Нет доступа", show_alert=True)
        return
    
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"{today}_{admin.fullname}.docx"
    path = Path("reports") / filename
    
    path.parent.mkdir(exist_ok=True)
    
    builder = AppealReportBuilder(admin_fullname=admin.fullname)
    builder.build()
    builder.save(str(path))
    
    await callback.message.answer_document(
        FSInputFile(path),
        caption="Отчёт сформирован."
    )
    
    await callback.answer()
    
    
async def show_next_appeal(message: Message):
    appeal = models.get_next_appeal()
    
    if appeal is None:
        await message.answer("Нет обращений для обработки.")
        return
    
    category_name = constants.CATEGORIES.get(
        appeal.category,
        appeal.category
    )
    
    subcategory_name = constants.SUBCATEGORIES.get(
        appeal.category,
        {}
    ).get(
        appeal.subcategory,
        appeal.subcategory
    )
    
    text = (
        f"Обращение №{appeal.id}\n\n"
        f"Категория: {category_name}\n"
        f"Подкатегория: {subcategory_name}\n"
        f"Обращение:\n {appeal.text}"
    )
    
    if appeal.file_path and Path(appeal.file_path).exists():
        document = FSInputFile(appeal.file_path)
        
        await message.answer_document(
            document=document,
            caption=f"Файл к обращению №{appeal.id}"
        )
    
    await message.answer(
        text,
        reply_markup=menus.appeal_actions_menu(appeal.id)
    )
    