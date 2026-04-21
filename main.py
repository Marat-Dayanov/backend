import os
import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Body
import mimetypes
from typing import List

from pydantic import BaseModel

class Item(BaseModel):
    id: int
    username: str
    birthdate: str
    phone: str
    email: str
    technologies: List[str]
    rating: float
    review: str


tasks = [
    {
      "id": 1,
      "username": "\u0410\u043b\u0435\u043a\u0441\u0435\u0439 \u0418\u0432\u0430\u043d\u043e\u0432",
      "birthdate": "1000-05-15",
      "phone": "+7 (912) 345-67-89",
      "email": "alexey@example.com",
      "technologies": [
          "HTML",
          "CSS",
          "JavaScript"
      ],
      "rating": 8,
      "review": "perfect"
    },
    {
      "id": 2,
      "username": "\u041c\u0430\u0440\u0438\u044f \u041f\u0435\u0442\u0440\u043e\u0432\u0430",
      "birthdate": "1985-11-22",
      "phone": "+7 (987) 654-32-10",
      "email": "maria@example.com",
      "technologies": [
          "VueJS",
          "JavaScript",
          "CSS"
      ],
      "rating": 9,
      "review": "good"
    },
  ]

def adjusting():
    mimetypes.init()
    mimetypes.add_type("application/javascript", ".js", True)
    mimetypes.add_type("application/javascript", ".mjs", True)

if __name__ == "__main__":

    adjusting()

    app = FastAPI()
    projectUrl = '/'
    projectDir = './dist'

    # origins = [
    #     "http://localhost:8080"
    # ]

    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=origins,          # Allows specified origins
    #     allow_credentials=True,         # Allows cookies to be sent cross-origin
    #     allow_methods=["*"],            # Allows all methods (GET, POST, PUT, DELETE, etc.)
    #     allow_headers=["*"],            # Allows all headers
    # )

    @app.get("/tasks/{task_id}")
    async def read_task(task_id: int):
        findTask = None

        if task_id:
            for task in tasks:
                if task['id'] == task_id:
                    findTask = task
        print(findTask)
        return findTask

    @app.put("/tasks/")
    async def create_task(task: Item = Body(...)):
        tasks.append(task)
        print(tasks)
        return task


    @app.get("/tasks/")
    async def read_tasks(minPriority: int | None = None, maxPriority: int | None = None):
        if minPriority and maxPriority:
            filtered_tasks = list(filter(lambda task: minPriority <= task['priority'] <= maxPriority, tasks))
            return filtered_tasks
        return tasks

    @app.get("/")
    async def read_root():
        file = projectDir + '/index.html'
        if os.access(file, os.F_OK):
            return FileResponse(file)
        else:
            return HTMLResponse(content = '<h>Hello</h>')

    app.mount(projectUrl, StaticFiles(directory=projectDir, html=True))

    host = "127.0.0.1"
    port = 8000
    uvicorn.run(app, host=host, port=port)
