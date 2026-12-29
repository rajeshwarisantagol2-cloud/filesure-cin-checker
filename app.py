
from flask import Flask, render_template, request, jsonify
from validator import validate_identifier

app = Flask(__name__)

# Limits for safe bulk processing
MAX_LINES = 500
MAX_INPUT_LENGTH = 20000


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/validate", methods=["POST"])
def validate():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Please send valid JSON data."
        }), 400

    identifiers = data.get("identifiers")

    if not isinstance(identifiers, str):
        return jsonify({
            "success": False,
            "error": "Identifiers must be provided as text."
        }), 400

    if len(identifiers) > MAX_INPUT_LENGTH:
        return jsonify({
            "success": False,
            "error": "Input is too long. Maximum 20,000 characters."
        }), 413

    lines = [
        line.strip()
        for line in identifiers.splitlines()
        if line.strip()
    ]

    if not lines:
        return jsonify({
            "success": False,
            "error": "Please enter at least one CIN or LLPIN."
        }), 400

    if len(lines) > MAX_LINES:
        return jsonify({
            "success": False,
            "error": "Maximum 500 identifiers allowed per request."
        }), 400

    results = [
        validate_identifier(line)
        for line in lines
    ]

    valid_count = sum(
        1 for result in results if result["valid"]
    )

    invalid_count = len(results) - valid_count

    return jsonify({
        "success": True,
        "total": len(results),
        "valid_count": valid_count,
        "invalid_count": invalid_count,
        "results": results
    })


import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )