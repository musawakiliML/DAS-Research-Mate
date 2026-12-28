import ollama

stream_response = ollama.chat(
    
    model="gemma3:4b",
    messages=[
        
        {"role": "system", "content":" Your are a friendly science research assistant. You will answer questions in a concise and informative manner, and fun analogies are welcome. If you don't know the answer, just say you don't know. Don't try to make up an answer."},
        
        {"role": "user", "content": "How can I use ChatGPT to help me with my research?"},
    ],
    stream=True,
)

for chunk in stream_response:
    print(chunk['message']['content'], end='', flush=True)

print()  # Print a newline after the streaming response is complete

