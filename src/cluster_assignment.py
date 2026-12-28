"""Assign players from a partial export using the observed dimensions only."""
import numpy as np


def assign_clusters(model, scaled, raw, leagues):
    partial = leagues.eq("Superettan").fillna(False).to_numpy(dtype=bool)
    # Keep provider-wide gaps out of centroid estimation.
    model.fit(scaled[~partial])
    labels = model.predict(scaled)
    distances = np.linalg.norm(scaled - model.cluster_centers_[labels], axis=1)
    coverage = np.ones(len(labels))
    for i in np.flatnonzero(partial):
        mask = raw.iloc[i].notna().to_numpy()
        if not mask.any():
            raise ValueError("No observed metrics for cluster assignment")
        coverage[i] = mask.mean()
        delta = model.cluster_centers_[:, mask] - scaled[i, mask]
        norms = np.linalg.norm(delta, axis=1)
        labels[i] = norms.argmin()
        distances[i] = norms.min() / np.sqrt(coverage[i])
    return labels, distances, coverage
