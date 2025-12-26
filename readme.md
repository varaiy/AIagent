# 🧠 Natural Language to SQL AI Agent (SQLite + LangChain)

## 📌 Project Overview

This project implements an **AI-powered Natural Language to SQL system** that allows users to ask business questions in plain English.  
The system automatically:

1. Converts natural language questions into valid **SQLite SQL queries**
2. Executes the query on a real SQLite database
3. Analyzes the result and explains it in **simple business language**

The project is built using **LangChain**, **HuggingFace LLMs**, and **SQLite**.

---

## 🚀 Features

- 🔤 Natural language → SQL conversion  
- 🧠 LLM-based query understanding (Mistral-7B-Instruct)  
- 🗄️ Real SQLite database execution  
- 📊 Business-friendly result analysis  
- 🧩 Clean two-stage LangChain pipeline  

---

---

## 🛠️ Tech Stack

| Component | Technology |
|--------|-----------|
| Language | Python |
| LLM | Mistral-7B-Instruct |
| Framework | LangChain |
| Database | SQLite |
| Prompting | PromptTemplate |
| Parsing | StrOutputParser |

---

3️⃣ Install Dependencies
pip install langchain langchain-huggingface python-dotenv

4️⃣ Initialize the Database (IMPORTANT)

Run this once to create the actual SQLite database:

python init_db.py


Output:

✅ database.db created and initialized

▶️ Running the AI Agent
python Aiagentwithdbms.py


Then ask questions like:

what is maximum revenue generated
which month had highest revenue
give the structure of the sales table

🧪 Example Interaction

User Input

what is maximum revenue generated


Generated SQL

SELECT MAX(revenue) FROM sales;


Query Result

[(130000.0,)]


Business Analysis

The highest revenue generated from a single order is 130,000, representing the peak sales performance.