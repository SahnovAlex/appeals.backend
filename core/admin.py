import secrets, hashlib
from dataclasses import dataclass

@dataclass
class Admin:
    id: int
    fullname: str
    position: str
    password_hash: str
    password_salt: str
    
    def create(
        telegram_id: int,
        fullname: str,
        position: str,
        password: str
    ):
        password_hash, password_salt = Admin.create_password(password)
        
        return Admin(
            id=telegram_id,
            fullname=fullname,
            position=position,
            password_hash=password_hash,
            password_salt=password_salt
        )
        
        
    def create_password(password: str):
        salt = secrets.token_hex(16)

        password_hash = hashlib.sha256(
            (password + salt).encode('utf-8')
        ).hexdigest()

        return password_hash, salt
    
    def verify_password(
        self,
        password: str,
        stored_hash: str,
        stored_salt: str
    ) -> bool:
        password_hash = hashlib.sha256(
            (password + stored_salt).encode("utf-8")
        ).hexdigest()

        return password_hash == stored_hash