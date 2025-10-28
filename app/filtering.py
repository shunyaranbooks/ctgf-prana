import numpy as np

class SimpleFilter:
    """
    Minimal linear Kalman-style filter over concatenated weight vector.
    We keep it intentionally simple and transparent.
    """
    def __init__(self, n, q=1e-4, r=1e-2):
        self.n = n
        self.x = np.zeros(n)      # state
        self.P = np.eye(n)*1e-1   # covariance
        self.Q = np.eye(n)*q      # process noise
        self.R = np.eye(n)*r      # measurement noise
        self.F = np.eye(n)        # state transition
        self.H = np.eye(n)        # observation

    def predict(self):
        self.x = self.F @ self.x
        self.P = self.F @ self.P @ self.F.T + self.Q
        return self.x

    def update(self, z):
        y = z - (self.H @ self.x)
        S = self.H @ self.P @ self.H.T + self.R
        K = self.P @ self.H.T @ np.linalg.pinv(S)
        self.x = self.x + K @ y
        self.P = (np.eye(self.n) - K @ self.H) @ self.P
        return self.x
