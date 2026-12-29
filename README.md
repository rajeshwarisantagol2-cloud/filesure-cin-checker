FileSure – CIN & LLPIN Checker

A Business Intelligence Tool for validating Indian Company Identification Numbers (CIN) and Limited Liability Partnership Identification Numbers (LLPIN).

🌐 Live Demo

"Open FileSure" (https://filesure-cin-checker-2hc8.onrender.com)

📌 Project Overview

FileSure is a web-based application that allows users to validate multiple Indian CIN and LLPIN numbers at once.

Users can enter identifiers line by line and receive validation results, including identifier type, format status, state, incorporation year, company type, and errors.

The application also supports downloading validation results as a CSV file.

🎯 Objectives

- Validate multiple CIN and LLPIN numbers.
- Identify valid and invalid identifier formats.
- Extract company information from CIN structure.
- Display validation errors clearly.
- Allow users to download results in CSV format.
- Provide a simple and user-friendly interface.

✨ Features

- Bulk validation of up to 500 identifiers.
- CIN and LLPIN format checking.
- Company and LLP identification.
- State and incorporation year extraction from CIN.
- Company type identification.
- Error and warning messages.
- CSV report download.
- Responsive user interface.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web framework and API
HTML| Webpage structure
CSS| User interface design
JavaScript| Frontend interaction
Gunicorn| Production web server
Render| Cloud deployment
GitHub| Version control and source code hosting

🏗️ Project Architecture

1. User enters CIN or LLPIN identifiers.
2. JavaScript sends the input to the Flask API.
3. The Python validation module checks the identifier format.
4. The backend extracts available information.
5. The API returns validation results.
6. JavaScript displays the results in a table.
7. Users can download the results as a CSV file.

📂 Project Structure

filesure-cin-checker/
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── templates/
│   └── index.html
│
├── ai-chats/
│
├── app.py
├── validator.py
├── test_validator.py
├── requirements.txt
├── README.md
└── .gitignore

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/rajeshwarisantagol2-cloud/filesure-cin-checker.git

2. Open the project folder

cd filesure-cin-checker

3. Create a virtual environment

python -m venv .venv

4. Activate the environment

Windows:

.venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Run the application

python app.py

7. Open in browser

http://127.0.0.1:5000

🧪 Sample Test Data

L17110MH1973PLC019786
U72900KA2020PTC134567
AAA-1234
INVALID123

The application displays valid and invalid identifiers along with available extracted information.

🔍 Validation Scope and Limitations

FileSure currently performs structural and format-based validation.

- It checks CIN and LLPIN patterns.
- It extracts information encoded in the CIN.
- It does not confirm actual registration with the Ministry of Corporate Affairs (MCA).
- It does not independently verify current company status or stock exchange listing status.

Official MCA integration would be required for authoritative company-record verification.

🚀 Deployment

The application is deployed using Render.

Live URL: https://filesure-cin-checker-2hc8.onrender.com

👩‍💻 Developer

Rajeshwari S
Computer Science and Engineering Student
2027 Batch

GitHub: "rajeshwarisantagol2-cloud" (https://github.com/rajeshwarisantagol2-cloud)

---

FileSure – Making business information simpler.
