from fastapi import FastAPI
from pydantic import BaseModel
from src.queue.task_queue import TaskQueue
from src.queue.worker import Worker

app = FastAPI(title="Intelligent LLM Router with Queue")

task_queue = TaskQueue()
worker = Worker(task_queue)


class PromptRequest(BaseModel):
    prompt: str


@app.on_event("startup")
def start_worker():
    worker.start()


@app.post("/enqueue")
def enqueue_prompt(request: PromptRequest):
    task_id = task_queue.enqueue(request.prompt)
    return {"task_id": task_id}


@app.get("/result/{task_id}")
def get_result(task_id: str):
    result = task_queue.get_result(task_id)
    if result:
        return result
    return {"status": "processing"}
