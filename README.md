# AI Resume Analyzer

A Python Flask web application that analyzes resumes and compares candidate skills with job descriptions.

## Features

- Upload PDF resumes.
- Automatically detect technical skills.
- Compare resume skills with job requirements.
- Calculate resume match percentage.
- Identify missing skills.
- Generate improvement suggestions.
- Recommend suitable job roles.
- Visualize skill matching using charts.
- Download PDF analysis reports.
- Save analysis history.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Chart.js
- PyMuPDF
- ReportLab

## How to Run Locally

1. Clone this repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Run the application:

   `python app.py`

4. Open `http://127.0.0.1:5000` in your browser.

## Matching Method

The current version uses predefined technical skill keywords to calculate the match percentage. It is a basic skill-matching tool, not an actual recruitment prediction system.

## Author

Thirisha