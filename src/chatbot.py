from memory import Memory

import json
import random
import numpy as np
import tensorflow as tf


class PyChat:

    def __init__(self):
        self.model = tf.keras.models.load_model(
            "src/models/pychat.keras"
        )

        with open("src/intents.json", "r", encoding="utf-8") as file:
            self.data = json.load(file)

        self.tags = sorted({
            intent["tag"]
            for intent in self.data["intents"]
        })

        self.memory = Memory()

    def get_response(self, message):

        memory_response = self.recall_memory(message)

        if memory_response:
            return memory_response

        prediction = self.model.predict(
            tf.constant([message], dtype=tf.string),
            verbose=0
        )[0]

        predicted_id = int(np.argmax(prediction))
        confidence = float(prediction[predicted_id])

        predicted_tag = self.tags[predicted_id]

        print(f"[DEBUG] Intent: {predicted_tag}")
        print(f"[DEBUG] Confidence: {confidence:.2%}")

        if confidence < 0.50:
            return "I don't understand that yet."

        for intent in self.data["intents"]:
            if intent["tag"] == predicted_tag:
                return random.choice(intent["responses"])

        return "I don't understand."


    def recall_memory(self, message):

        message = message.lower().strip()

        questions = {
            "what is my name": "name",
            "what's my name": "name",
            "where do i live": "location",
            "what is my favorite programming language": "favorite programming language",
            "what's my favorite programming language": "favorite programming language"
        }

        for question, key in questions.items():
            if question in message:
                value = self.memory.recall(key)

                if value:
                    return f"You told me that {key} is {value}."

                return f"I don't remember your {key} yet."

        return None

