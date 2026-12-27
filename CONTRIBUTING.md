# Contributing

Thanks for your interest in PDF and Web Knowledge Merger.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for fetching, extraction, prompt, or failure behaviour changes.
- Missing file, library, or key must fail clearly, never print a mock brief with success exit.
- Add tests with fixture PDFs and fake model replies for empty pages, truncation, and error replies.
- Use synthetic documents only. Never commit confidential PDFs or API keys.
