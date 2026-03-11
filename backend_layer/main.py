from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import sys
import os
# Add ai_layer to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI
from pydantic import BaseModel
from ai_layer.ai.ai_chat import ai_chat

app = FastAPI()

'''
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app.mount(
    "/frontend_layer",
    StaticFiles(directory=os.path.join(BASE_DIR, "frontend_layer")),
    name="frontend"
)
'''
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):

    response = ai_chat(request.message)

    return {"response": response}