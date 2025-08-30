from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)
CORS(app)

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

@app.route("/")
def index():
    return render_template("create.html")

@app.route("/story", methods=["POST"])
def generate_story():
    try:
        data = request.get_json()
        prompt = data.get("prompt", "")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a creative story-telling assistant."},
                {"role": "user", "content": f"Write a fun and creative story based on: {prompt}"}
            ],
            max_tokens=300
        )

        story = response.choices.message.content
        return jsonify({"story": story})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)

.env:
OPENAI_API_KEY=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
 
structure:
your_project/
│── app.py
│── .env
│── requirements.txt
│── templates/
│    └── create.html


Real:
app.py
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)
CORS(app)

# OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

@app.route("/")
def index():
    return render_template("create.html")

@app.route("/story", methods=["POST"])
def generate_story():
    try:
        data = request.get_json()
        prompt = data.get("prompt", "")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a creative story-telling assistant."},
                {"role": "user", "content": f"Write a fun and creative story based on: {prompt}"}
            ],
            max_tokens=300
        )

        story = response.choices[0].message.content
        return jsonify({"story": story})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
