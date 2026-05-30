import uuid

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin
from app.models.enums import ConversationType


class Conversation(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "conversations"

    conversation_type: Mapped[ConversationType] = mapped_column(
        Enum(ConversationType),
        nullable=False,
    )
    title: Mapped[str | None] = mapped_column(String(160), nullable=True)
    created_by_user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    metadata_: Mapped[dict[str, object]] = mapped_column(
        "metadata",
        JSONB,
        nullable=False,
        default=dict,
    )


class ConversationMember(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "conversation_members"
    __table_args__ = (
        CheckConstraint(
            "(user_id IS NOT NULL AND bot_id IS NULL) OR "
            "(user_id IS NULL AND bot_id IS NOT NULL)",
            name="ck_conversation_members_one_actor",
        ),
        UniqueConstraint("conversation_id", "user_id", name="uq_conversation_user_member"),
        UniqueConstraint("conversation_id", "bot_id", name="uq_conversation_bot_member"),
        Index("ix_conversation_members_conversation_id", "conversation_id"),
        Index("ix_conversation_members_user_id", "user_id"),
        Index("ix_conversation_members_bot_id", "bot_id"),
    )

    conversation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("conversations.id", ondelete="CASCADE"),
        nullable=False,
    )
    user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=True,
    )
    bot_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("bot_definitions.id", ondelete="CASCADE"),
        nullable=True,
    )
