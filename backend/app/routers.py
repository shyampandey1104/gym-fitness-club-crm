from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix='/api', tags=['ERP Modules'])

@router.get('/members', response_model=List[schemas.MemberOut])
def list_members(db: Session = Depends(get_db)):
    return db.query(models.Member).order_by(models.Member.id.desc()).all()

@router.post('/members', response_model=schemas.MemberOut, status_code=201)
def create_members(payload: schemas.MemberCreate, db: Session = Depends(get_db)):
    item = models.Member(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/members/{item_id}', status_code=204)
def delete_members(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Member).filter(models.Member.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Member not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/leads', response_model=List[schemas.LeadOut])
def list_leads(db: Session = Depends(get_db)):
    return db.query(models.Lead).order_by(models.Lead.id.desc()).all()

@router.post('/leads', response_model=schemas.LeadOut, status_code=201)
def create_leads(payload: schemas.LeadCreate, db: Session = Depends(get_db)):
    item = models.Lead(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/leads/{item_id}', status_code=204)
def delete_leads(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Lead).filter(models.Lead.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Lead not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/trainers', response_model=List[schemas.PtSessionOut])
def list_trainers(db: Session = Depends(get_db)):
    return db.query(models.PtSession).order_by(models.PtSession.id.desc()).all()

@router.post('/trainers', response_model=schemas.PtSessionOut, status_code=201)
def create_trainers(payload: schemas.PtSessionCreate, db: Session = Depends(get_db)):
    item = models.PtSession(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/trainers/{item_id}', status_code=204)
def delete_trainers(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.PtSession).filter(models.PtSession.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='PT Session not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/checkins', response_model=List[schemas.CheckInOut])
def list_checkins(db: Session = Depends(get_db)):
    return db.query(models.CheckIn).order_by(models.CheckIn.id.desc()).all()

@router.post('/checkins', response_model=schemas.CheckInOut, status_code=201)
def create_checkins(payload: schemas.CheckInCreate, db: Session = Depends(get_db)):
    item = models.CheckIn(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/checkins/{item_id}', status_code=204)
def delete_checkins(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.CheckIn).filter(models.CheckIn.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Check-In not found')
    db.delete(item)
    db.commit()
    return None

