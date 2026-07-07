from flask import Flask, render_template, request
from generator import generate_password
from strength_checker import check_strength, strength_level
from entropy import calculate_entropy

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    generated_password = None
    score = None
    entropy = None
    feedback = []
    level = None
    error = None

    if request.method == "POST":

        # Generate Password
        if "generate" in request.form:
            length = request.form.get("length")

            if length and length.isdigit():
                length = int(length)

                if 4 <= length <= 64:
                    generated_password = generate_password(length)
                else:
                    error = "Length must be between 4 and 64."
            else:
                error = "Please enter a valid number."

        # Check Strength
        if "check" in request.form:
            password = request.form.get("password")

            if password:
                score, feedback = check_strength(password)
                entropy = calculate_entropy(password)
                level = strength_level(score)
            else:
                error = "Please enter a password to check."

    return render_template(
        "index.html",
        generated_password=generated_password,
        score=score,
        entropy=entropy,
        feedback=feedback,
        level=level,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
