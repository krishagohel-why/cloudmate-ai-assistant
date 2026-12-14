from fastapi import FastAPI

app = FastAPI(
    title="CloudMate AI Assistant",
    description="An AI-powered study assistant",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to CloudMate",
        "status": "Running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/documents")
def get_documents():
    return {
        "message": "Document section",
        "documents": []
    }

@app.get("/ask")
def ask_question():
    return {
        "message": "AI question-answering section is ready"
    }

@app.get("/about")
def about():
    return {
        "project": "CloudMate",
        "purpose": "AI-powered PDF study assistant",
        "technology": ["Python", "FastAPI", "AWS"]
    }
