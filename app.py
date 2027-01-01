
from flask import Flask, render_template, request, jsonify
from calculator import calculate

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate_result():
    try:
        data = request.get_json()

        operation = data.get("operation")
        numbers = data.get("numbers")

        if not isinstance(numbers, list) or not numbers:
            raise ValueError("Please enter valid numbers")

        if not all(
            isinstance(n, (int, float)) and not isinstance(n, bool)
            for n in numbers
        ):
            raise ValueError("Invalid number input")

        result = calculate(operation, numbers)

        return jsonify({
            "success": True,
            "result": result
        })

    except (ValueError, TypeError, IndexError, OverflowError) as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run()
  
