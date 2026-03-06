import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

def task_func(data_matrix, n_components=2):
    # Step 1: Apply PCA
    pca = PCA(n_components=n_components)
    pca_transformed = pca.fit_transform(data_matrix)
    
    # Step 2: Create a DataFrame with the PCA components
    component_columns = [f'Component {i+1}' for i in range(n_components)]
    df = pd.DataFrame(pca_transformed, columns=component_columns)
    
    # Step 3: Calculate the mean of each component for each row
    df['Mean'] = df.mean(axis=1)
    
    # Step 4: Plot the cumulative explained variance
    cumulative_explained_variance = np.cumsum(pca.explained_variance_ratio_)
    fig, ax = plt.subplots()
    ax.plot(range(1, n_components + 1), cumulative_explained_variance, marker='o')
    ax.set_xlabel('Number of Components')
    ax.set_ylabel('Cumulative Explained Variance')
    ax.set_title('Cumulative Explained Variance by PCA Components')
    plt.grid(True)
    
    # Return the DataFrame and the Axes object
    return df, ax

# Example usage:
# import numpy as np
# data = np.array([[6, 8, 1, 3, 4], [-1, 0, 3, 5, 1]])
# df, ax = task_func(data)
# print(df["Mean"])