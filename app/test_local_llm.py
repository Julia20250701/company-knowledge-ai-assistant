from ollama import chat

response = chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Explain Retrieval-Augmented Generation in 3 short bullet points."
        }
    ],
)

print(response["message"]["content"])
