# Week 2 - Task 2.2: Document Ingestion

Parses 3 URLs (1 PDF, 2 web pages) with Docling, cleans the text,
chunks it with HybridChunker and saves output/chunks.json.

## Run (Windows)
pip install -r requirements.txt
mkdir input -Force
curl.exe -L -f -o input/paper.pdf https://arxiv.org/pdf/2408.09869
python ingest_docs.py

Note: the PDF is downloaded with curl first, because passing its URL
to Docling gave "URL is not allowed" on my machine.

## Result
72 chunks from 3 of 3 URLs

## Chunk format
{"id", "source", "chunk_index", "text"}

Then run: python clean_output.py (removes menus and citation marks)
