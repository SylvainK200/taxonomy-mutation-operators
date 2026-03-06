import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_recall_curve
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD
import matplotlib.pyplot as plt

def task_func(X, Y):
    # Split the data into training and test sets
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.3, random_state=42)
    
    # Determine the input dimension
    input_dim = X.shape[1]
    
    # Construct the Keras Sequential model
    model = Sequential([
        Dense(10, input_dim=input_dim, activation='sigmoid'),  # Hidden layer with 10 units
        Dense(1, activation='sigmoid')  # Output layer
    ])
    
    # Compile the model
    model.compile(optimizer=SGD(), loss='binary_crossentropy', metrics=['accuracy'])
    
    # Fit the model to the training data
    model.fit(X_train, Y_train, epochs=100, verbose=0)  # Non-verbose mode
    
    # Predict probabilities on the test set
    Y_pred_prob = model.predict(X_test).ravel()
    
    # Calculate precision-recall curve
    precision, recall, _ = precision_recall_curve(Y_test, Y_pred_prob)
    
    # Plot the Precision-Recall curve
    fig, ax = plt.subplots()
    ax.plot(recall, precision, marker='.')
    ax.set_xlabel('Recall')
    ax.set_ylabel('Precision')
    ax.set_title('Precision-Recall Curve')
    
    # Return the trained model and the Axes object
    return model, ax

# Example usage:
# X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
# Y = np.array([[0], [1], [1], [0]])
# model, ax = task_func(X, Y)