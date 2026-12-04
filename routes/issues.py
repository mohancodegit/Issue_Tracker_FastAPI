from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db_connection import get_db
from db_models import Issue
from schemas import IssueCreate, IssueResponse, CreateResponse, DeleteResponse

router = APIRouter(prefix="/api/v1/issues", tags=["Issues"])

@router.get("/", response_model=list[IssueResponse])
def get_all_issues(db: Session = Depends(get_db)):
    issues = db.query(Issue).all()
    return issues

@router.get("/{issue_id}", response_model=IssueResponse)
def get_issue_by_id(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if issue is None:
        raise HTTPException(status_code=404, detail="Issue not found")
    return issue

@router.post("/", response_model=CreateResponse)
def create_issue(issue: IssueCreate, db:Session=Depends(get_db)):
    db.add(Issue(**issue.model_dump(exclude={"id"})))
    db.commit()
    
    return {"message": "issue added sucessfully", "issue": issue}

@router.put("/{issue_id}", response_model=CreateResponse)
def update_issue(issue_id: int, issue: IssueCreate, db: Session = Depends(get_db)):
    db_issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="issue not found")
    db_issue.title = issue.title
    db_issue.description = issue.description
    db_issue.priority = issue.priority
    db.commit()
    db.refresh(db_issue)
    return {"message": "Issue updated successfully", "issue": db_issue}

@router.delete("/{issue_id}", response_model=DeleteResponse)
def remove_issue(issue_id: int, db: Session = Depends(get_db)):
    db_issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not db_issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    db.delete(db_issue)
    db.commit()
    return {"message": "Issue has been deleted successfully"}
