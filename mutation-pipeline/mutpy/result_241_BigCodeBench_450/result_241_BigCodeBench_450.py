from scipy.spatial.distance import cdist
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt

def task_func(n_samples=200, centers=4, plot_path=None, random_seed=None):
    # Generate synthetic dataset
    X, labels = make_blobs(n_samples=n_samples, centers=centers, random_state=random_seed)
    
    # Calculate Euclidean distances between each pair of samples
    distances = cdist(X, X, metric='euclidean')
    
    # Plot the dataset
    fig, ax = plt.subplots()
    scatter = ax.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', marker='o')
    ax.set_xlabel('Feature 1')
    ax.set_ylabel('Feature 2')
    ax.set_title('2D Synthetic Dataset')
    plt.colorbar(scatter, ax=ax, label='Cluster Label')
    
    # Save or return the plot
    if plot_path:
        plt.savefig(plot_path)
        plt.close(fig)
        return distances, None
    else:
        return distances, ax

# Example usage
if __name__ == "__main__":
    distances, plot = task_func(random_seed=42)
    print(distances.shape)
    plt.show()