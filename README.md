# 🤖 Amazon Bedrock Knowledge Base Chatbot

A **Retrieval-Augmented Generation (RAG)** based chatbot built using **AWS Bedrock**, **Streamlit**, and **Python**, capable of answering questions from a custom knowledge base.

---

## 🚀 Project Overview

This project demonstrates how to build and deploy a **document-aware chatbot** using AWS Bedrock Knowledge Base.
Users can ask questions, and the system retrieves relevant information from stored documents and generates accurate, context-aware responses.

---

## 🧠 Key Features

* 🔍 **Knowledge Base Retrieval (RAG)** using AWS Bedrock
* 🤖 **LLM-powered responses** (Amazon Nova Lite)
* 📄 Answers grounded in uploaded documents
* 🌐 **Deployed on AWS EC2**
* ⚡ Interactive UI built with Streamlit
* 🔐 Secure environment variable handling

---

## 🏗️ Architecture

User Input → Streamlit UI → Bedrock `retrieve_and_generate`
→ Knowledge Base Retrieval → LLM (Nova Lite) → Response

---

## 🛠️ Tech Stack

* **Frontend**: Streamlit
* **Backend**: Python
* **Cloud**: AWS EC2
* **AI/LLM**: AWS Bedrock (Nova Lite)
* **Data Retrieval**: Bedrock Knowledge Base
* **Version Control**: Git & GitHub

---

## 📂 Project Structure

```
AWS_Bedrock_app/
│
├── app.py                # Main Streamlit application
├── requirements.txt     # Dependencies
├── .env                 # Environment variables (not pushed to GitHub)
├── .gitignore           # Ignore sensitive & unnecessary files
└── README.md            # Project documentation
```

---

## ⚙️ Setup Instructions

### Clone Repository

```
git clone https://github.com/vishaihub/AWS_Bedrock_app.git
cd AWS_Bedrock_app
python3 -m venv venv
source venv/bin/activate   # Linux / Mac
pip install -r requirements.txt
Create a `.env` file:
```


### Give credentials 
```
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=eu-north-1
KNOWLEDGE_BASE_ID=your_kb_id
```

---

### 5️⃣ Run the Application

```
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

---

## 🌐 Deployment (AWS EC2)

* Launch EC2 instance (Ubuntu)
* Install Python, pip, and dependencies
* Clone repository
* Configure `.env`
* Open port **8501** in Security Group
* Run Streamlit app

Access via:

```
http://<EC2_PUBLIC_IP>:8501
```

---




## 👨‍💻 Author

**Vishwabha Meshram**

* GitHub: https://github.com/vishaihub

---

## ⭐ If you found this useful

Give this repo a ⭐ and feel free to contribute!
