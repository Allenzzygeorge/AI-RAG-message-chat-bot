from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas.message import MessageCreate


def test_message_create_requires_exactly_one_sender() -> None:
    user_id = uuid4()
    bot_id = uuid4()

    with pytest.raises(ValidationError):
        MessageCreate(sender_user_id=user_id, sender_bot_id=bot_id, body="hello")

    with pytest.raises(ValidationError):
        MessageCreate(body="hello")

    message = MessageCreate(sender_user_id=user_id, body="hello")

    assert message.sender_user_id == user_id
    assert message.sender_bot_id is None
