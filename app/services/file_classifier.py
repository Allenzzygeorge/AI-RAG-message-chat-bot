from pathlib import PurePath

from app.models.enums import FileKind

DOCUMENT_EXTENSIONS = {".pdf", ".docx", ".txt"}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a", ".aac"}


def classify_file_kind(filename: str, content_type: str | None) -> FileKind:
    normalized_content_type = (content_type or "").lower()
    suffix = PurePath(filename).suffix.lower()

    if normalized_content_type.startswith("image/") or suffix in IMAGE_EXTENSIONS:
        return FileKind.IMAGE
    if normalized_content_type.startswith("audio/") or suffix in AUDIO_EXTENSIONS:
        return FileKind.AUDIO
    if normalized_content_type in {
        "application/pdf",
        "text/plain",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    } or suffix in DOCUMENT_EXTENSIONS:
        return FileKind.DOCUMENT
    return FileKind.UNKNOWN


def sanitize_filename(filename: str) -> str:
    safe_chars = {"-", "_", "."}
    cleaned = "".join(char if char.isalnum() or char in safe_chars else "_" for char in filename)
    return cleaned.strip("._") or "upload"
