
import numpy as np
import tensorflow as tf

# Create small sample data
X = np.random.random((100, 32)).astype("float32")
y = np.random.randint(0, 3, size=(100,))

# Build a simple Keras model
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(32,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(3, activation="softmax")
])

# Compile
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Train
model.fit(X, y, epochs=2, batch_size=16)

# Test prediction
predictions = model.predict(X[:5])

print("Prediction shape:", predictions.shape)
print("TensorFlow test completed successfully!")
