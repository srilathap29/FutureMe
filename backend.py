print("BACKEND FILE LOADED")
from flask import Flask,request,jsonify
from dotenv import load_dotenv
import google.generativeai as genai
import os 
load_dotenv()
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)
model=genai.GenerativeModel(
    "gemini-pro"
)
app = Flask(__name__)

@app.route("/")
def home():
    return "FutureMe Backend Running Successfully"

@app.route("/generate")
def generate():
    return jsonify({
        "message":"keep Learning", 
              })
@app.route("/api/generate-futureme",methods=["GET","POST"])
def generate_futureme():
    if request.method=="GET":
        return jsonify({"message":"API is working"})
    data =request.get_json()
    Name=data ["Name"]
    goal=data["goal"]
    struggle=data["struggle"]
    oneYearVision=data["oneYearVision"],
    tone=data["tone"]
    return jsonify({
        "success":True,
        "data":{
              "message":f"{Name},your future depends on your daily actions.",
              "futureIdentity":f"Successful person achieving{goal}",
              "nextMoves":[
              "Work daily",
              "Stay Consistent",
              "Review Progess"
              ],
              "habit":"Daily focused work",
              "warning":f"Do not let {struggle}stop you.",
              "mantra":"Consistency create success"
          }
      })
@app.route("/api/chat-futureme", methods=["GET", "POST"])
def chat_function():

    if request.method == "GET":
        return jsonify({"message": "Chat API working"})

    data = request.get_json()

    userProfile = data["userProfile"]
    chatHistory = data["chatHistory"]
    question = data["question"]

    prompt = f"""
You are FutureMe.

User Profile:
Name: {userProfile['name']}
Age: {userProfile['age']}
Goal: {userProfile['goal']}
Struggle: {userProfile['struggle']}
One Year Vision: {userProfile['oneYearVision']}
Tone: {userProfile['tone']}

Chat History:
{chatHistory}

Question:
{question}

Respond as the user's future self.
"""

    response = model.generate_content(prompt)

    return jsonify({
        "success": True,
        "reply": response.text
    })
if __name__ == "__main__":
    app.run(port=5000)

    
    