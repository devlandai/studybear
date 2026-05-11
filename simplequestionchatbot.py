import google.genai as genai
import mysql.connector

db = mysql.connector.connect(
    host="yamabiko.proxy.rlwy.net", 
    user="root",
    password="hZLMmUtauZcewYHHDGoVkTHtrzEOgjXD",
    database="railway",
    port="34868"
)
cursor = db.cursor()

key = "AIzaSyDSF-4p-VQTn5flOH-XrViRKMXZ3pjeqNs"
client = genai.Client(api_key=key)

cursor.execute("SELECT * FROM questions")
rows = cursor.fetchall()

used_questions = []

for row in rows:
        # row[0] is ID, row[1] is URL, etc.
        print(f"ID: {row[0]} | URL: {row[1]} | Subject: {row[2]} ")


while True:
    prompt = input("tell me the chapter and difficulty of the questions you want twin: ")
    if prompt == "exit":
        break
    prompt_with_context = f"Database questions: {rows}. Request: {prompt}. Instruction:Only provide the URL link. Do not add any extra text"
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=prompt_with_context
    )
    print(response.text)

