# 🤖 ChatBot AAA

A simple yet smart **rule-based chatbot** built with pure Python — no AI, no libraries, just logic!


## 📌 About The Project

ChatBot AAA is a **rule-based conversational chatbot** that responds to user input using predefined rules and keyword matching. It was built as a Python internship project to demonstrate core programming concepts like functions, loops, conditionals, and dictionaries.

No machine learning. No internet. Just clean Python logic. 

---

## Features

| Feature | Description |
|---|---|
|  **Smart Greetings** | Understands `hello`, `hi`, `hy`, `salam`, `AOA`, `Assalamualaikum` and more |
|  **Mood Tracker** | Detects user's mood and responds with empathy |
|  **Live Time** | Tells the current time when asked |
|  **Joke Teller** | Shares random programming jokes |
|  **Mood Summary** | Shows a summary of your moods at the end of chat |
|  **Random Replies** | Uses `random.choice()` so replies never feel repetitive |

---

## 🧠 Key Concepts Used

```
1. if / elif / else      → Decision making based on user input
2. Functions             → get_reply(), handle_mood(), get_time(), run_chatbot()
3. while Loop            → Keeps chat running until user says 'bye'
4. Dictionaries          → Stores all predefined responses
5. Lists                 → Multiple replies per keyword
6. String Methods        → .lower(), .strip() for clean input handling
7. Modules               → time (clock), random (random replies)
```

---

## 💬 Supported Commands

| What You Type | Bot's Response |
|---|---|
| `hello` / `hi` / `salam` / `AOA` / `Assalamualaikum` | Friendly greeting |
| `how are you` | Status reply |
| `your name` | Bot introduces itself |
| `joke` | Random programming joke |
| `time` | Current time |
| `help` | Lists all commands |
| `bye` | Ends chat + shows mood summary |
| `happy` / `sad` / `tired` / `bored` / `excited` / `angry` / `fine` / `great` | Mood-based reply |

---


## ▶️ How To Run

**Step 1:** Make sure Python is installed
```bash
python --version
```

**Step 2:** Run the chatbot

python chatbot.py
```

That's it! No installations needed. 
```

**👩🏻‍💻How the code works**

### 1. `responses` Dictionary
Stores all keywords and their possible replies as lists.
python
"hello": ["Hi there! 👋", "Hello! How can I help?", ...]


### 2. `get_reply()` — Core Logic Function
The brain of the chatbot. It:
- Converts input to lowercase for consistent matching
- Checks greeting aliases first (salam, AOA, etc.)
- Checks for time request
- Checks for mood keywords
- Loops through `responses` dictionary for keyword match
- Returns a fallback message if nothing matches

### 3. `handle_mood()` — Mood Tracker
Scans input for mood words. If found, logs the mood and returns an empathetic reply.

### 4. `get_time()` — Live Clock
Uses Python's built-in `time` module to fetch and format current time.

### 5. `run_chatbot()` — Main Loop
Runs a `while True` loop to keep the conversation going until the user types `bye`.

---

## 🚀 Possible Future Improvements

- [ ] Add Urdu language support
- [ ] Save chat history to a `.txt` file
- [ ] Add more joke categories
- [ ] Build a simple GUI using `tkinter`
- [ ] Add a quiz feature

---

## 👩‍💻 Author
Ayesha Abdul Aziz
**ChatBot AAA** — Built with using Python

---

> *"First, solve the problem. Then, write the code."* — John Johnson
