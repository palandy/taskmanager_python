from fastapi import FastAPI, Depends, Request, Form, status
from starlette.responses import RedirectResponse
from starlette.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)
templates = Jinja2Templates(directory="templates")

app = FastAPI()
# Зависимость
def get_db():
 db = SessionLocal()
 try:
    yield db
 finally:
    db.close()

@app.get("/")
async def get_list(req: Request, db: Session = Depends(get_db)):
 tasks = db.query(models.Tasks).all()
 return templates.TemplateResponse("base.html", { "request": req, "tasks_list": tasks })

@app.post("/add")
def create(req: Request, title: str = Form(...), description: str = Form(...), db: Session = Depends(get_db)):
 new_task = models.Tasks(title=title, description=description)
 db.add(new_task)
 db.commit()
 url = app.url_path_for("get_list")
 return RedirectResponse(url=url, status_code=status.HTTP_303_SEE_OTHER)

@app.get("/{task_title}")
def get_uuid(req: Request, task_title, db: Session = Depends(get_db)):
 task = db.query(models.Tasks).filter(models.Tasks.title == task_title).first()
 if task:
   return task.uuid

@app.post("/update/{task_uuid}")
def update(req: Request, task_uuid: str, title1: str = Form(...), description1: str = Form(...), status1: str = Form(...), db: Session = Depends(get_db)):
 task = db.query(models.Tasks).filter(models.Tasks.uuid == task_uuid).first()
 task.title = title1
 task.description = description1
 task.status = status1
 db.commit()
 url = app.url_path_for("get_list")
 return RedirectResponse(url=url, status_code=status.HTTP_303_SEE_OTHER)

@app.get("/delete/{task_uuid}")
def delete(req: Request, task_uuid, db: Session = Depends(get_db)):
 task = db.query(models.Tasks).filter(models.Tasks.uuid == task_uuid).first()
 db.delete(task)
 db.commit()
 url = app.url_path_for("get_list")
 return RedirectResponse(url=url, status_code=status.HTTP_303_SEE_OTHER)