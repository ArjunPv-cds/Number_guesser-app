from flask import Flask, render_template, request
import random

app = Flask(__name__)

secret_number = random.randint(1, 10)

@app.route("/", methods=["GET","POST"])
def home():
    message = ""

    if request.method == "POST":
        guess = int(request.form["guess"])

        if guess < secret_number:
            message = "Too low! Try again."
        elif guess > secret_number:
            message = "Too high! Try again."
        else:
            message = "Correct! You guessed the number."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
