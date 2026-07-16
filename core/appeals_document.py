from docx import Document
from datetime import datetime
import database.models as models
import core.constants as constants

class AppealReportBuilder:
    def __init__(self, admin_fullname: str):
        self.admin_fullname = admin_fullname
        self.document = Document()
        
    def build(self):
            self._add_title()
            self._add_table()
            return self.document
        
    def _add_title(self):
        today = datetime.now().strftime("%Y-%m-%d")
        
        self.document.add_heading(
            f"Отчёт по обращениям ({today})", level=1
        )
        self.document.add_paragraph(
            f"Сформировал: {self.admin_fullname}"
        )
            
    def _add_table(self):
        appeals = models.get_all_appeals()
        
        table = self.document.add_table(rows=1, cols=7)
        table.style = "Table Grid"
        
        headers = [
            "Категория",
            "Подкатегория",
            "Создано",
            "Текст обращения",
            "Статус",
            "Решивший",
            "Закрыто"
        ]
        
        for i, h in enumerate(headers):
            table.rows[0].cells[i].text = h
            
        for appeal in appeals:
            resolver = self._get_resolver(appeal.resolver_user_id)
            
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
            
            status_name = constants.STATUSES.get(
                appeal.status,
                appeal.status
            )
            
            row = table.add_row().cells
            row[0].text = category_name
            row[1].text = subcategory_name
            row[2].text = appeal.created_at
            row[3].text = appeal.text
            row[4].text = status_name
            row[5].text = resolver if resolver else "Не назначен"
            row[6].text = appeal.resolved_at if appeal.resolved_at else "Открыто"
                    
    def _get_resolver(self, user_id: int | None):
        if not user_id:
            return None
        
        admin = models.find_admin_by_id(user_id)
        if not admin:
            return None
        
        return f"{admin.fullname} ({admin.position})"
        
    def save(self, path: str) -> str:
        self.document.save(path)
        return path