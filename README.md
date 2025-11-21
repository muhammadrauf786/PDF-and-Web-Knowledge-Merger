# Multi-Source Synthesis Agent (PDF and Web Knowledge Merger)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project acts as an AI research assistant. It extracts text from a local PDF document, combines it with mocked web-scraped data from a provided URL, and uses an LLM to synthesize both sources into a unified research brief. The agent highlights agreements and contradictions between the two sources.

## Features
- **PDF Parsing:** Reads local PDF files using `PyPDF2` (truncates if too long to save tokens).
- **Web Content Mocking:** Simulates fetching data from a web URL for synthesis.
- **LLM Synthesis:** Generates a professional brief cross-referencing both sources.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the synthesis agent by providing a PDF path and a URL:
```bash
python src/synthesis_agent.py --pdf sample.pdf --url "https://example.com/research"
```
*(Note: A `create_sample_pdf.py` script is provided to generate a test PDF if you don't have one).*
