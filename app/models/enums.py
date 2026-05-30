from enum import StrEnum


class BotKind(StrEnum):
    SYSTEM = "system"
    CUSTOM = "custom"


class ConversationType(StrEnum):
    HUMAN = "human"
    BOT = "bot"
    GROUP = "group"


class FileKind(StrEnum):
    DOCUMENT = "document"
    IMAGE = "image"
    AUDIO = "audio"
    UNKNOWN = "unknown"


class MessageSenderRole(StrEnum):
    USER = "user"
    BOT = "bot"
    SYSTEM = "system"


class ProcessingStatus(StrEnum):
    UPLOADED = "uploaded"
    QUEUED = "queued"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"
