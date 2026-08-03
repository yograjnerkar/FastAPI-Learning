from fastapi import FastAPI,Depends
from src.utils.db import engine, Base
from src.tasks.models import Task
from src.utils.db import get_db,SessionLocal
from src.tasks.dtos import TaskCreate, TaskResponse

Base.metadata.create_all(bind=engine)   
app = FastAPI(title="Task Management API")




@app.get("/")
def read_root():
    return {"message": "Welcome to the Task Management API!"}

@app.get("/tasks/{id}", response_model=TaskResponse)
def get_Task(id,db=Depends(get_db)):
    task=db.query(Task).filter(Task.id==id).first()
    if not task:
        return {"message":"Task not found"}
    return task
    

@app.post("/tasks/")
def create_task(task: TaskCreate,db: SessionLocal = Depends(get_db),Response_model=TaskResponse):
    app_task= Task(title=task.title, description=task.description)
    db.add(app_task)
    db.commit()
    db.refresh(app_task)
    return app_task

# class Task(Base):
#     __tablename__ = "tasks"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, index=True)
#     description = Column(String, index=True)
#     is_completed = Column(Boolean, default=False)