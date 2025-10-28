import numpy as np

def rbf(x, c, sigma):
    return np.exp(-np.sum((x - c)**2) / (2*sigma**2))

class Surfaces:
    """
    Construct four scalar fields over a latent space: A, M, E, R using K RBFs each.
    We keep K small for explainability. Coefficients are updated via a simple filter.
    """
    def __init__(self, dim=4, K=8, seed=42):
        self.dim = dim
        self.K = K
        self.rng = np.random.default_rng(seed)
        self.sigma = 1.5
        # centers per surface
        self.C_A = self.rng.normal(0, 1.0, size=(K, dim))
        self.C_M = self.rng.normal(0, 1.0, size=(K, dim))
        self.C_E = self.rng.normal(0, 1.0, size=(K, dim))
        self.C_R = self.rng.normal(0, 1.0, size=(K, dim))
        # weights per surface
        self.w_A = self.rng.normal(0, 0.2, size=K)
        self.w_M = self.rng.normal(0, 0.2, size=K)
        self.w_E = self.rng.normal(0, 0.2, size=K)
        self.w_R = self.rng.normal(0, 0.2, size=K)

    def _phi(self, z, C):
        return np.array([rbf(z, c, self.sigma) for c in C])

    def eval_surface(self, z, surface='A'):
        if surface == 'A':
            return float(self._phi(z, self.C_A) @ self.w_A)
        if surface == 'M':
            return float(self._phi(z, self.C_M) @ self.w_M)
        if surface == 'E':
            return float(self._phi(z, self.C_E) @ self.w_E)
        if surface == 'R':
            return float(self._phi(z, self.C_R) @ self.w_R)
        raise ValueError("Unknown surface")

    def grad_surface(self, z, surface='A', eps=1e-4):
        z = z.astype(float)
        g = np.zeros_like(z)
        f0 = self.eval_surface(z, surface)
        for i in range(len(z)):
            zp = z.copy(); zp[i] += eps
            g[i] = (self.eval_surface(zp, surface) - f0) / eps
        return g

    def hess_surface(self, z, surface='A', eps=1e-3):
        H = np.zeros((len(z), len(z)))
        f0 = self.eval_surface(z, surface)
        for i in range(len(z)):
            zp = z.copy(); zm = z.copy()
            zp[i] += eps; zm[i] -= eps
            fp = self.eval_surface(zp, surface)
            fm = self.eval_surface(zm, surface)
            H[i,i] = (fp - 2*f0 + fm) / (eps**2)
        return H

    def attractor_shift(self, z):
        gA = self.grad_surface(z, 'A')
        HA = self.hess_surface(z, 'A')
        H_inv = np.linalg.pinv(HA + np.eye(len(z))*1e-2)
        return - H_inv @ gA

    def meaning_centroid_shift(self, z):
        gM = self.grad_surface(z, 'M')
        return gM / (np.linalg.norm(gM) + 1e-8)

    def torsion(self, z):
        gM = self.grad_surface(z, 'M')
        gA = self.grad_surface(z, 'A')
        gR = self.grad_surface(z, 'R')
        if len(z) >= 3:
            cross = np.linalg.norm(np.cross(gM, gR))
        else:
            cross = np.linalg.norm(gM)*np.linalg.norm(gR)*0.5
        cosang = float(np.dot(gM, gA) / ((np.linalg.norm(gM)+1e-8)*(np.linalg.norm(gA)+1e-8)))
        cosang = np.clip(cosang, -1.0, 1.0)
        lam = 0.5
        return float(cross + lam * np.arccos(cosang))

    def time_update(self, alpha=0.01):
        for w in [self.w_A, self.w_M, self.w_E, self.w_R]:
            w += self.rng.normal(0, alpha, size=w.shape)
