"""Offline lexical chunk retrieval: no embedding downloads or vector service."""
import hashlib
import re
from pathlib import Path
from .privacy import redact

ALIASES = {"tuntutan": "claim", "claims": "claim", "perubatan": "medical",
           "resit": "receipt", "data": "data", "hantar": "send", "boleh": "can",
           "approved": "approve", "approval": "approve", "receipts": "receipt"}


def tokens(text):
    return {ALIASES.get(t, t) for t in re.findall(r"[a-z]+", text.lower()) if len(t) > 2}


class Retriever:
    def __init__(self, folder):
        self.chunks = []
        for path in sorted(Path(folder).glob("*.md")):
            text, _ = redact(path.read_text())
            for index, chunk in enumerate(text.split("\n\n"), 1):
                if len(chunk.strip()) > 40 and not chunk.lstrip().startswith("#"):
                    self.chunks.append({"id": f"{path.stem}#{index}", "text": chunk,
                        "sha256": hashlib.sha256(chunk.encode()).hexdigest()})
        if not self.chunks:
            raise ValueError("No policy chunks found")

    def search(self, query, limit=3):
        ranked = sorted(self.chunks,
                        key=lambda c: len(tokens(query) & tokens(c["text"])), reverse=True)
        return [c for c in ranked if tokens(query) & tokens(c["text"])][:limit]
