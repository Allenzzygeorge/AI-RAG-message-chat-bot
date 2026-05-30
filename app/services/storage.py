import asyncio
from abc import ABC, abstractmethod
from io import BytesIO

from minio import Minio

from app.core.config import get_settings


class StorageService(ABC):
    @abstractmethod
    async def upload_bytes(self, *, object_key: str, data: bytes, content_type: str) -> None:
        raise NotImplementedError


class MinioStorageService(StorageService):
    def __init__(self) -> None:
        settings = get_settings()
        self.bucket = settings.minio_bucket
        self.client = Minio(
            endpoint=settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=settings.minio_secure,
        )

    async def upload_bytes(self, *, object_key: str, data: bytes, content_type: str) -> None:
        await asyncio.to_thread(self._upload_sync, object_key, data, content_type)

    def _upload_sync(self, object_key: str, data: bytes, content_type: str) -> None:
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)
        self.client.put_object(
            self.bucket,
            object_key,
            BytesIO(data),
            length=len(data),
            content_type=content_type,
        )
