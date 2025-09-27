from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

# Added: This block is crucial to prevent "Failed to fetch" errors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"]
)

# Changed: Updated to your specific secret name from the quiz
TOKEN = os.environ.get("GA2_TOKEN_C0D2", None)

@app.get("/")
def greet():
    return {"Hello": "World!"}

@app.get("/token")
def token():
    if TOKEN:
        return {"success": True, "token": TOKEN[:4]}
    else:
        raise HTTPException(status_code=404, detail="Token not found")
