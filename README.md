# ResearchLens AI

A Python project for extracting and structuring information from academic papers, with an emphasis on source traceability and evaluation. The current version implements PDF-to-JSON extraction; AI-assisted analysis is planned.

## Problem Statement

Literature reviews involve extracting research questions, methods, findings and limitations from multiple publications. A structured representation of each paper can support comparison and verification, provided that extracted information can be traced back to the source.

## Research Questions

- How can academic PDFs be converted into machine-readable data while preserving page references?
- How accurately can an LLM identify research questions, methods, findings and limitations? (Planned)
- How can extracted claims be linked to supporting passages and evaluated against the source? (Planned)

## Methodology

The current pipeline:

1. Opens a PDF using PyMuPDF.
2. Iterates through its pages and extracts text.
3. Records each PDF page number, character count and extracted text.
4. Writes the document and page-level records to JSON.

```text
PDF -> page-level text extraction -> structured JSON
```

Page numbers represent positions in the PDF, starting at 1, rather than necessarily the printed page labels.

## Preliminary Results

The initial extraction was tested on one 32-page academic paper.

| Metric | Result |
| --- | ---: |
| PDF pages | 32 |
| Extracted page records | 32 |
| Extracted characters | 162,042 |
| Empty or whitespace-only pages | 0 |
| Character-count mismatches | 0 |
| Sequential page numbering | Pass |

These checks were performed on the resulting JSON. They establish structural consistency for this sample, not the accuracy or completeness of the extracted text. No LLM evaluation has been conducted.

## Reproducing the Extraction

Requirements: Python 3.13 and internet access to obtain the sample paper and install dependencies.

```bash
git clone https://github.com/tunca90/researchlens-ai.git
cd researchlens-ai

python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

mkdir -p data/papers data/processed
curl -fL https://arxiv.org/pdf/2305.04388v2 -o data/papers/sample.pdf

python pdf_reader.py
```

The script writes `data/processed/sample.json`. The output contains `source`, `total_pages` and a list of page records with `page_number`, `character_count` and `text`. Input PDFs and generated text are excluded from version control.

## Limitations

- Only one paper has been tested. The results cannot be generalized to all PDF layouts.
- Nonempty text is not evidence that reading order, tables, equations or references were extracted correctly.
- Scanned PDFs requiring OCR are not supported.
- The script currently uses a fixed input filename and output path.
- Section detection, semantic analysis, claim verification and AI-generated summaries are not implemented.

## Development Roadmap

| Stage | Status |
| --- | --- |
| PDF extraction and structured export | Implemented |
| Text preprocessing and section detection | Planned |
| LLM-based research information extraction | Planned |
| Source-grounded question answering and retrieval | Planned |
| Evaluation against manually annotated examples | Planned |
| Paper comparison and user interface | Planned |

## Sample Paper

Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.* NeurIPS 2023. [arXiv:2305.04388v2](https://arxiv.org/abs/2305.04388v2).

## Technologies

Python 3.13, PyMuPDF, JSON, Git and GitHub.
