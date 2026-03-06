def task_func(data, n_components=2, random_state=None):
    # Step 1: Perform PCA
    pca = PCA(n_components=n_components, random_state=random_state)
    transformed_data = pca.fit_transform(data)
    
    # Step 2: Visualize the results
    fig, ax = plt.subplots()
    
    if n_components == 1:
        # For 1D data, plot along the X-axis with Y-values set to zero
        ax.scatter(transformed_data, np.zeros_like(transformed_data), alpha=0.7)
        ax.set_xlabel('Principal Component 1')
        ax.set_yticks([])  # Remove y-ticks for 1D plot
    else:
        # For 2D or more, plot the first two components
        ax.scatter(transformed_data[:, 0], transformed_data[:, 1], alpha=0.7)
        ax.set_xlabel('Principal Component 1')
        ax.set_ylabel('Principal Component 2')
    
    ax.set_title('PCA Result')
    
    # Step 3: Return the results
    return {
        "transformed_data": transformed_data,
        "ax": ax
    }

# Example usage
if __name__ == "__main__":
    data = np.random.random((100, 5))
    results = task_func(data, random_state=42)
    plt.show()