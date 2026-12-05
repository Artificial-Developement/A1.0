
import json
import os
import re


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "memory.json")


class Memory:

    def __init__(self):
        self.memories = []

        if os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                self.memories = json.load(file)

    def save(self):
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(
                self.memories,
                file,
                indent=4,
                ensure_ascii=False
            )

    def remember(self, key, value):
        key = key.lower().strip()
        value = value.strip()

        for memory in self.memories:
            if memory["key"] == key:
                memory["value"] = value
                self.save()
                return

        self.memories.append({
            "key": key,
            "value": value
        })

        self.save()

    def recall(self, key):
        key = key.lower().strip()

        for memory in self.memories:
            if memory["key"] == key:
                return memory["value"]

        return None

    def extract(self, message):
        patterns = [
            (
                r"my name is (.+)",
                "name"
            ),
            (
                r"i live in (.+)",
                "location"
            ),
            (
                r"my favorite programming language is (.+)",
                "favorite programming language"
            ),
            (
                r"i like (.+)",
                "likes"
            ),
            (
                r"i dislike (.+)",
                "dislikes"
            ),
            (
                r"i have a pet (.+)",
                "pet"
            )
        ]

        text = message.strip()

        for pattern, key in patterns:
            match = re.fullmatch(pattern, text, re.IGNORECASE)

            if match:
                self.remember(key, match.group(1))
                return key

        return None
