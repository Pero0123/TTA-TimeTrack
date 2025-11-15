from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from datetime import datetime
from .database import engine, SessionLocal
from .models import Base, TimeEntriesDB
from .schemas import StartTimeEntry, RetrieveTimeEntry

app = FastAPI()

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)


# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Optional helper: commit or rollback
def commit_or_rollback(db: Session, error_msg: str):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=error_msg)


# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

#Get all entries
@app.get("/api/entries", response_model=list[RetrieveTimeEntry])
def get_all_entries(db: Session = Depends(get_db)):
    entries = db.query(TimeEntriesDB).all()
    return entries


#Get a single entry
@app.get("/api/entry/{entry_id}", response_model=RetrieveTimeEntry)
def get_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.get(TimeEntriesDB, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    return entry


#Create new entry using post
@app.post("/api/entry/start", response_model=RetrieveTimeEntry)
def start_entry(payload: StartTimeEntry, db: Session = Depends(get_db)):
    entry = TimeEntriesDB(
        name=payload.name,
        startTime=datetime.now(),
        endTime=None,
        duration=None
    )
    db.add(entry)
    commit_or_rollback(db, "Failed to create time entry")
    db.refresh(entry)
    return entry


#Finish an existing entry using patch
@app.patch("/api/entry/{entry_id}/finish", response_model=RetrieveTimeEntry)
def finish_entry(entry_id: int, db: Session = Depends(get_db)):
    entry = db.get(TimeEntriesDB, entry_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    if entry.endTime is not None:
        raise HTTPException(status_code=400, detail="Entry already finished")

    entry.endTime = datetime.now()
    entry.duration = int((entry.endTime - entry.startTime).total_seconds())#update this later to show HH:MM:SS

    commit_or_rollback(db, "Failed to finish time entry")
    db.refresh(entry)
    return entry
