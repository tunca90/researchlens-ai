
# ResearchLens AI

A Python-based application for structured academic paper analysis.

## Problem Statement

Academic literature reviews require researchers to extract, organize, and verify information across multiple publications.

## Research Questions

- How can academic papers be converted into structured, machine-readable data?
- How accurately can AI systems extract research findings?
- How can extracted information remain traceable to its original source?

## Methodology

The current implementation uses PyMuPDF to extract text from academic PDFs and stores page-level data in JSON format.

## Preliminary Results

The initial extraction pipeline processed a 32-page academic paper, extracting 162,042 characters with no empty text pages.

## Limitations

The current version does not yet support section detection, OCR, semantic analysis, or AI-generated research summaries.

## Sample Paper

Turpin et al. (2023). Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.

https://arxiv.org/abs/2305.04388

## Technologies

- Python 3.13
- PyMuPDF
- JSON
- Git and GitHub

## Project Status

Early development. PDF text extraction and structured data export implemented.
