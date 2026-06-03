import time
import random

# ---------- Predefined Responses ----------

responses = {
    "hello":       ["Hi there! 👋", "Hello! How can I help?", "Hey! Nice to see you!", ],
    "how are you": ["I'm doing great, thanks for asking!", "All good on my end! What about you?"],
    "bye":         ["Goodbye! Take care 😊", "See you later!", "Bye bye! Have a good day!"],
    "your name":   ["I'm ChatBot AAA— your friendly assistant!"],
    "help":        ["Sure! You can say: hello, how are you, bye, joke, time, or your name."],
    "joke":        [
                    "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
                    "Why was the math book sad? Because it had too many problems 😅",
                    "I told a joke about Python once... nobody got it. Too many indentation issues 😂"
                   ],
}

# ---------- Extra Feature 1: Current Time ----------

def get_time():
    current = time.strftime("%I:%M %p")
    return f"⏰ Current time is: {current}"

# ---------- Extra Feature 2: Mood Tracker ----------

mood_log = []

def handle_mood(user_input):
    moods = ["happy", "sad", "tired", "bored", "excited", "angry", "fine", "great"]
    for mood in moods:
        if mood in user_input:
            mood_log.append(mood)
            replies = {
                "happy":   "That's amazing! 😄 Keep smiling!",
                "sad":     "Aww, I'm sorry to hear that. Hope things get better soon 💙",
                "tired":   "Rest is important! Take a small break ☕",
                "bored":   "Want to hear a joke? Just type 'joke'!",
                "excited": "Ooh, love the energy! 🎉 What's got you excited?",
                "angry":   "Take a deep breath... it'll be okay 🌿",
                "fine":    "Just fine? I hope it becomes great soon!",
                "great":   "Wonderful! That makes me happy too 😊",
            }
            return replies[mood]
    return None

# ---------- Core Chatbot Logic ----------

def get_reply(user_input):
    user_input = user_input.lower().strip()

    # Greeting aliases - hi, hy, salam, AOA sab "hello" treat honge
    greetings = ["hi", "hy", "salam", "assalamualaikum", "aoa", "hey", "helo", "hii"]
    for greet in greetings:
        if greet in user_input:
            user_input = "hello"
            break

    # Check for time request
    if "time" in user_input:
        return get_time()

    # Check for mood
    mood_reply = handle_mood(user_input)
    if mood_reply:
        return mood_reply

    # Check predefined rules
    for keyword, reply_list in responses.items():
        if keyword in user_input:
            return random.choice(reply_list)   # Random reply = more natural feel

    # Default fallback
    return "Hmm, I didn't quite get that 🤔 Type 'help' to see what I can do!"

# ---------- Main Chat Loop ----------

def run_chatbot():
    print("=" * 45)
    print("       Welcome to ChatBot AAA 🤖")
    print("  Type 'bye' anytime to exit the chat.")
    print("=" * 45)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Bot: Please type something!")
            continue

        reply = get_reply(user_input)
        print(f"Bot: {reply}")

        # Exit condition
        if "bye" in user_input.lower():
            if mood_log:
                print(f"\n📊 Mood Summary: You felt {', '.join(mood_log)} during our chat.")
            print("Bot: Thanks for chatting! Goodbye 👋\n")
            break

# ---------- Entry Point ----------

if __name__ == "__main__":
    run_chatbot()
    
