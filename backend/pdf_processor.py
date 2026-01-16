import requests
import fitz  # PyMuPDF
import os
import tempfile

def download_pdf(url: str) -> str:
    """
    Downloads arXiv PDF to a temporary file and returns the file path.
    """
    try:
        # Arxiv PDF urls are typically like https://arxiv.org/pdf/2310.00000.pdf
        # Sometimes they redirect or need user-agent
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, stream=True, timeout=30)
        if response.status_code == 200:
            # Create a temp file
            fd, path = tempfile.mkstemp(suffix=".pdf")
            with os.fdopen(fd, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            return path
        else:
            print(f"Failed to download PDF: {url}, status: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error downloading PDF {url}: {e}")
        return None

def extract_text_from_pdf(pdf_path: str, max_pages: int = 20) -> str:
    """
    Extracts text from the PDF. 
    Limits to max_pages to avoid token limits on huge appendices.
    """
    try:
        doc = fitz.open(pdf_path)
        text = ""
        # iterate over pages
        for i, page in enumerate(doc):
            if i >= max_pages:
                break
            text += page.get_text()
        doc.close()
        return text
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return ""
    finally:
        # Clean up is handled by caller (usually) or we can leave it in temp
        pass

def cleanup_pdf(pdf_path: str):
    if pdf_path and os.path.exists(pdf_path):
        os.remove(pdf_path)
