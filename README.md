# 🏥 Nursing Admission Chatbot

A Python-based AI chatbot that simulates a human-like conversation to guide students seeking admission into a Nursing College. This chatbot uses a GUI built with Tkinter and rule-based natural language processing logic to provide information about eligibility, program structure, fees, hostel facilities, recognition, training hospitals, scholarships, and the admission process.

---

## 🚀 Features

- 🧠 **Rule-Based AI Chatflow**  
  Understands user responses using keyword-based NLP logic (regex + custom word lists) to maintain a smooth, natural conversation.

- 💬 **Human-like Interaction**  
  Starts with personalized questions (name, location) and guides the user step-by-step through the Nursing College admission process.

- 🖥️ **Graphical Interface**  
  Developed using **Tkinter**, providing a user-friendly and responsive GUI for interaction.

- 📋 **Comprehensive Admission Guidance**  
  Covers:
  - Eligibility Criteria  
  - Program Structure  
  - Fees & Installment Options  
  - Hostel & Training Facilities  
  - Location  
  - College Recognition  
  - Training Hospital Details  
  - Scholarship Opportunities  
  - Final Steps to Apply  

- 🧾 **Session Logging Ready** (Optional CSV-based storage can be added)

---

## 🛠️ Technologies Used

- **Python 3.x**
- **Tkinter** – for GUI development
- **Regex (re module)** – for keyword and response detection
- **ScrolledText** – for interactive chat window

---

## 🧑‍🏫 How It Works

1. The chatbot welcomes the user and asks if they are interested in Nursing admission.
2. Based on the user's replies, it:
   - Checks eligibility (12th with Biology)
   - Provides program details
   - Breaks down fees structure
   - Explains hostel & hospital training facilities
   - Mentions scholarship schemes
   - Outlines next steps for application
3. The conversation ends based on user input, with contact information optionally shown.

---

## 📦 Project Structure

```bash
nursing_chatbot/
│
├── nursing_bot.py          # Main chatbot application
├── README.md               # Project documentation
└── assets/                 # (Optional) Icons or supporting images
```

---

## ✅ How to Run the Project

1. Ensure you have **Python 3.x** installed.
2. Run the following command in your terminal or IDE:

```bash
python nursing_bot.py
```

3. The GUI window will open. Start chatting!

---

## 💡 Future Improvements

- Add **voice input/output** for accessibility.
- Store user interactions in **CSV/JSON** for training data.
- Integrate a **Flask backend** and connect to a web frontend.
- Support **multiple languages** (e.g., English + Hindi fully).

---

## 🧑‍💻 Author

- **Nitin Babu**  
  Python Developer & AI Enthusiast  
  Focused on building practical, impactful tools using intelligent automation.
