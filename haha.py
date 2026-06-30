import ollama

response = ollama.chat(
    model="gemma3:4b",
    messages=[
        {
            "role": "user",
            "content": "Suggest me some good horror movies to watch."
        }
    ]
)

print(response['message']['content'])
