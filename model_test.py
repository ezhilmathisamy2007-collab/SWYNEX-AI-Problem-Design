
from app import model
from sklearn.metrics import accuracy_score, classification_report

test_questions = [
    "Please tell me the date of my final exams",
    "Where can I see the exam schedule?",
    "My class attendance record is wrong",
    "How many classes have I attended?",
    "I need the notes from today's lecture",
    "Where are the course learning resources?",
    "The online fee payment did not go through",
    "Can I get a copy of my payment confirmation?",
    "The college website won't let me sign in",
    "My student account password isn't working"
]

actual_categories = [
    "Examinations", "Examinations",
    "Attendance", "Attendance",
    "Academics", "Academics",
    "Fees", "Fees",
    "Technical Support", "Technical Support"
]

predicted_categories = model.predict(test_questions)

print("MODEL EVALUATION RESULTS")
print("------------------------")

print("Accuracy:",
      accuracy_score(actual_categories, predicted_categories))

print("\nClassification Report:")
print(classification_report(
    actual_categories,
    predicted_categories,
    zero_division=0
))

print("Expected categories:", actual_categories)
print("Predicted categories:", list(predicted_categories))
