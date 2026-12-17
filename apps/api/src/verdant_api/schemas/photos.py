from typing import Literal

from pydantic import BaseModel


class UploadUrlRequest(BaseModel):
    content_type: Literal["image/jpeg", "image/png", "image/webp"] = "image/jpeg"


class UploadUrl(BaseModel):
    path: str
    """Storage path to send to /v1/identify or POST /v1/plants."""
    signed_upload_url: str
    """PUT the compressed image bytes here."""
