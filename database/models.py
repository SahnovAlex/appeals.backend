from datetime import datetime
from core.admin import Admin
from core.appeal import Appeal
from database.db import get_connection

def get_all_appeals() -> list[Appeal]:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("select * from appeals")
    rows = cursor.fetchall()

    conn.close()

    return [
        Appeal(**row)
        for row in rows
    ]

def save_appeal(user_id, category, subcategory, text, file_path):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO appeals (user_id, category, subcategory, text, file_path, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (user_id, category, subcategory, text, file_path, datetime.now().isoformat())
    )
    
    conn.commit()
    conn.close()
    
def find_admin_by_id(admin_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        """
        select id, fullname, position, password_hash, password_salt
        from administrators
        where id = ?
        """,
        (admin_id,)
    )
    
    row = cursor.fetchone()
    if row is None:
        return None
    
    conn.close()
    
    return Admin(*row)

def get_next_appeal():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        """
        select id, user_id, category, subcategory, text, file_path, created_at, status, resolver_user_id, resolved_at
        from appeals
        where status = 'InProcessing'
        order by created_at
        limit 1
        """
    )
    
    row = cursor.fetchone()
    if row is None:
        return None
    
    conn.close()
    
    return Appeal(*row)

def process_appeal(
    appeal_id: int,
    resolver_user_id: int,
    status: str
):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        """
        update appeals
        set
            status = ?,
            resolver_user_id = ?,
            resolved_at = datetime('now')
        where id = ?
        """,
        (status, resolver_user_id, appeal_id)
    )
    
    conn.commit()
    conn.close()