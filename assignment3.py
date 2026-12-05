import numpy as np

from kmeans import KMeans


def run():
    sigma_1 = ((1, 0), (0, 1))
    sigma_2 = ((10, 0), (0, 1))
    X_1 = np.random.multivariate_normal((2, 2), sigma_1, size=200)
    X_2 = np.random.multivariate_normal((8, 3), sigma_1, size=200)
    X_3 = np.random.multivariate_normal((3, 6), sigma_2, size=200)
    X = np.concatenate([X_1, X_2, X_3], axis=0)

    model = KMeans(n_clusters=3)
    centroids, _ = model.fit(X)
    return centroids


if __name__ == "__main__":
    print(run())
