async function checkFact() {

    const resultDiv = document.getElementById("result");
    const text = document.getElementById("inputText").value;

    if (!text.trim()) {
        resultDiv.innerText = "⚠️ Enter some text";
        resultDiv.classList.add("show");
        return;
    }

    resultDiv.innerText = "⏳ Checking...";
    resultDiv.className = "show";

    try {
        const response = await fetch("http://127.0.0.1:8000/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text })
        });

        const data = await response.json();

        resultDiv.classList.remove("true", "false");

        if (data.result === "true") {
            resultDiv.innerText = "✅ TRUE";
            resultDiv.classList.add("true");
        } else {
            resultDiv.innerText = "❌ FALSE";
            resultDiv.classList.add("false");
        }

        resultDiv.classList.add("show");

    } catch (err) {
        resultDiv.innerText = "⚠️ The Faact is Not from the connected DB";
        resultDiv.classList.add("show");
    }
}