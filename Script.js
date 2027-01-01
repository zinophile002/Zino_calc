
async function calculate() {
    const operation = document.getElementById("operation").value;
    const input = document.getElementById("numbers").value.trim();
    const resultBox = document.getElementById("result");

    if (!input) {
        resultBox.textContent = "Please enter your numbers.";
        return;
    }

    const numbers = input.split(",").map(Number);

    if (numbers.some(n => !Number.isFinite(n))) {
        resultBox.textContent = "Please enter valid numbers.";
        return;
    }

    const singleNumberOperations = [
        "square_root",
        "factorial"
    ];

    const twoNumberOperations = [
        "subtraction",
        "division",
        "multiplication",
        "modulus"
    ];

    if (
        singleNumberOperations.includes(operation) &&
        numbers.length !== 1
    ) {
        resultBox.textContent = "Enter exactly one number.";
        return;
    }

    if (
        twoNumberOperations.includes(operation) &&
        numbers.length !== 2
    ) {
        resultBox.textContent = "Enter exactly two numbers.";
        return;
    }

    if (
        ["variance", "standard_deviation"].includes(operation) &&
        numbers.length < 2
    ) {
        resultBox.textContent = "Enter at least two numbers.";
        return;
    }

    resultBox.textContent = "Calculating...";

    try {
        const response = await fetch("/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                operation: operation,
                numbers: numbers
            })
        });

        const data = await response.json();

        if (data.success) {
            resultBox.textContent = "Answer: " + data.result;
        } else {
            resultBox.textContent = data.error;
        }

    } catch (error) {
        resultBox.textContent = "Unable to connect to calculator.";
    }
}
