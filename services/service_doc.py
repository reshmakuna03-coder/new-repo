
from db import mongo_collection
from bson import ObjectId
from bson.errors import InvalidId
from pymongo import ReturnDocument

def serialize(doc):
    doc["id"] = str(doc.pop("_id"))
    return doc

def read_documents():
    docs = mongo_collection.find()
    result = []
    for doc in docs:
        result.append(serialize(doc))
    return result


def read_document(doc_id : str):
    try:
        docId = ObjectId(doc_id)
    except InvalidId:
        return None
    result = mongo_collection.find_one({
        "_id" : docId
    })
    if result is None:
        return None
    return serialize(result)


def save_document(doc : dict):
    new_document = mongo_collection.insert_one(doc)
    new_doc = mongo_collection.find_one({
        "_id": new_document.inserted_id
    })
    return serialize(new_doc)


def remove_document(doc_id : str):
    try:
        docId = ObjectId(doc_id)
    except InvalidId:
        return None
    result = mongo_collection.find_one_and_delete({
        "_id" : docId
    })
    if result is None:
        return None
    return serialize(result)

def update_document(doc_id : str, doc : dict):
    try:
        docId = ObjectId(doc_id)
    except InvalidId:
        return None
    result = mongo_collection.find_one_and_update({
        "_id" : docId
    },{
        "$set" : doc
    },
    return_document=ReturnDocument.AFTER
    )
    if result is None:
        return None
    return serialize(result)


   
