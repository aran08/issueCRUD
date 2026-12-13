from fastapi import FastAPI
from app.routes.issues import router as issues_router  # Import the router from the issues module


app = FastAPI()

app.include_router(issues_router) # Include the issues router in the main FastAPI application. This allows the endpoints defined in the issues module to be accessible under the specified prefix ("/api/v1/issues").