from sqlalchemy.orm import Session
from app.models import *
from app.database import *
from app.schemas import *
from app.utils.jwt_handler import *
from fastapi import APIRouter, HTTPException, Depends, status
from app import models 


router = APIRouter(prefix="/jobs")


@router.post("/", response_model=JobOut)
def create_jobs(job:JobCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    if current_user.role != "employer":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail = "Only Employer Can Create Jobs")
    
    employee = Job(**job.dict(), owner_id = current_user.id)

    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee




@router.get("/", response_model=list[JobOut])
def get_jobs(db:Session = Depends(get_db)):
    return db.query(Job).all()




