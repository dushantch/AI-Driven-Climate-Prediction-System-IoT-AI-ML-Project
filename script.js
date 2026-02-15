
async function predict() {
    const temp = document.getElementById("temp").value;
    const humidity = document.getElementById("humidity").value;
    const pressure = document.getElementById("pressure").value;

    const response = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            temperature: parseFloat(temp),
            humidity: parseFloat(humidity),
            pressure: parseFloat(pressure)
        })
    });

    const data = await response.json();
    document.getElementById("result").innerText =
        "Predicted Rainfall: " + data.predicted_rainfall + " mm";
}
