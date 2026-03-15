
import os
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings

DOC_PATH="docs"

def build_rag():

    if not os.path.exists(DOC_PATH):
        return None

    docs=[]

    for f in os.listdir(DOC_PATH):
        if f.endswith(".txt"):
            loader=TextLoader(os.path.join(DOC_PATH,f))
            docs.extend(loader.load())

    if not docs:
        return None

    embeddings=HuggingFaceEmbeddings()

    db=Chroma.from_documents(docs,embeddings)

    return db.as_retriever()
