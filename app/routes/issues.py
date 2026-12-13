from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/issues", tags=["issues"]) 
# The prefix is used to group related endpoints together, while the tags are used for documentation purposes in Swagger UI.
# tags is for swagger documentation, it helps to group endpoints in the documentation UI.

@router.get("/")
def get_issues():
    return {"message": "List of issues"}