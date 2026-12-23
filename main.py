
from fastapi import FastAPI
from routers.router_doc import routerApp

app = FastAPI()

app.include_router(routerApp)


@app.get("/")
def getHome():
    return {"message" : "Home"}


    
   
