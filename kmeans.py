import numpy as np


class KMeans:
    def __init__(self, n_clusters=3, max_iter=300, tol=1e-4, random_state=None):
        if not isinstance(n_clusters, (int, np.integer)) or n_clusters < 1:
            raise ValueError("Invalid n_clusters")
        if not isinstance(max_iter, (int, np.integer)) or max_iter < 1:
            raise ValueError("Invalid max_iter")
        if not np.isfinite(tol) or tol < 0:
            raise ValueError("Invalid tol")

        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.tol = tol
        self.random_state = random_state

    def init_centroids(self, X: np.ndarray) -> np.ndarray:
        if len(X) < self.n_clusters:
            raise ValueError("Too few samples")

        rng = np.random.default_rng(self.random_state)
        initial_indices = rng.choice(len(X), size=self.n_clusters, replace=False)
        return X[initial_indices]

    def assign_labels(self, X: np.ndarray) -> np.ndarray:
        differences = X[:, None, :] - self.centroids[None, :, :]
        squared_distances = np.sum(differences ** 2, axis=2)
        return np.argmin(squared_distances, axis=1)

    def has_converged(self, new_centroids: np.ndarray, centroids: np.ndarray) -> bool:
        shifts = np.linalg.norm(new_centroids - centroids, axis=1)
        return bool(shifts.max() <= self.tol)

    def update_centroids(self, X: np.ndarray, labels: np.ndarray) -> np.ndarray:
        centroids = np.empty_like(self.centroids, dtype=float)
        empty_clusters = []
        for k in range(self.n_clusters):
            cluster_points = X[labels == k]
            if len(cluster_points):
                centroids[k] = cluster_points.mean(axis=0)
            else:
                empty_clusters.append(k)

        if empty_clusters:
            residuals = np.sum((X - self.centroids[labels]) ** 2, axis=1)
            farthest = np.argsort(-residuals, kind="stable")[:len(empty_clusters)]
            centroids[empty_clusters] = X[farthest]

        return centroids

    def fit(self, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        X = self._validate_data(X)
        self.centroids = self.init_centroids(X)

        for iteration in range(1, self.max_iter + 1):
            labels = self.assign_labels(X)
            new_centroids = self.update_centroids(X, labels)
            converged = self.has_converged(new_centroids, self.centroids)
            self.centroids = new_centroids
            if converged:
                break

        self.centroids_ = self.centroids
        self.labels_ = self.assign_labels(X)
        self.inertia_ = float(np.sum((X - self.centroids[self.labels_]) ** 2))
        self.n_iter_ = iteration
        return self.centroids, self.labels_

    def predict(self, X):
        if not hasattr(self, "centroids_"):
            raise ValueError("Fit first")
        X = self._validate_data(X)
        if X.shape[1] != self.centroids_.shape[1]:
            raise ValueError("Feature count mismatch")
        return self.assign_labels(X)

    def fit_predict(self, X):
        _, labels = self.fit(X)
        return labels

    @staticmethod
    def _validate_data(X):
        X = np.asarray(X, dtype=float)
        if X.ndim != 2 or X.size == 0 or not np.isfinite(X).all():
            raise ValueError("Invalid X")
        return X
