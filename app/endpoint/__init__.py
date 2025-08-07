from fastapi import APIRouter
from . import ragendpoint


router = APIRouter()


router.include_router(ragendpoint.router,tags=['ragendpoint'], prefix='/rag')


