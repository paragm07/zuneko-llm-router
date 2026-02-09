import queue
import uuid


class TaskQueue:
    def __init__(self):
        self.queue = queue.Queue()
        self.results = {}

    def enqueue(self, prompt: str) -> str:
        """
        Add a new task to the queue.
        Returns a task_id.
        """
        task_id = str(uuid.uuid4())
        self.queue.put((task_id, prompt))
        return task_id

    def get_task(self):
        """
        Worker pulls task from queue.
        """
        return self.queue.get()

    def store_result(self, task_id: str, result: dict):
        """
        Store completed result.
        """
        self.results[task_id] = result

    def get_result(self, task_id: str):
        """
        Fetch result for client.
        """
        return self.results.get(task_id)
