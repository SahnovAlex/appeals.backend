import sqlite3
from core.admin import Admin

DB_PATH = "appeals.db"

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   create table if not exists appeals (
                       id integer primary key autoincrement,
                       user_id integer not null,
                       category text not null,
                       subcategory text not null,
                       text text not null,
                       file_path text,
                       created_at text not null default (datetime('now')),
                       status text not null check (status in ('InProcessing', 'Resolved', 'Rejected')) default 'InProcessing',
                       resolver_user_id integer default null,
                       resolved_at text default null
                   )
                   """)
    cursor.execute("""
                   create table if not exists administrators (
                       id integer primary key not null,
                       fullname text not null,
                       position text not null,
                       password_hash text not null,
                       password_salt text not null
                   )
                   """)
    
    
    # Создаем администратора/администраторов, если их еще нет
    # Чтобы узнать идентификатор пользователя, который будет администратором, использовать команду /start в Telegram-боте @getmyid_bot
    create_admin(
        telegram_id=5292689941,
        fullname="Иван Иванов",
        position="Отец нации",
        password="admin"
    )
    conn.commit()
    conn.close()
   
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
   
def create_admin(
    telegram_id: int,
    fullname: str,
    position: str,
    password: str
):
    conn = get_connection()
    cursor = conn.cursor()
    
    admin = Admin.create(
        telegram_id=telegram_id,
        fullname=fullname,
        position=position,
        password=password
    )
    
    cursor.execute(
        "insert or ignore into administrators (id, fullname, position, password_hash, password_salt) values (?, ?, ?, ?, ?)",
        (admin.id, admin.fullname, admin.position, admin.password_hash, admin.password_salt)
    )
    conn.commit()
    conn.close()
