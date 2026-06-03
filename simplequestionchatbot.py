import google.genai as genai
import mysql.connector
import re
db = mysql.connector.connect(
    host="yamanote.proxy.rlwy.net", 
    user="root",
    password="aoTUFFElvqUgaVYGlTICZfKIDdhIYWUU",
    database="railway",
    port=54105
)
cursor = db.cursor()

key = "AIzaSyB7KX3AS0y4Hx1Iu5THXE1wf-qmGquATJM"
client = genai.Client(api_key=key)

def get_questions(): 
    db = mysql.connector.connect(
    host="yamanote.proxy.rlwy.net", 
    user="root",
    password="aoTUFFElvqUgaVYGlTICZfKIDdhIYWUU",
    database="railway",
    port=54105
)
    cursor = db.cursor()
    cursor.execute("SELECT * FROM questions")
    rows = cursor.fetchall()

    return rows

used_questions = []

def ai_response(prompt, db_rows):
    prompt_with_context = f"Database questions: {db_rows}. Request: {prompt}. Instruction:provide the URL link. If the answer is asked then provide the answer with steps"
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=prompt_with_context
    )
    url_link = re.findall(r'(https?://\S+\.(?:png|jpg|jpeg|gif|webp)(?:\?\S+)?)', response.text, re.IGNORECASE)

    cleaneduptext = re.sub(r'(https?://\S+\.(?:png|jpg|jpeg|gif|webp)(?:\?\S+)?)', "", response.text, flags=re.IGNORECASE)

    return cleaneduptext, url_link


