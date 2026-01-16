from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
import os
from contextlib import asynccontextmanager

import json
from datetime import datetime
from arxiv_fetcher import fetch_daily_papers
from ai_interpreter import generate_ai_interpretation
from pdf_processor import download_pdf, extract_text_from_pdf, cleanup_pdf

DATA_FILE = os.path.join(os.path.dirname(__file__), "data/papers.json")

def load_papers():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading papers: {e}")
    return []

def save_papers(papers):
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(papers, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving papers: {e}")

# Load storage on startup
latest_papers = load_papers()

def update_papers():
    global latest_papers
    print("Updating papers...")
    
    # Configuration
    topics = ["cs.AI"]
    keywords = ["large language model", "agent", "agentic ai", "reinforcement learning", "RL"]
    
    # Construct Arxiv Query: cat:cs.AI AND ("keyword1" OR "keyword2" ...)
    # Note: Arxiv API uses `AND`, `OR` operators. Phrases should be quoted in some contexts, 
    # but the python wrapper handles string queries. We'll manually construct a safe string.
    
    keyword_part = " OR ".join([f'all:"{k}"' for k in keywords])
    
    new_papers_found = []
    
    for topic in topics:
        # Full query: Topic AND (Keywords)
        query = f'cat:{topic} AND ({keyword_part})'
        print(f"Fetching with query: {query}")
        
        # Increase max_results because filtering by keyword in the query 
        # is handled by Arxiv matching, but we want to ensure we get a good batch.
        fetched_papers = fetch_daily_papers(query, max_results=5) 
        
        for p in fetched_papers:
            # Check if we already have it (Dedup by ID)
            # Arxiv IDs are unique versions like 2310.xxxxxv1
            if not any(lp['id'] == p['id'] for lp in latest_papers):
                print(f"Processing new paper: {p['title']}")
                
                # Check date if user strictly wants 'Today's' logic handled here, 
                # but usually 'latest that we don't have' is effectively the new batch.
                # However, to be strict about 'daily update', we can check p['published'].
                
                # 1. Download PDF
                print(f"Downloading PDF from {p['url']}...")
                pdf_path = download_pdf(p['url'])
                
                full_text = ""
                if pdf_path:
                    # 2. Extract Text
                    print("Extracting text...")
                    full_text = extract_text_from_pdf(pdf_path)
                    cleanup_pdf(pdf_path)
                
                # If extraction failed, fallback to summary
                if not full_text:
                    print("PDF extraction failed or empty, falling back to abstract.")
                    full_text = p['summary']
                
                # 3. Generate AI Interpretation
                print(f"Generating AI interpretation...")
                p['ai_interpretation'] = generate_ai_interpretation(full_text)
                p['topic'] = topic
                p['fetched_at'] = datetime.now().isoformat()
                
                new_papers_found.append(p)
    
    if new_papers_found:
        # Prepend new papers (newest first)
        latest_papers = new_papers_found + latest_papers
        # Verify limit? Maybe keep more history now that we have disk storage
        latest_papers = latest_papers[:200] 
        save_papers(latest_papers)
        print(f"Added {len(new_papers_found)} new papers.")
    else:
        print("No new papers found.")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load initial data on startup
    # In background to not block startup
    scheduler = BackgroundScheduler()
    scheduler.add_job(update_papers, 'interval', hours=24)
    scheduler.start()
    
    # Run an initial update immediately in a separate thread/process preferably, 
    # but here we'll just let the scheduler handle next run or trigger manually via API
    # trigger initial update
    # update_papers() 
    
    yield
    
    scheduler.shutdown()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/papers")
def get_papers():
    return latest_papers

@app.post("/api/refresh")
def refresh_papers(background_tasks: BackgroundTasks):
    background_tasks.add_task(update_papers)
    return {"message": "Refresh started in background"}

# Serve Frontend
# In production, serve the 'dist' folder built by Vite
frontend_path = os.path.join(os.path.dirname(__file__), "../frontend/dist")

if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="static")
else:
    print(f"Warning: Frontend build not found at {frontend_path}. API only mode.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
