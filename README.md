
# AI-Based Student Query Classification System

**SWYNEX Technologies – Internship Task 1: AI Problem Design**

## 1. Problem Statement

Educational institutions receive many student queries related to academics, attendance, examinations, fees, and technical support. Manually sorting these queries can take time and may cause delays.

The proposed solution is an AI-based text classification system that identifies the category of each student query and helps direct it to the appropriate support team.

## 2. Intended Users

- College students submitting queries.
- College administrative staff.
- Academic support teams.
- Technical support teams.

## 3. Proposed AI Solution

The proposed system will use Natural Language Processing (NLP) and text classification to analyse student queries and assign them to one of five predefined categories:

1. Academics
2. Attendance
3. Examinations
4. Fees
5. Technical Support

**Example:**

Input: "I cannot access my online examination portal."

Expected category: Technical Support

## 4. Data Source

The proposed dataset will contain sample student queries with manually assigned category labels.

Initially, a small dataset of fictional student queries will be created. No real student names, contact details, or private college records will be used.

## 5. Constraints and Limitations

- The initial dataset may be small.
- Queries may contain spelling mistakes.
- Some queries may be unclear or belong to multiple categories.
- The system will only recognise predefined categories.
- Human support may be required for complex queries.
- Classification performance may improve with more labelled data.

## 6. Evaluation Approach

The proposed system will be evaluated using a separate set of labelled test queries.

The evaluation will consider:

- **Accuracy:** Percentage of correctly classified queries.
- **Precision:** How many predictions for a category are correct.
- **Recall:** How many queries belonging to a category are identified correctly.
- **F1-score:** Combined measure of precision and recall.
- **Confusion Matrix:** Shows which categories are incorrectly confused.

## 7. Success Criteria

The initial target is to achieve at least 80% classification accuracy on a suitable labelled test dataset.

The system should also:

- Identify the five predefined categories.
- Handle common student questions.
- Protect personal information.
- Allow unclear queries to be reviewed by a human.

**Note:** The 80% figure is a proposed target, not an actual measured result.

## 8. Expected Outcome

The proposed system aims to reduce manual effort in organising student queries, improve query routing, and help support teams respond more efficiently.

## 9. Conclusion

This project demonstrates how Artificial Intelligence and Natural Language Processing can be applied to a practical educational problem. The design defines the intended users, data source, constraints, evaluation methods, and success criteria for a future implementation.

---

**Prepared for:** SWYNEX Technologies  
**Task:** AI Problem Design
