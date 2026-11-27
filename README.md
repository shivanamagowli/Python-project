# Quiz Application Using Python and Streamlit

## Project Overview

The **Quiz Application** is a simple, interactive web-based application
developed using Python and Streamlit. It allows students to participate
in a multiple-choice quiz, submit their answers, and view their results
instantly.

The application contains five basic Python programming questions. After
submitting the quiz, students can see their total score, percentage, and
a detailed review of their answers.

## Features

-   **Student Name Input:** Students can enter their name before
    starting the quiz.
-   **Multiple-Choice Questions:** Provides five Python programming
    questions with four options each.
-   **Answer Selection:** Students can select one answer for each
    question.
-   **Automatic Score Calculation:** Calculates the score based on
    correct answers.
-   **Percentage Calculation:** Displays the final percentage.
-   **Answer Review:** Shows the selected answer and correct answer for
    every question.
-   **Instant Feedback:** Displays whether each answer is correct or
    incorrect.
-   **Interactive User Interface:** Built with Streamlit for a simple
    and user-friendly experience.

## Technologies Used

-   **Programming Language:** Python
-   **Framework:** Streamlit
-   **Python Concepts:** Lists, Dictionaries, Loops, Conditional
    Statements, and Variables.

## Project Structure

``` text
Quiz-Application/
├── quiz.py
├── README.md
└── requirements1.txt
```

## Installation and setup

### Step 1: Install Python

Download and install Python from
[python.org](https://www.python.org/downloads/).


### Step 2: Navigate to the Project Folder

``` bash
cd Quiz-Application
```

### Step 3: Install Dependencies

You can install Streamlit directly:

``` bash
pip install streamlit
```

Or create a `requirements1.txt` file containing:

``` text
streamlit
```

Then install the dependencies:

``` bash
pip install -r requirements1.txt
```

### Step 4: Run the Application

Make sure your Python code is saved as `quiz.py`, then run:

``` bash
streamlit run quiz.py
```

The application should open in your browser. If it does not, visit:

http://localhost:8501

## How to Use the Application

1.  Open the Quiz Application in your browser.
2.  Enter your name in the student name field.
3.  Read each Python programming question carefully.
4.  Select one answer from the available options.
5.  Click the **Submit Quiz** button.
6.  View your final score and percentage.
7.  Review the selected and correct answers for each question.

## Sample Quiz Questions

The application includes five basic Python questions:

1.  Which keyword is used to define a function in Python?
2.  Which data type stores True or False?
3.  Which symbol is used for comments in Python?
4.  Which method adds an item to the end of a list?
5.  Which collection stores key-value pairs?

## Result Calculation

The application calculates the percentage using the following formula:

``` python
percentage = round((score / total_questions) * 100, 2)
```

For example, if a student answers 4 out of 5 questions correctly:

-   Total Questions: 5
-   Correct Answers: 4
-   Score: 4/5
-   Percentage: 80%

## Future Enhancements

Possible improvements include:

-   Add more Python programming questions.
-   Add difficulty levels (Easy, Medium, and Hard).
-   Add a quiz timer.
-   Store student scores in a database.
-   Add a leaderboard.
-   Add user login and registration.
-   Generate downloadable quiz result reports.

