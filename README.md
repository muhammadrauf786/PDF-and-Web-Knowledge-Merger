# PDF and Web Knowledge Merger: Multi-Source Synthesis in Python

A small Python command line experiment that extracts text from a local PDF, pairs it with web article text, and asks a language model for one research brief highlighting agreement and contradiction.

Full write-up: https://muhammadrauf.com/pdf-web-knowledge-merger-python/

## Scope, read first

The web half is a hardcoded mock. Any URL returns the same sentence, nothing is fetched, and the URL is not validated. Without the PDF library, a mock claim is returned as PDF content. Without the model package or API key, a mock synthesis prints under a unified research brief banner with exit zero, even when the PDF file is missing. PDF text is truncated to the first 4000 characters with no warning. Extraction errors are returned as ordinary text and can enter the synthesis prompt as source content. Live brief quality was not verified in the 2026-12-27 check because the model package and PDF library were unavailable.

## Features

- PDF page text extraction with PyPDF2, capped at 4000 characters
- Clearly named mock web scrape function for orchestration rehearsal
- One model call asking for agreement and contradiction in a research brief
- Command line interface with required PDF path and URL arguments

## Installation

```bash
git clone https://github.com/muhammadrauf786/PDF-and-Web-Knowledge-Merger.git
cd PDF-and-Web-Knowledge-Merger
pip install -r requirements.txt
python src/synthesis_agent.py --pdf sample.pdf --url "https://example.com/research"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer. Bring your own PDF, no sample generator is included.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found mock brief with exit zero for a missing PDF, the same hardcoded web sentence for a nonsense URL, empty inputs accepted, and a page with no extractable text turning whole extraction into an error sentence.

## Limitations

- Web source is hardcoded mock text, no fetching, extraction, date, or validation
- Mock PDF claim and mock synthesis with success banner and exit zero
- PDF truncated to first 4000 characters, no chunking, page numbers, or coverage report
- Errors returned as source text, empty inputs accepted
- No citations, evidence quotes, provenance, or gaps section requested
- Source texts pasted into the prompt without data delimiters
- Hardcoded dated model, 600 token cap, unpinned dependencies, no timeout or retry
- One import test only

## Contributing

See CONTRIBUTING.md. Fetching, extraction, and failure behaviour changes need tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
