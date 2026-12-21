import truststore

truststore.inject_into_ssl()

import json
import re
from pathlib import Path

from docling.document_converter import DocumentConverter
from docling.chunking import HybridChunker

URLS = [
    "https://arxiv.org/pdf/2408.09869",
    "https://en.wikipedia.org/wiki/Retrieval-augmented_generation",
    "https://docling-project.github.io/docling/getting_started/quickstart/",
]
LOCAL = {URLS[0]: "input/paper.pdf"}  # downloaded with curl
SKIP = {"references", "contents", "external links", "see also"} #refrences, contents hoy to chhodo


def clean_text(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def ingest(urls):
    converter = DocumentConverter()
    chunker = HybridChunker()
    all_chunks = []
    for url in urls:
        source = LOCAL.get(url, url)
        print(f"Processing: {url} (reading: {source})")
        try:
            doc = converter.convert(source).document
            for i, chunk in enumerate(chunker.chunk(dl_doc=doc)):
                headings = [h.lower() for h in (chunk.meta.headings or [])]
                if SKIP.intersection(headings):
                    continue
                text = clean_text(chunk.text)
                if text:
                    all_chunks.append(
                        {
                            "id": str(len(all_chunks)),
                            "source": url,
                            "chunk_index": i,
                            "text": text,
                        }
                    )
        except Exception as e:
            print(f"Failed on {url}: {e}")
    return all_chunks


if __name__ == "__main__":
    chunks = ingest(URLS)
    Path("output").mkdir(exist_ok=True)
    with open("output/chunks.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)
    done = len({c["source"] for c in chunks})
    print(f"Saved {len(chunks)} chunks from {done} of {len(URLS)} URLs")
