import os
import openai


API_BASE_URL = ""
API_KEY = ""
MODEL_NAME = ""

def generate_ai_interpretation(paper_text: str):
    """
    Simulates or performs an AI interpretation of the paper content.
    Expects 'paper_text' to be the full text or a substantial part of it, not just abstract.
    """
    # api_key = os.getenv("OPENAI_API_KEY")
    # base_url = os.getenv("OPENAI_BASE_URL")
    
    # if not api_key:
    #     return "AI Interpretation not available (Missing API Key)."

    # Truncate text to avoid exceeding typical model context limits (e.g., 16k tokens)
    # A rough estimate is 1 token ~= 4 chars, so 40,000 chars is ~10k tokens.
    # We'll be conservative.
    truncated_text = paper_text[:40000] 

    try:
        client = openai.OpenAI(
            base_url=API_BASE_URL,
            api_key=API_KEY
        )
        
        # Structured Prompt based on ChatPaper / Scientific Reading needs
        prompt = f"""
        You are an expert academic researcher. Please carefully read the following text from a research paper and provide a structured summary in Chinese.
        
        The text content is:
        {truncated_text}
        
        Please structure your response rigidly as follows:
        
        **1. 研究背景 (Research Background):**
        [Briefly describe the problem domain and why it is important.]

        **2. 过去的方法与不足 (Past Methods & Limits):**
        [What did previous works do? What were their main limitations that this paper addresses?]

        **3. 本文方法 (Proposed Method):**
        [Explain the core methodology or framework proposed in this paper. How does it solve the previous problems?]

        **4. 实验结果 (Experiments & Performance):**
        [Summarize the key experiments and results. Does it achieve SOTA? On which datasets?]

        **5. 核心贡献 (Core Contributions):**
        [List the main contributions of this work.]
        
        Please keep the summary concise but informative. Output in Chinese.
        """
        
        response = client.chat.completions.create(
            model=MODEL_NAME, # Prefer 16k context if possible, or gpt-4o
            messages=[
                {"role": "system", "content": "You are a helpful research assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        # Fallback for models that might not support 16k or other errors
        if "context_length_exceeded" in str(e):
             return "Error: Paper text too long for the current AI model context."
        return f"Error generating interpretation: {str(e)}"
