from app.client import client

from app.config import settings


class Embedding:

    def __init__(self):
        self.client = client
        self.model = 'text-embedding-3-small'

    def get_embedding(self, query):

        response = self.client.embeddings.create(
            input=query,
            model = self.model
        )

        return response.data[0].embedding