from ollama import chat


class OllamaClient:
    MODEL = "qwen3:8b"

    def generate(self, prompt: str):

        print("Sending request to Ollama...")

        response = chat(
            model="qwen3:8b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        print("Received response from Ollama")

        return response.message.content