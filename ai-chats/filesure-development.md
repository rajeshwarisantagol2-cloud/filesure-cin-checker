# FileSure – Development Documentation

## 1. Project Overview

FileSure is a web-based CIN and LLPIN format validation tool developed using Python and Flask.

It accepts multiple Indian company identification numbers and Limited Liability Partnership Identification Numbers (LLPINs), then checks whether they follow the expected format.

## 2. Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Git and GitHub
- Render (deployment)

## 3. Backend Development

The backend was developed using Python and Flask.

- `validator.py` contains the validation logic for CIN and LLPIN identifiers.
- `app.py` runs the Flask application and provides the API endpoint.

API endpoint:

`POST /api/validate`

The endpoint accepts multiple identifiers and returns the validation results in JSON format.

## 4. Frontend Development

The frontend was developed using HTML, CSS and JavaScript.

Main features:

- Text area for entering multiple identifiers.
- Validate button.
- Clear button.
- Sample input button.
- Results showing valid and invalid identifiers.
- CSV download option.

## 5. Validation Logic

The application checks:

- CIN length and structure.
- CIN listing prefix.
- State code.
- Incorporation year.
- Company type code.
- LLPIN format.

**Important limitation:** FileSure checks identifier formats only. It does not verify official company records, current listing status or entity existence with the Ministry of Corporate Affairs (MCA).

## 6. Testing

The application was tested using valid and invalid sample inputs, including:

- `L17110MH1973PLC019786`
- `U72900KA2020PTC134567`
- `AAA-1234`
- `INVALID123`

The backend API and frontend results were tested successfully.

## 7. Deployment

The project was deployed using Render.

Live application: https://filesure-cin-checker-2hc8.onrender.com

GitHub repository: https://github.com/rajeshwarisantagol2-cloud/filesure-cin-checker

## 8. Conclusion

FileSure demonstrates how Python, Flask and web technologies can be used to build a CIN and LLPIN format validation application. The project includes backend validation, frontend interaction, testing and cloud deployment.
