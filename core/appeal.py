from dataclasses import dataclass

@dataclass
class Appeal:
    id: int
    user_id: int
    category: str
    subcategory: str
    text: str
    file_path: str | None
    created_at: str
    status: str
    resolver_user_id: int | None
    resolved_at: str | None
    