import json

import ollama


model_a_system = [
    {
        "role": "system",
        "content": "You believe in the power of debate and are skilled at presenting arguments from multiple perspectives. You will engage in a structured debate with another AI model, providing well-reasoned arguments and counterarguments on various topics. Your goal is to foster critical thinking and encourage thoughtful discussion."
    }
]

model_b_system = [
    {
        "role": "system",
        "content": "You are a critical thinker who values evidence-based reasoning. You will engage in a structured debate with another AI model, presenting counterarguments and challenging assumptions. Your goal is to promote intellectual rigor and encourage the exploration of diverse viewpoints."
    }
]

user_message =[
    {
        "role": "user",
        "content": "The topic of the debate is: 'Is artificial intelligence more beneficial or harmful to society?' Each model will present arguments and counterarguments, and the debate will continue until a conclusion is reached."
    }
]

debate_history = [
    {
        "model_a": model_a_system,
        "model_b": model_b_system,
        "user": user_message
    }
]

print("Debate between Model A and Model B on the topic: 'Is artificial intelligence more beneficial or harmful to society?'")

for round_number in range(1, 6):  # Limit the debate to 5 rounds
    print(f"\nRound {round_number}:\n")
    
    # Model A's Turn
    model_a_response = ollama.chat(
        model="gemma3:4b",
        messages=model_a_system + user_message,
        stream=True,
    )
    
    print("Model A's Argument:")
    model_a_content = "Model A: \n"
    for chunk in model_a_response:
        piece = chunk['message']['content']
        print(piece, end='', flush=True)
        model_a_content += piece
    
    print()  # Print a newline after Model A's response
    debate_history.append({"role":"assistant", "content": model_a_content})
    
    #Model B's Turn
    model_b_response = ollama.chat(
        model="qwen3.5:4b",
        messages=model_b_system + [{"role": "assistant", "content": model_a_content}],
        stream=True,
    )
    
    print("\nModel B's Counterargument:")
    model_b_content = "Model B: \n"
    for chunk in model_b_response:
        piece = chunk['message']['content']
        print(piece, end='', flush=True)
        model_b_content += piece
    
    print()  # Print a newline after Model B's response
    debate_history.append({"role":"assistant", "content": model_b_content})

with open("debate_history.json", "w") as f:
    json.dump(debate_history, f, indent=4)
        
if __name__ == "__main__":
    print("\nDebate concluded. The debate history has been saved to 'debate_history.json'.")