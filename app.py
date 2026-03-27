from flask import Flask, request, jsonify
from model import recommend_role
from data import internships

app = Flask(__name__)

@app.route('/')
def home():
    return "AI Internship Recommendation System Running"

@app.route('/recommend', methods=['POST'])
def recommend():
    user_data = request.json
    skills = user_data.get("skills")

    result = recommend_role(skills, internships)

    return jsonify({"recommended_role": result})

if __name__ == '__main__':
    app.run(debug=True)