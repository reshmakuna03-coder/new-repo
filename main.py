
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()


docs = [
    {
        "id" : 1,
        "filename" : "xyz.pdf"
    },
        {
        "id" : 2,
        "filename" : "abc.pdf"
    },
]

class file(BaseModel):
    filename : str

@app.get("/")
def getHome():
    return {"message" : "Home"}

@app.get("/documents")
def get_documents():
    return docs
@app.get("/document/{doc_id}")
def get_document(doc_id : int):
    for doc in docs:
        if(doc["id"] == doc_id):
            return doc

    return{"message" : " file not found"}

@app.post("/document")
def create_document(doc : file):
    
    filedict = {
        "id" : len(docs)+1,
        "filename" : doc.filename
    }
    docs.append(filedict)
    return docs

@app.delete("/document/{doc_id}")
def delete_document(doc_id : int):
    for doc in docs:
        if(doc["id"] == doc_id):
            docs.remove(doc)
    return docs
