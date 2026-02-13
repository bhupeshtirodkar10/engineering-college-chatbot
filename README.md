# 🎓 Engineering College FAQ Chatbot

This is an **AI-powered FAQ Chatbot** for an Engineering College.  
It helps students get instant answers about **admissions, departments, placements, hostel, and facilities**.

Built with **Python NLP + Streamlit UI**, this project is suitable for:

✔ Final year project  
✔ Research prototype  
✔ Web-based chatbot interface  
✔ GitHub portfolio showcase

---

## 🔍 Project Features

### 🧠 NLP-Based Chatbot
- Uses a **TF-IDF text similarity model** to provide relevant answers.
- Supports both **category-based questions** and **free text input**.
- Seamless question–answer experience.

### 🖥️ University-Style UI
- Modern **hero banner** layout.
- Clean navigation and professional theme.
- Category dropdown for quick access.
- Manual question input box.

### 📚 Organized FAQ
- FAQs categorized into:
  - Admissions
  - Departments
  - Placements
  - Hostel
  - Facilities

---

## 🚀 Demo

1. Clone the project
2. Install dependencies
3. Run the app using Streamlit  
   Your bot will open in your browser.

---

## 📁 Project Structure

```
engineering-college-chatbot/
├── data/
│   └── faq.csv                # FAQ dataset
├── chatbot.py                 # NLP model logic (TF-IDF similarity)
├── app.py                     # Streamlit UI code
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone https://github.com/bhupeshtirodkar10/engineering-college-chatbot.git
cd engineering-college-chatbot
```

---

### 2️⃣ Create Virtual Environment (optional)
```bash
python -m venv venv
venv\Scripts\activate         # Windows
source venv/bin/activate      # macOS / Linux
```

---

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the Chatbot
```bash
streamlit run app.py
```
Your default browser will open with the chatbot interface.

---

## 📊 How the Bot Works

The chatbot processes user queries by converting text into vectors using **TF-IDF**, then uses **cosine similarity** to find the closest matching FAQ question.

If the similarity score is below a threshold, the bot replies with:
> “Sorry, I don’t understand. Please ask a college-related question.”

This ensures more reliable and relevant responses.

---

## 🧪 Example Interaction

```
User: How do I apply for admission?
Bot: Apply online through college website
```

```
User: Is there hostel facility?
Bot: Yes hostel facility available for boys and girls
```

---

## 📌 Future Improvements (Research)

✔ Upgrade to **semantic search using Sentence-BERT**  
✔ Deployment on **Heroku / Render / Cloudflare Pages**  
✔ Add **contextual understanding & multi-turn dialogue**  
✔ Use **vector database (FAISS, Milvus)** for scalable knowledge
✔ Build **admin dashboard to add/edit questions**

---

## 🧑‍💻 Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python |
| UI / Frontend | Streamlit |
| NLP | scikit-learn TF-IDF |
| Data | CSV (faq dataset) |
| Version Control | Git & GitHub |

---

## 📄 License

This project is open-source and free to use under the MIT License.

---

## ⭐ Credits

Developed by **Bhupesh Tirodkar**  
Engineering College FAQ Chatbot — AI & NLP Student Project.
