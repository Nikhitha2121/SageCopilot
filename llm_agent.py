
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"

def ask_llm(prompt):
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running. Please start Ollama."

    except requests.exceptions.Timeout:
        return "Error: The model took too long to respond."

    except requests.exceptions.RequestException as error:
        return f"Error connecting to Ollama: {error}"
