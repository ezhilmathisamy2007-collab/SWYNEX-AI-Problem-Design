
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
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid request format"}), 400

        question = data.get("question", "")

        if not isinstance(question, str) or not question.strip():
            return jsonify({"error": "Please enter a valid question"}), 400

        question = question.strip()

        if len(question) > 300:
            return jsonify({"error": "Question is too long. Maximum 300 characters."}), 400

        probabilities = model.predict_proba([question])[0]
        prediction_index = probabilities.argmax()

        prediction = model.classes_[prediction_index]
        confidence = float(probabilities[prediction_index])

        if confidence < 0.40:
            return jsonify({
                "question": question,
                "predicted_category": "Needs Clarification",
                "confidence": round(confidence * 100, 2),
                "message": "Please provide more details about your question."
            })

        return jsonify({
            "question": question,
            "predicted_category": prediction,
            "confidence": round(confidence * 100, 2),
            "message": "Query classified successfully."
        })

    except Exception:
        app.logger.exception("Prediction error")
        return jsonify({"error": "Something went wrong. Please try again."}), 500


    return jsonify({
        "question": question,
        "predicted_category": prediction
    })


if __name__ == "__main__":
    app.run(debug=True)
