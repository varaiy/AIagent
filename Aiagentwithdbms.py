from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import sqlite3
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()



def execute_sql(sql_query):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute(sql_query)
    result = cursor.fetchall()
    conn.close()
    return result

model = HuggingFaceEndpoint(
    repo_id="mistralai/Mistral-7B-Instruct-v0.2",
    task="text-generation",
)

llm = ChatHuggingFace(llm = model)

parser = StrOutputParser()



# ------------------ Load Schema ------------------
with open("schema.txt") as f:
    schema = f.read()

sql_prompt = PromptTemplate(
    input_variables=["question", "schema"],
    template="""
You are an expert SQLite SQL generator.

Rules (VERY IMPORTANT):
- Output ONLY ONE valid SQLite SQL statement
- Do NOT explain anything
- Do NOT add markdown
- Do NOT add comments
- Do NOT add multiple queries
- The output must be directly executable in sqlite3

Database schema:
{schema}

User question:
{question}

Return ONLY the SQL query.
"""
)



analysis_prompt = PromptTemplate(
    input_variables=["question", "sql", "result"],
    template="""
User Question:
{question}

SQL Query:
{sql}

SQL Result:
{result}

Explain the result in simple business language.
"""
)




user_question = input("Ask your business question: ")

chainfor_gettingsqlquery = sql_prompt| llm| parser
sql_query = chainfor_gettingsqlquery.invoke({
        "question": user_question,
        "schema": schema
    })


sql_result= execute_sql(sql_query)

print("Your sql query is:\n", sql_query)

chainfor_gettinganalysis = analysis_prompt| llm| parser

sql_query = chainfor_gettinganalysis.invoke({
        "question": user_question,
        "sql": sql_query,
        "result": sql_result
    })

print("Your query analysis:\n", sql_query)



