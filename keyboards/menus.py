from aiogram.utils.keyboard import InlineKeyboardBuilder

def role_selection_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text="Войти как администратор", callback_data="admin_login")
    kb.button(text="Продолжить как пользователь", callback_data="user_mode")
    kb.adjust(1)
    return kb.as_markup()

def main_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text="Учебный отдел", callback_data="cat_study")
    kb.button(text="Общежитие", callback_data="cat_dorm")
    kb.button(text="Жалоба", callback_data="cat_complaint")
    kb.adjust(1)
    return kb.as_markup()

def sub_meny(category):
    kb = InlineKeyboardBuilder()
    
    if category == "study":
        kb.button(text="Расписание", callback_data="sub_schedule")
        kb.button(text="Оценки", callback_data="sub_grades")
        
    elif category == "dorm":
        kb.button(text="Заселение", callback_data="sub_checkin")
        kb.button(text="Проблемы", callback_data="sub_issues")
        
    elif category == "complaint":
        kb.button(text="На преподавателя", callback_data="sub_teacher")
        kb.button(text="На администрацию", callback_data="sub_admin")
        
    else:
        return
        
    kb.adjust(1)
    return kb.as_markup()

def admin_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text="Обрабатывать обращения", callback_data="process_appeals")
    kb.button(text="Сгенерировать отчет", callback_data="generate_report")
    kb.adjust(1)
    return kb.as_markup()

def appeal_actions_menu(appeal_id: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="Принять", callback_data=f"resolve:{appeal_id}")
    kb.button(text="Отклонить", callback_data=f"reject:{appeal_id}")
    kb.adjust(2)
    return kb.as_markup()