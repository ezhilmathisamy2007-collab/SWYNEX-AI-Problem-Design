
from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

app = Flask(__name__)

questions = [
    "I cannot download my hall ticket",
    "When is my semester examination?",
    "What is the exam timetable?",
    "I need my examination results",
    "How can I check my attendance?",
    "My attendance is incorrect",
    "How many attendance days are required?",
    "I cannot access my study materials",
    "Where can I find lecture notes?",
    "I need help with my assignments",
    "How do I pay my college fees?",
    "My fee payment failed",
    "Where can I download my fee receipt?",
    "My student portal is not working",
    "I cannot log in to my account",
    "I forgot my portal password"
]

categories = [
    "Examinations", "Examinations", "Examinations", "Examinations",
    "Attendance", "Attendance", "Attendance",
    "Academics", "Academics", "Academics",
    "Fees", "Fees", "Fees",
    "Technical Support", "Technical Support", "Technical Support"
]

model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(questions, categories)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or not data.get("question", "").strip():
        return jsonify({"error": "Please enter a question"}), 400

    question = data["question"].strip()
    prediction = model.predict([question])[0]

    return jsonify({
        "question": question,
        "predicted_category": prediction
    })


if __name__ == "__main__":
    app.run(debug=True)
