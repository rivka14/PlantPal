from uuid import uuid4

from fastapi import APIRouter, Depends

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.schemas.photos import UploadUrl, UploadUrlRequest

router = APIRouter(prefix="/v1/photos", tags=["photos"], dependencies=[Depends(mock_only)])


@router.post("/upload-url")
def create_upload_url(body: UploadUrlRequest, user: CurrentUser) -> UploadUrl:
    ext = body.content_type.split("/")[1].replace("jpeg", "jpg")
    path = f"{user.id}/{uuid4()}.{ext}"
    return UploadUrl(path=path, signed_upload_url=f"https://mock.storage.local/upload/{path}")
