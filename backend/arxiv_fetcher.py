import arxiv
from datetime import datetime, timedelta

def fetch_daily_papers(query: str, max_results: int = 5):
    """
    Fetches the latest papers from Arxiv for a specific query string.
    """
    client = arxiv.Client()
    
    # Construct a search query. 
    # query param is passed directly to allow complex filtering (topic + keywords)
    
    search = arxiv.Search(
        query = query,
        max_results = max_results,
        sort_by = arxiv.SortCriterion.SubmittedDate,
        sort_order = arxiv.SortOrder.Descending
    )

    results = []
    for r in client.results(search):
        # Basic filtering to ensure it's recent enough if needed, 
        # but SortOrder.Descending ensures we get the newest.
        paper = {
            "id": r.entry_id,
            "title": r.title,
            "published": r.published.strftime("%Y-%m-%d"),
            "summary": r.summary,
            "authors": [a.name for a in r.authors],
            "url": r.pdf_url
        }
        results.append(paper)
    
    return results
