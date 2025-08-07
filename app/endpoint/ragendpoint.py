from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
from tempfile import NamedTemporaryFile
from app.config import settings
from app.embedding import Embedding
from app.helpers import chunker
from app.pinecone import pinecone_class
import pymupdf
import uuid


router = APIRouter()


@router.post('/index_document')
async def index(file: list[UploadFile] = File(...)):
    bot_id = uuid.uuid4()
    documents = []
    for myfile in file:
        read_file = await myfile.read()

        with NamedTemporaryFile(delete=False) as tmp:
            tmp.write(read_file)
            tempname = tmp.name
        try:
            document = pymupdf.open(tempname)
            rag_id = 'rag'
            value = 1
            for doc in document:
                text = doc.get_text()
                chunk = await chunker(text, bot_id, rag_id + str(value))
                documents.append(chunk)
                value += 1
        except Exception as e:
            return JSONResponse({"error": str(e)}, status_code=500)
    index_stage =  pinecone_class.upsert_documents(documents)

    return JSONResponse({"indexed": 'success', 'bot_id': str(bot_id)})

class Message(BaseModel):
    bot_id: str
    query: str

@router.post('/message-agent')
async def message(body: Message):
    bot_id = body.bot_id
    query = body.query



