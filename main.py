from fastapi import FastAPI
from app.routes.issues import router as issues_router  # Import the router from the issues module
from app.middleware.timer import timer_middleware  # Import the timer middleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.middleware("http")(timer_middleware)  # Register the timer middleware with the FastAPI application

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"], 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
)  # Register the CORS middleware with the FastAPI application

app.include_router(issues_router) # Include the issues router in the main FastAPI application. This allows the endpoints defined in the issues module to be accessible under the specified prefix ("/api/v1/issues").