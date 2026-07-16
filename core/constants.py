from pathlib import Path

CATEGORIES = {
    "study": "Учебный отдел",
    "dorm": "Общежитие",
    "complaint": "Жалоба"
}

SUBCATEGORIES = {
    "study": {
        "schedule": "Расписание",
        "grades": "Оценки"
    },
    "dorm": {
        "checkin": "Заселение",
        "issues": "Проблемы"
    },
    "complaint": {
        "teacher": "На преподавателя",
        "admin": "На администрацию"
    }
}

STATUSES = {
    "InProcessing": "В обработке",
    "Resolved": "Принято",
    "Rejected": "Отклонено"
}

MEDIA_TYPES = {
    "document": {
        "extension": lambda m: Path(m.document.file_name).suffix,
        "file_id": lambda m: m.file_id,
    },
    "photo": {
        "extension": lambda m: ".jpg",
        "file_id": lambda m: m.photo[-1].file_id,
    },
    "video": {
        "extension": lambda m: ".mp4",
        "file_id": lambda m: m.video.file_id,
    },
    "voice": {
        "extension": lambda m: ".ogg",
        "file_id": lambda m: m.voice.file_id,
    },
    "audio": {
        "extension": lambda m: ".mp3",
        "file_id": lambda m: m.audio.file_id,
    },
    "animation": {
        "extension": lambda m: ".gif",
        "file_id": lambda m: m.animation.file_id,
    },
    "video_note": {
        "extension": lambda m: ".mp4",
        "file_id": lambda m: m.video_note.file_id,
    },
}