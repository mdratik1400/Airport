from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_text = data.get("text", "")
    api_key = request.headers.get("X-Gemini-Key")

    if not api_key:
        return jsonify({"reply": "দয়া করে এপিআই কি প্রদান করুন।"})

    if not user_text:
        return jsonify({"reply": "কিছু শোনা যায়নি, আবার বলুন।"})
    
    try:
        client = genai.Client(api_key=api_key)
        chat = client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="তুমি একজন বন্ধুসুলভ এআই। ব্যবহারকারীর সাথে সংক্ষিপ্ত ও সাবলীল বাংলায় কথা বলো।"
            )
        )
        response = chat.send_message(user_text)
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": f"ত্রুটি হয়েছে: {str(e)}"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
      
