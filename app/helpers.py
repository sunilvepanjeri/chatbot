import tiktoken
from openai import embeddings

from app.embedding import Embedding


encoding = tiktoken.encoding_for_model('text-embedding-3-small')

embedding_model = Embedding()



async def get_number_of_tokens(text):

    tokens = encoding.encode(text)

    return tokens

async def chunker(text, bot_id, rag_id):


    tokens = await get_number_of_tokens(text)

    text_embedding = embedding_model.get_embedding(text)

    data = (
        rag_id,
        text_embedding,
        {
        'bot_id': str(bot_id),
        'tokens': len(tokens),
        'text': text
        }
    )
    return data










