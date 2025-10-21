import os, glob
from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SimpleKB:
    def __init__(self, kb_dir: str = "data/kb"):
        self.kb_dir = kb_dir
        self.docs, self.paths = self._load()
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.X = self.vectorizer.fit_transform(self.docs) if self.docs else None

    def _load(self):
        docs, paths = [], []
        for p in glob.glob(os.path.join(self.kb_dir, "*.md")):
            try:
                with open(p,"r",encoding="utf-8") as f:
                    txt = f.read()
                docs.append(txt)
                paths.append(p)
            except Exception:
                pass
        return docs, paths

    def search(self, query: str, k: int = 3) -> List[Tuple[str,str,float]]:
        if not self.docs:
            return []
        qv = self.vectorizer.transform([query])
        sims = cosine_similarity(qv, self.X)[0]
        idxs = sims.argsort()[::-1][:k]
        return [(self.paths[i], self.docs[i], float(sims[i])) for i in idxs]
