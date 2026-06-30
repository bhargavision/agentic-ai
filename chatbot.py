import ollama
 
print("=" * 45)
print("   Gemma Chatbot")
print("=" * 45)
print("Type your question and press Enter.")
print("Type 'exit' to quit.\n")
 
message_count = 0
 
while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ["exit"]:
        print(f"\nGoodbye! You asked {message_count} questions.")
        break
 
    if not user_input:
        print("Please type something!\n")
        continue
    message_count += 1
 
    print(f"\n[Thinking... message #{message_count}]\n")
 
    response = ollama.chat(
        model='gemma3:4b',
        messages=[
            {
                'role': 'user',
                'content': user_input
            }
        ]
    )
    ai_reply = response['message']['content']
    print("AI:", ai_reply)
    print()
 
 