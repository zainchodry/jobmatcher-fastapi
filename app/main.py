from app.routes import users, applications, jobs
from fastapi import FastAPI
from app.database import *



Base.metadata.create_all(engine)


app = FastAPI()

app.include_router(users.router)
app.include_router(jobs.router)
app.include_router(applications.router)



