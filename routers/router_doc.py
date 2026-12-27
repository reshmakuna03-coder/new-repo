
from fastapi import HTTPException,APIRouter,Depends
from pydantic import BaseModel
from services.service_doc import read_document,read_documents,remove_document,save_document,update_document


routerApp = APIRouter()

class DocumentCreate(BaseModel):
    filename : str

def testDepends():
   return {"test" : "value"}

@routerApp.get("/documents",status_code=200 )
def get_documents(test : dict =  Depends(testDepends)):
    
    return [read_documents(),test]


@routerApp.get("/document/{doc_id}" ,status_code= 200)
def get_document(doc_id : str):
    document = read_document(doc_id)
    if document is None:
       raise HTTPException( status_code=404 ,detail= "Document not found")
    return document

@routerApp.post("/document",status_code=201)
def create_document(doc : DocumentCreate):
   return save_document(doc.model_dump())

@routerApp.delete("/document/{doc_id}" ,status_code=200)
def delete_document(doc_id : str):
    doc = remove_document(doc_id)
    if doc is None:
      raise HTTPException( status_code=404 ,detail= "Document not found")
    return doc

@routerApp.put("/documents/{doc_id}" , status_code=200)
def put_document(doc_id:str,doc :DocumentCreate):
   
   document = update_document(doc_id,doc.model_dump())
   if document is None:
      raise HTTPException( status_code=404 ,detail= "Document not found")
   return document
    
   
