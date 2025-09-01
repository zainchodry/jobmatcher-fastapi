from sqlalchemy.orm import Session
from app.models import *
from app.database import *
from app.schemas import *
from app.utils.jwt_handler import *
from app import models 
from fastapi import APIRouter, HTTPException, Depends, status


router = APIRouter(prefix="/applications")


@router.post("/", response_model=ApplicationOut)
def application_cretae(application:ApplicationCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    existing = db.query(Application).filter(models.Job.id == application.job_id).first()
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job Not Found")
    

    new_application = models.Application(job_id=existing.id, applicant_id=current_user.id)
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    return new_application





@router.get("/", response_model=list[ApplicationOut])
def list_applications(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if current_user.role == "employer":
        return db.query(models.Application).join(models.Job).filter(models.Job.owner_id == current_user.id).all()
    return db.query(models.Application).filter(models.Application.applicant_id == current_user.id).all()



