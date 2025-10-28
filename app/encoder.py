import numpy as np
from sklearn.decomposition import PCA

# Very simple bag-of-words + PCA encoder for prototype clarity
class SimpleEncoder:
    def __init__(self, dim: int = 4):
        self.dim = dim
        self.vocab = {}
        self.pca = None

    def _vectorize_texts(self, texts):
        # Build/update a simple vocabulary
        for t in texts:
            for tok in t.lower().split():
                if tok not in self.vocab:
                    self.vocab[tok] = len(self.vocab)
        V = len(self.vocab)
        vec = np.zeros(V, dtype=float)
        for t in texts:
            for tok in t.lower().split():
                vec[self.vocab[tok]] += 1.0
        return vec

    def encode(self, entry_batch):
        # Concatenate all text-like fields into a corpus
        texts = []
        for e in entry_batch:
            for key in ["feel","admire","jealous","ignore","fascinations","disappointments","values","micro_acts"]:
                if key in e and isinstance(e[key], list):
                    texts.extend([str(x) for x in e[key]])
        if not texts:
            texts = ["neutral baseline"]
        x = self._vectorize_texts(texts).reshape(1,-1)
        if self.pca is None:
            self.pca = PCA(n_components=min(self.dim, x.shape[1]))
            X = np.vstack([x, x + 1e-6])  # tiny jitter to fit PCA initially
            self.pca.fit(X)
        z = self.pca.transform(x)
        # pad if needed
        if z.shape[1] < self.dim:
            z = np.pad(z, ((0,0),(0,self.dim - z.shape[1])))
        return z.flatten()
