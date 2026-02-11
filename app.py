from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/api/generate-curriculum", methods=["POST"])
def generate_curriculum():
    data = request.json
    
    prompt = f"""
    Generate a curriculum for:
    Skill: {data['skill']}
    Level: {data['level']}
    Semesters: {data['semesters']}
    Weekly Hours: {data['weekly_hours']}
    Industry Focus: {data['industry']}
    """

    response = requests.post(OLLAMA_URL, json={
        "model": "granite:3.3-2b",
        "prompt": prompt,
        "stream": False
    })

    return jsonify(response.json())

@app.route("/")
def home():
    return "GenAI Curriculum Generator Running"

if __name__ == "__main__":
    app.run(debug=True)
