import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from matcher import FAQMatcher
from llm_engine import generate_answer

# Initialize the NLP matcher
matcher = FAQMatcher()

# Create FastAPI app
app = FastAPI(title="CloudSync Pro FAQ API")

# Mount static files directory
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

class QueryRequest(BaseModel):
    query: str

@app.get("/")
async def root():
    """Serve the main HTML interface."""
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))

@app.get("/api/faqs")
async def get_faqs():
    """Return all FAQs grouped by category for the sidebar."""
    faqs = matcher.get_all_faqs()
    categories = matcher.get_categories()
    
    # Group by category
    grouped = {}
    for cat in categories:
        grouped[cat] = [f for f in faqs if f["category"] == cat]
        
    return {
        "categories": categories,
        "grouped": grouped,
        "total": len(faqs)
    }

@app.post("/api/chat")
async def chat(request: QueryRequest):
    """Process a chat query and return the match result or an AI generated response."""
    result = matcher.match(request.query)
    
    is_ai_generated = False
    ai_answer = ""
    
    if not result.is_confident:
        ai_answer = generate_answer(request.query)
        is_ai_generated = True
    
    return {
        "is_confident": result.is_confident,
        "best_score": result.best_score,
        "confidence_pct": result.confidence_pct,
        "best_faq": result.best_faq,
        "fallback_message": result.fallback_message,
        "suggestions": result.suggestions,
        "is_ai_generated": is_ai_generated,
        "ai_answer": ai_answer
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
