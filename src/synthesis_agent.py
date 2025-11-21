import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

def extract_pdf_text(pdf_path: str, max_chars: int = 4000) -> str:
    """Extracts text from a local PDF file."""
    if not os.path.exists(pdf_path):
        return f"[Error: PDF file {pdf_path} not found. Ensure it exists.]"
        
    if not PyPDF2:
        return "[Error: PyPDF2 not installed. Mocking PDF content: 'AI will replace 40% of jobs by 2030, according to this report.']"

    try:
        text = ""
        with open(pdf_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() + "\n"
                if len(text) > max_chars:
                    break
        return text[:max_chars]
    except Exception as e:
        return f"[Error extracting PDF: {e}]"

def mock_web_scrape(url: str) -> str:
    """Simulates fetching content from a web URL."""
    print(f"[*] Mocking web request to: {url}")
    # Hardcoded mock content for demonstration
    return "Recent blog post states that AI will create more jobs than it destroys by 2030, completely contradicting earlier panic."

def synthesize_sources(pdf_text: str, web_text: str) -> str:
    """Uses LLM to synthesize both sources into a unified research brief."""
    if not openai:
        return "OpenAI not installed. Mock Synthesis: The sources disagree on AI's impact on jobs."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Mock Synthesis: The sources disagree on AI's impact on jobs."

    openai.api_key = api_key
    
    sys_prompt = "You are a senior research analyst. You will be provided with information from a PDF report and a web article. Write a cohesive research brief summarizing both, explicitly highlighting areas of agreement and contradiction."
    user_prompt = f"--- PDF Source ---\n{pdf_text}\n\n--- Web Source ---\n{web_text}\n\nProvide the research brief:"
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=600
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Multi-Source Synthesis Agent")
    parser.add_argument("--pdf", type=str, required=True, help="Path to the PDF file")
    parser.add_argument("--url", type=str, required=True, help="URL of the web article")
    args = parser.parse_args()

    print(f"[*] Extracting text from PDF: {args.pdf}")
    pdf_text = extract_pdf_text(args.pdf)
    
    print(f"[*] Fetching web content from: {args.url}")
    web_text = mock_web_scrape(args.url)
    
    print("[*] Agent is synthesizing both sources...\n")
    brief = synthesize_sources(pdf_text, web_text)
    
    print("==================================================")
    print("             UNIFIED RESEARCH BRIEF")
    print("==================================================")
    print(brief)

if __name__ == "__main__":
    main()
