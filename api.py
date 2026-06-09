from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from auth import verify_token
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class TaskRequest(BaseModel):
    task: str

@app.get("/")
def health():
    return {"status": "API is running", "message": "Welcome to AI Productivity Assistant"}

@app.post("/generate")
def generate(request: TaskRequest, token: str = Depends(verify_token)):
    if not request.task.strip():
        raise HTTPException(status_code=400, detail="Task cannot be empty")
    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=[{"role": "user", "content": f"Help me with this task: {request.task}"}]
        )
        result = response.choices[0].message.content
        os.makedirs("outputs", exist_ok=True)
        with open("outputs/response.txt", "w") as f:
            f.write(result)
        return {"status": "success", "response": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/outputs")
def get_outputs():
    try:
        with open("outputs/response.txt", "r") as f:
            content = f.read()
        return {"output": content}
    except:
        raise HTTPException(status_code=404, detail="No output found")