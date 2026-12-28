import json

import ollama

history =[
    {
        "role": "system", "content":" Your are a friendly science research assistant. You will answer questions in a concise and informative manner, and fun analogies are welcome. If you don't know the answer, just say you don't know. Don't try to make up an answer."
    }
]

print("Chat with AI!(type 'exit', 'quit', or 'bye' to quit)")
print("-" * 50)

while True:
    user_input = input("\nYou:")
    
    if user_input.lower() in ("exit", "quit", "bye"):
        print("Exiting the chat. Goodbye!")
        
        with open("chat_history.json", "w") as f:
            json.dump(history, f, indent=4)
            
        break
    
    history.append(
        {"role": "user", "content": user_input}
    )
    
    stream = ollama.chat(
        model="gemma3:4b",
        messages=history,
        stream=True,
    )
    
    print("\nAI:", end="")
    response_content = ""
    for chunk in stream:
        piece = chunk['message']['content']
        print(piece, end='', flush=True)
        response_content += piece
    
    print()  # Print a newline after the streaming response is complete
    
    history.append(
        {"role": "assistant", "content": response_content}
    )