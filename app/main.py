from datetime import date
from pathlib import Path

from fastapi import FastAPI, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import JobApplication

BASE_DIR = Path(__file__).resolve().parent
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Application Tracker", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

VALID_STATUSES = ["Applied", "Interview", "Offer", "Rejected"]

@app.get("/")
def dashboard(request: Request, db: Session = Depends(get_db)):
    applications = db.query(JobApplication).order_by(
        JobApplication.applied_on.desc()
    ).all()
    counts = {
        status: db.query(JobApplication).filter(
            JobApplication.status == status
        ).count()
        for status in VALID_STATUSES
    }
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "applications": applications,
            "counts": counts,
            "statuses": VALID_STATUSES,
            "today": date.today().isoformat(),
        },
    )

@app.post("/applications")
def create_application(
    company: str = Form(...),
    role: str = Form(...),
    applied_on: date = Form(...),
    status: str = Form("Applied"),
    notes: str = Form(""),
    db: Session = Depends(get_db),
):
    if status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid application status")
    application = JobApplication(
        company=company.strip(), role=role.strip(), applied_on=applied_on,
        status=status, notes=notes.strip()
    )
    db.add(application)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.post("/applications/{application_id}/status")
def update_status(
    application_id: int, status: str = Form(...), db: Session = Depends(get_db)
):
    if status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid application status")
    application = db.query(JobApplication).filter(
        JobApplication.id == application_id
    ).first()
    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    application.status = status
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.post("/applications/{application_id}/delete")
def delete_application(application_id: int, db: Session = Depends(get_db)):
    application = db.query(JobApplication).filter(
        JobApplication.id == application_id
    ).first()
    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(application)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/api/applications")
def list_applications(db: Session = Depends(get_db)):
    # JSON API endpoint for application records
    return db.query(JobApplication).order_by(
        JobApplication.applied_on.desc()
    ).all()
