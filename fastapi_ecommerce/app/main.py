from fastapi import FastAPI, HTTPException, Query
app = FastAPI()

# static route
@app.get('/')
def root ():
    return {"message": "Welcome to FastAPI E-commerce!"}



