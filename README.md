# **FLASK + OLLAMA CHAT API**

This project is a simple implementation of a REST API built with **Flask** to perform **LLM inference** using **Ollama** with the `phi3` model.

---

## **PROJECT STRUCTURE**
```
InternshipTask_GavriellaTjandra/
│
├── app.py             # Flask API - connects input prompt with LLM inference
├── llm_inference.py   # Generates response using the phi3 model from Ollama
└── prompt_input.py    # Sends POST requests to the Flask API
```
---

## **INSTALLATION & SETUP**

### **Prerequisites**

* Python **3.8+**
* [Ollama](https://ollama.ai/)
* Git
---

### **GETTING STARTED**

#### 1️⃣ Clone this repository
```bash
git clone https://github.com/gavi44-glitch/OllamaChatAPI.git
cd OllamaChatAPI
```

#### 2️⃣ Create and activate virtual environment
```bash
python -m venv .venv
```
**For Windows:**
```bash
.venv\Scripts\activate
```
**For macOS/Linux:**
```bash
source .venv/bin/activate
```

#### 3️⃣ Install dependencies
```bash
pip install flask 
pip install requests
pip install ollama
```

#### 4️⃣ Pull a lightweight model
```bash
ollama pull phi3
```

#### 5️⃣ Run Ollama in the background
```bash
ollama serve
```

#### 6️⃣ Run the Flask API
```bash
python app.py
```

> Flask will start on `http://127.0.0.1:5000`

---
## **HOW TO TEST THE API**
### Using `prompt_input.py`

```bash
python prompt_input.py
```
Then input any text
