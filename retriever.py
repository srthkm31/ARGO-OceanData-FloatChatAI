import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from pinecone_text.sparse import BM25Encoder
from langchain_community.retrievers import PineconeHybridSearchRetriever
from pinecone import Pinecone

load_dotenv()

embeddings=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

pc=Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index=pc.Index(os.getenv('PINECONE_INDEX_NAME'))

bm25_encoder=BM25Encoder().load(r'C:\ARGO-AI\bm25_encoder.json')

retriever=PineconeHybridSearchRetriever(
    index=index,
    embeddings=embeddings,
    sparse_encoder=bm25_encoder
)

# query = "What are PRES, TEMP and PSAL measurements in Core Argo?"

# result=retriever.invoke(query)

# for i, doc in enumerate(result, 1):
#     print(f'result {i}')
#     print(doc.page_content)
#     print("Metadata:", doc.metadata)