from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
import sqlite3

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "tasks": tasks
        }
    )


@app.post("/add-task")
def add_task(
    task_name: str = Form(...),
    description: str = Form(...),
    priority: str = Form(...)
):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks(task_name, description, priority)
        VALUES (?, ?, ?)
        """,
        (task_name, description, priority)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(url="/", status_code=303)


@app.get("/delete-task/{task_id}")
def delete_task(task_id: int):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(url="/", status_code=303)


@app.get("/edit-task/{task_id}")
def edit_task(request: Request, task_id: int):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )

    task = cursor.fetchone()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={
            "request": request,
            "task": task
        }
    )


@app.post("/update-task/{task_id}")
def update_task(
    task_id: int,
    task_name: str = Form(...),
    description: str = Form(...),
    priority: str = Form(...)
):

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET task_name = ?, description = ?, priority = ?
        WHERE id = ?
        """,
        (task_name, description, priority, task_id)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(
        url="/",
        status_code=303
    )