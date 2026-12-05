# A1.0 Chatbot

A1.0 is an AI-powered chatbot designed to interact with users, remember conversations, and provide intelligent responses based on its trained model.

## Features
- Conversational AI capable of understanding and responding to user inputs.
- Memory system to recall past interactions.
- Customizable intents and responses through a JSON configuration.

## Usage
1. Run the chatbot using the main script:
   ```bash
   python src/main.py
   ```
2. Interact with the chatbot by typing messages.
3. Type `exit` to quit the chatbot.

## Configuration
- Intents and responses are defined in the `src/intents.json` file.
- The chatbot model is stored in `src/models/pychat.keras`.

## Requirements
- Python 3.8 or higher
- TensorFlow
- NumPy