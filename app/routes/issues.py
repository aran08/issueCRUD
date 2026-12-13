import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate, IssueUpdate, IssueOut, IssueStatus, IssuePriority
from app.storage import load_data, save_data

router = APIRouter(prefix="/api/v1/issues", tags=["issues"]) 
# The prefix is used to group related endpoints together, while the tags are used for documentation purposes in Swagger UI.
# tags is for swagger documentation, it helps to group endpoints in the documentation UI.

@router.get("/", response_model=list[IssueOut])
async def get_issues():
    """
    Get all issues.
    """
    issues = load_data()
    return issues

@router.post("/", response_model=IssueOut, status_code = status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """
    Create new Issue.
    """
    issue = load_data()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "status": IssueStatus.open
    }
    issue.append(new_issue)
    save_data(issue)
    return new_issue