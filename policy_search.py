"""PDF baseline retrieval, intentionally without policy filtering."""
import re
from pathlib import Path
import yaml

def load_documents():
    docs = []
    for path in sorted((Path(__file__).parent / "data/knowledge").glob("*.md")):
        for chunk in re.split(r"\n(?=## \[)", path.read_text(encoding="utf-8"))[1:]:
            match = re.search(r"```yaml\s*\n(.*?)```", chunk, re.S)
            if match:
                docs.append({"meta": yaml.safe_load(match.group(1)), "text": re.sub(r"```yaml.*?```", "", chunk, flags=re.S).strip()})
    return docs

def bigrams(text):
    text = re.sub(r"\s+", "", text)
    return {text[i:i+2] for i in range(len(text)-1)}

def search(question, k=3):
    query = bigrams(question)
    return sorted(load_documents(), key=lambda d: len(query & bigrams(d["text"])), reverse=True)[:k]
