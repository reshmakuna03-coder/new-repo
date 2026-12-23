

docs = [
    {
        "id" : 1,
        "filename" : "xyz.pdf",
       
    },
        {
        "id" : 2,
        "filename" : "abc.pdf"
    },
]


def read_documents():
    return docs


def read_document(doc_id : int):
    for doc in docs:
        if(doc["id"] == doc_id):
            return doc
    return None


def save_document(doc : dict):
    new_id = max((doc["id"] for doc in docs) , default = 0)+1
    
    filedict = {
        "id" : new_id,
        "filename" : doc["filename"]
    }
    docs.append(filedict)
    return filedict


def remove_document(doc_id : int):
    for i,doc in enumerate(docs):
        if(doc["id"] == doc_id):
            docs.pop(i)
            return doc
    return None
    
   
