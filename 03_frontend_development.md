# 03 – Frontend Development

## Technology
HTML, CSS and JavaScript.

## Main interface
The page provides a text area where users can enter multiple identifiers, one per line.

## Features
- Validate entered identifiers.
- Load sample identifiers.
- Clear the input and results.
- Display valid and invalid counts.
- Show details and validation messages for each identifier.
- Export the displayed results as a CSV file.

## API connection
JavaScript sends the entered identifiers to the Flask `/api/validate` endpoint using a POST request and displays the JSON response.
