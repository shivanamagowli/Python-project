import streamlit as st


# Sample questions
questions = [
    {
        "id": 1,
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "correct_answer": "def",
    },
    {
        "id": 2,
        "question": "Which data type stores True or False?",
        "options": ["int", "bool", "str", "list"],
        "correct_answer": "bool",
    },
    {
        "id": 3,
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "correct_answer": "#",
    },
    {
        "id": 4,
        "question": "Which method adds an item to the end of a list?",
        "options": ["add()", "insert()", "append()", "remove()"],
        "correct_answer": "append()",
    },
    {
        "id": 5,
        "question": "Which collection stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "correct_answer": "Dictionary",
    },
]



st.title("Quiz Application")
st.header("Answer the following questions and check your score.")


# Student name
student_name = st.text_input("Enter your name")


# Display questions and collect answers
with st.form("quiz_form"):

    answers = []

    for question in questions:
        st.subheader(question["question"])

        selected_answer = st.radio(
            "Select your answer:",
            question["options"],
            key=f"question_{question['id']}",
        )

        answers.append({
            "question_id": question["id"],
            "selected_answer": selected_answer,
        })

    submitted = st.form_submit_button("Submit Quiz")


# Check answers and display results
if submitted:

    if not student_name.strip():
        st.error("Please enter your name.")

    else:
        score = 0
        review = []

        for answer in answers:
            question = next(
                q for q in questions
                if q["id"] == answer["question_id"]
            )

            correct_answer = question["correct_answer"]
            selected_answer = answer["selected_answer"]
            is_correct = selected_answer == correct_answer

            if is_correct:
                score += 1

            review.append({
                "question": question["question"],
                "your_answer": selected_answer,
                "correct_answer": correct_answer,
                "is_correct": is_correct,
            })

        total_questions = len(review)
        percentage = round((score / total_questions) * 100, 2)

        st.success(
            f"Quiz completed! Well done, {student_name.strip()}."
        )

        st.subheader("Your Result")

        st.metric(
            "Score",
            f"{score}/{total_questions}",
        )

        st.metric(
            "Percentage",
            f"{percentage}%",
        )

        st.subheader("Answer Review")

        for index, item in enumerate(review, start=1):
            st.write(f"**Question {index}: {item['question']}**")
            st.write(f"Your answer: {item['your_answer']}")
            st.write(f"Correct answer: {item['correct_answer']}")

            if item["is_correct"]:
                st.success("Correct!")
            else:
                st.error("Incorrect.")