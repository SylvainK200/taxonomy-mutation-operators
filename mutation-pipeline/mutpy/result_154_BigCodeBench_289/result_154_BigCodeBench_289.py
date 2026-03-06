import numpy as np
import tensorflow as tf
from sklearn.model_selection import KFold
from sklearn.preprocessing import MinMaxScaler

def task_func(X, y, n_splits=5, batch_size=32, epochs=1):
    # Scale the input data
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    # Initialize KFold
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)

    # List to store training history for each fold
    histories = []

    # K-Fold Cross-Validation
    for train_index, val_index in kf.split(X_scaled):
        X_train, X_val = X_scaled[train_index], X_scaled[val_index]
        y_train, y_val = y[train_index], y[val_index]

        # Define the model
        model = tf.keras.Sequential([
            tf.keras.layers.Dense(20, activation='relu', input_shape=(X_train.shape[1],)),
            tf.keras.layers.Dense(1, activation='sigmoid')
        ])

        # Compile the model
        model.compile(optimizer='adam',
                      loss='binary_crossentropy',
                      metrics=['accuracy'])

        # Train the model
        history = model.fit(X_train, y_train,
                            validation_data=(X_val, y_val),
                            epochs=epochs,
                            batch_size=batch_size,
                            verbose=0)

        # Append the history to the list
        histories.append(history)

    return histories

# Example usage
if __name__ == "__main__":
    X = np.random.rand(100, 10)
    y = np.random.randint(0, 2, 100)
    history = task_func(X, y, 5, 32, 1)
    print(isinstance(history, list))  # True
    print(len(history))  # 5
    print(all('loss' in hist.history.keys() for hist in history))  # True