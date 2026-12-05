
import json
import os
import numpy as np
import tensorflow as tf

from model import create_model


# Load dataset
with open("src/intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# Prepare training data
patterns = []
labels = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        labels.append(intent["tag"])


# Create numerical labels
tags = sorted(set(labels))

tag_to_id = {
    tag: index
    for index, tag in enumerate(tags)
}

numeric_labels = np.array([
    tag_to_id[label]
    for label in labels
])


# Create text vectorizer
vectorizer = tf.keras.layers.TextVectorization(
    max_tokens=1000,
    output_mode="int",
    output_sequence_length=20
)

vectorizer.adapt(np.array(patterns))


# Create neural network
model = create_model(
    vectorizer,
    len(tags)
)


# Train
model.fit(
    tf.constant(patterns, dtype=tf.string),
    numeric_labels,
    epochs=150,
    verbose=1
)

# Save model
os.makedirs("src/models", exist_ok=True)

model.save("src/models/pychat.keras")

print("Training complete!")
print("Model saved successfully.")
