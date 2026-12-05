import tensorflow as tf


def create_model(vectorizer, num_classes):
    vocabulary_size = len(vectorizer.get_vocabulary())

    model = tf.keras.Sequential([
        tf.keras.Input(shape=(), dtype=tf.string),

        vectorizer,

        tf.keras.layers.Embedding(
            input_dim=vocabulary_size,
            output_dim=16,
            mask_zero=True
        ),

        tf.keras.layers.GlobalAveragePooling1D(),

        tf.keras.layers.Dense(16, activation="relu"),

        tf.keras.layers.Dense(
            num_classes,
            activation="softmax"
        )
    ])

    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model
