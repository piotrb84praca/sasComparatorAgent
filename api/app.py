from fastapi import FastAPI
from pydantic import BaseModel
from agent.config import run_agent
from fastapi.staticfiles import StaticFiles

app = FastAPI()

class Request(BaseModel):
    sas_di: str
    sas_eg: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(req: Request):
    return {"result": run_agent(req.sas_di, req.sas_eg)}

app.mount("/", StaticFiles(directory="api/static", html=True), name="static")
