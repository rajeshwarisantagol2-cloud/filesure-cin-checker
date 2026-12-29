# 02 – Backend Development

## Technology
Python and Flask.

## Main files
- `app.py`: starts the Flask application, serves the webpage and exposes the validation API.
- `validator.py`: contains CIN and LLPIN parsing and validation logic.
- `test_validator.py`: contains tests for the validation logic.
- `requirements.txt`: lists the Python dependencies.

## API
`POST /api/validate`

The API accepts a JSON object containing an `identifiers` string. Each identifier is entered on a separate line. The response includes totals and individual validation results.

## Input handling
The application limits the number of input lines and total input length to reduce oversized requests.
