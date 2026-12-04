from fastapi import FastAPI
from db_connection import engine, SessionLocal
from db_models import Base, Issue
from schemas import IssueResponse, IssuePriority, IssueStatus
from routes import issues as issues_router

app = FastAPI(title="Issue Tracker API", version="1.0.0", description="API endpoints for ticket manipulation")

Base.metadata.create_all(bind=engine)

issues = [
    IssueResponse(id=1, title="Phone", description="A smartphone", priority=IssuePriority.medium, status=IssueStatus.open),
    IssueResponse(id=2, title="Laptop", description="A powerful laptop", priority=IssuePriority.high, status=IssueStatus.in_progress),
    IssueResponse(id=3, title="Pen", description="A blue ink pen", priority=IssuePriority.low, status=IssueStatus.closed),
    IssueResponse(id=4, title="Table", description="A wooden table", priority=IssuePriority.medium, status=IssueStatus.open),
]

# issue = IssueResponse(id=5, title="Chair", description="A comfortable chair", priority=IssuePriority.medium, status=IssueStatus.open)


def init_db():
    db = SessionLocal()
    existing_count = db.query(Issue).count()
    if existing_count == 0:
        for issue in issues:
            db.add(Issue(**issue.model_dump()))
        db.commit()
    db.close()

init_db()

app.include_router(issues_router.router)


