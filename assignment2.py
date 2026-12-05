import numpy as np

from kmeans import KMeans


def run():
    sigma = ((1, 0), (0, 1))
    X_1 = np.random.multivariate_normal((2, 2), sigma, size=1200)
    X_2 = np.random.multivariate_normal((8, 3), sigma, size=200)
    X_3 = np.random.multivariate_normal((3, 6), sigma, size=1000)
    X = np.concatenate([X_1, X_2, X_3], axis=0)

    model = KMeans(n_clusters=3)
    centroids, _ = model.fit(X)
    return centroids


if __name__ == "__main__":
    print(run())
