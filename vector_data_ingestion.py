import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from pinecone_text.sparse import BM25Encoder
from langchain_community.retrievers import PineconeHybridSearchRetriever
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

data_folder = r"C:\ARGO-AI\data\ARGO-Knowledge-Base"
all_documents = []

for filename in os.listdir(data_folder):
    if filename.lower().endswith(".pdf"):
        file_path = os.path.join(data_folder, filename)

        loader = PyPDFLoader(file_path)
        documents = loader.load()

        all_documents.extend(documents)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(all_documents)

embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

texts=[doc.page_content for doc in chunks]
metadatas = [doc.metadata for doc in chunks]

bm25_encoder=BM25Encoder()
bm25_encoder.fit(texts)
bm25_encoder.dump("bm25_encoder.json")

pc=Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index_name=os.getenv('PINECONE_INDEX_NAME')

if not pc.has_index(index_name):
    pc.create_index(
        index_name,
        dimension=384,
        metric='dotproduct',
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

index=pc.Index(os.getenv('PINECONE_INDEX_NAME'))


retriever=PineconeHybridSearchRetriever(
    index=index,
    embeddings=embeddings,
    sparse_encoder=bm25_encoder
)

retriever.add_texts(
    texts,
    metadatas=metadatas
)

print("Successfully uploaded to Pinecone")
