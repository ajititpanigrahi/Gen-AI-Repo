"""
    PdfReader is the predefined class
    PdfReader used to read data from pdf file
"""
import os
from pypdf import PdfReader

"""
    SentenceTransformer is the predefined class
    SentenceTransformer used to create the embebbings
"""
from sentence_transformers import SentenceTransformer

# chromadb, used to store the number vectors
import chromadb

# OpenAI- used to generate AI output
from openai import OpenAI

# load Embedding Model, This Model is used to perform Tokenization, Token ID's, Embedding(vectors)
# In Google so many llm are there the below is free one and performance was is better
model = SentenceTransformer("all-MiniLM-L6-v2")

# python connect to chormadb, initilize the chromadb, store the Embeddings(Vectors)
client = chromadb.Client()
# create the table (collection)
collection = client.create_collection("pdf_data")
# client = chromadb.HttpClient(host="localhost", port=8001)
# collection = client.get_or_create_collection("pdf_data")
# CHROMA_DIR = os.getenv("CHROMA_DIR", "/app/chroma_data")
# client = chromadb.PersistentClient(path=CHROMA_DIR)
# collection = client.get_or_create_collection("pdf_data")


# read data from pdf file
def read_pdf(pdf_path):
    #create reader object
    reader = PdfReader(pdf_path)

    #store the data in a global variable
    text = ""

   #read the data from each pages
    for page in reader.pages:
        extracted_text = page.extract_text()
        if extracted_text:
            text += extracted_text

    return text


# all-MiniLM-L6-v2 This model can handle 500 character size at a time
# model to model this chunk varies , here 20 chunks are possible
def chunk_text(text):
    chunk_size = 500
    chunks = []

    #starting value 0, stepup value - 500
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


# Embeddings , creating Embeddings for chunks
def create_embeddings(chunks):
    embeddings = model.encode(chunks)
    return embeddings


# store in chorma db, whatever the embeddings & chunks we need to store it in chorma DB.
# embeddings needs to convert into list
def store_in_chromadb(chunks, embeddings):
    collection.add(
        documents=chunks,
        embeddings=embeddings.tolist(),
        ids=[str(i) for i in range(len(chunks))]
    )
    return "Data Stored in chromaDB Successfully !!!"


# search question in chormadb
# we need to convert question to embedding as we need to search this DB, encode method of model accpects list.
# top matched results here we want only top 2 results
def search_query(question):
    query_embedding = model.encode([question])
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=2
    )
    return results

# generate output use open api key
# Searching answer
def generate_answer(question, context):
    #✅ Load API key from environment variable (NEVER hardcode it)
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY environment variable is not set. "
            "Set it in your .env file or system environment."
        )

    openai_client = OpenAI(api_key=api_key)

    prompt = f"""
    Answer the question using below context only
    Context:
    {context}
    Question:
    {question}
    """
    response = openai_client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    final_answer = response.choices[0].message.content
    return final_answer

# complete flow
# read_pdf
# chunk
# embedding
# chomadb
# search
# generate the output using (GenmiAI/OpenAI/Claude/Perplxity) any one of the AI Tool