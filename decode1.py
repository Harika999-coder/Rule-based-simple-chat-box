def chatbot():
    print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' or 'exit' to quit.")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        # Exit commands
        if user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
        
        # Greetings
        elif user_input in ["hi", "hello", "hey"]:
            print("Chatbot: Hello there! How can I help you today?")
        
        elif user_input in ["how are you", "how are you?"]:
            print("Chatbot: I'm just a program, but I'm doing great! How about you?")
        
        elif "your name" in user_input:
            print("Chatbot: I'm a simple rule-based chatbot, nice to meet you!")
        
        elif "help" in user_input:
            print("Chatbot: I can respond to greetings, questions about myself, and say goodbye. Try 'hi', 'how are you', or 'bye'.")
        
        elif "thank" in user_input:
            print("Chatbot: You're welcome!")
        
        # Fallback for unrecognized input
        else:
            print("Chatbot: Sorry, I don't understand that. Can you rephrase?")

if __name__ == "__main__":
    chatbot()