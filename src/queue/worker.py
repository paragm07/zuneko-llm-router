import threading
import time
from src.router.intelligent_router import IntelligentRouter


class Worker:
    def __init__(self, task_queue):
        self.task_queue = task_queue
        self.router = IntelligentRouter()
        self.running = True

    def start(self):
        print("Worker starting...")
        thread = threading.Thread(target=self.run, daemon=True)
        thread.start()

    def run(self):
        print("Worker thread running...")
        while self.running:
            try:
                print("Worker waiting for task...")
                task_id, prompt = self.task_queue.get_task()
                print(f"Worker got task: {task_id}")

                result = self.router.process_request(prompt)

                self.task_queue.store_result(task_id, result)
                print(f"Worker stored result: {task_id}")

            except Exception as e:
                print("Worker error:", e)
                time.sleep(1)
