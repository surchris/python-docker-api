from fastapi import FastAPI

app = FastAPI(
    title="Python Docker API",
    description="My first containerized Python application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to my Python Docker API!",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/about")
def about():
    return {
        "project": "Python Docker API",
        "technology": ["Python", "FastAPI", "Docker"]
    }
