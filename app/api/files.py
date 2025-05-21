from fastapi import APIRouter, File, UploadFile, Form
from app.minio_client import client, MINIO_BUCKET
from app.cassandra_client import insert_file_metadata, get_all_files
import uuid

router = APIRouter()

@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    description: str = Form(""),
    uploader_id: str = Form("")
):
    file_id = str(uuid.uuid4())
    object_name = f"{file_id}_{file.filename}"

    content = await file.read()
    client.put_object(
        MINIO_BUCKET,
        object_name,
        data=content,
        length=len(content),
        content_type=file.content_type
    )

    file_url = f"http://localhost:9000/{MINIO_BUCKET}/{object_name}"
    insert_file_metadata(file.filename, file_url, description, uploader_id)
    return {"url": file_url, "filename": file.filename}

@router.get("/files")
def list_files():
    return get_all_files()


@router.get("/test-upload-visible")
def test_visible():
    return {"ok": True}