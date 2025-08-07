from pinecone import Pinecone
from starlette.responses import JSONResponse

from app.config import settings


class VectorStore:

    def __init__(self):
        self.client = Pinecone(api_key=settings.PINECONE_API_KEY)
        self.index_name = 'rag'
        self.index = self.client.Index(self.index_name)

    def upsert_documents(self, documents):
        try:
            self.index.upsert(documents, settings.NAMESPACE)
        except Exception as e:
            return JSONResponse({"error": str(e)}, status_code=500)

    def search_index(self, query):

        index = self.create_index()

        index.query()



    def delete_index(self):

        self.client.delete_index(self.index_name)


pinecone_class = VectorStore()