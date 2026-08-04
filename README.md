# Project 1: Rule-Based AI Chatbot

## Goal
Create a simple rule-based chatbot that responds to predefined user inputs.

## Key Requirements
- Handle greetings and exit commands
- Use if-else logic for responses
- Run in a continuous loop

## Key Skills
Control flow, decision-making logic, basic AI concepts

## How It Works
This chatbot uses `if-elif-else` logic to match the user's input against a
set of predefined phrases and respond accordingly. It runs inside a
`while True` loop, so the conversation continues indefinitely until the
user types an exit command such as `bye`, `exit`, `quit`, `later`, or
`good bye`.

The chatbot can currently respond to:
- **Greetings** — hi, hello, hey, yo, good morning, good evening
- **Small talk** — "how are you", "what's your name", "what can you do"
- **Gratitude** — any message containing "thank"
- **Help requests** — any message containing "help"
- **Empty input** — reminds the user to type something
- **Exit commands** — bye, exit, quit, later, good bye, goodbye, see you
- **Unrecognized input** — falls back to a generic "I don't understand" reply

This is a classic example of a **rule-based system**, one of the earliest
forms of conversational AI (similar in spirit to ELIZA from the 1960s).
Unlike modern machine-learning-based chatbots, it doesn't "understand"
language — it simply matches patterns in the input text to decide on a
fixed response.

## Example Interaction
```
Chatbot: Hi! I'm a simple chatbot. Type 'bye' or 'exit' to quit.
You: hello
Chatbot: Hello there! How can I help you today?
You: what's your name?
Chatbot: I'm a simple rule-based chatbot, nice to meet you!
You: thanks
Chatbot: You're welcome!
You: bye
Chatbot: Goodbye! Have a great day!
```

## How to Run
1. Make sure Python 3 is installed on your system.
2. Clone this repository or download `chatbot.py`.
3. Run it from the terminal:
   ```
   python chatbot.py
   ```
   (On some systems, use `python3 chatbot.py` instead.)

## Possible Extensions
- Remember the user's name across the conversation
- Add more varied responses using randomness
- Use regex for more flexible input matching
- Add a simple menu of supported commands on startup
