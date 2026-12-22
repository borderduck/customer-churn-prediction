
// Phone service dependency
const phoneService = document.getElementById("PhoneService");
const multipleLines = document.getElementById("MultipleLines");

function updatePhoneOptions() {
    if (phoneService.value === "No") {
        multipleLines.value = "No";
        multipleLines.disabled = true;
    } else {
        multipleLines.disabled = false;
    }
}

phoneService.addEventListener("change", updatePhoneOptions);
updatePhoneOptions();


// Internet service dependencies
const internetService = document.getElementById("InternetService");

const internetOptions = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
];

function updateInternetOptions() {
    const noInternet = internetService.value === "No";

    internetOptions.forEach(function (id) {
        const field = document.getElementById(id);

        if (noInternet) {
            field.value = "No";
            field.disabled = true;
        } else {
            field.disabled = false;
        }
    });
}

internetService.addEventListener("change", updateInternetOptions);
updateInternetOptions();

const form = document.getElementById("churnForm");
const resultDiv = document.getElementById("result");

form.addEventListener("submit", async function (event) {

    // Prevent page refresh
    event.preventDefault();

    // Collect customer information
    const customerData = {
        gender: document.getElementById("gender").value,
        SeniorCitizen: Number(document.getElementById("SeniorCitizen").value),
        Partner: document.getElementById("Partner").value,
        Dependents: document.getElementById("Dependents").value,
        tenure: Number(document.getElementById("tenure").value),

        PhoneService: document.getElementById("PhoneService").value,
        MultipleLines: document.getElementById("MultipleLines").value,
        InternetService: document.getElementById("InternetService").value,
        OnlineSecurity: document.getElementById("OnlineSecurity").value,
        OnlineBackup: document.getElementById("OnlineBackup").value,
        DeviceProtection: document.getElementById("DeviceProtection").value,
        TechSupport: document.getElementById("TechSupport").value,
        StreamingTV: document.getElementById("StreamingTV").value,
        StreamingMovies: document.getElementById("StreamingMovies").value,

        Contract: document.getElementById("Contract").value,
        PaperlessBilling: document.getElementById("PaperlessBilling").value,
        PaymentMethod: document.getElementById("PaymentMethod").value,

        MonthlyCharges: Number(document.getElementById("MonthlyCharges").value),
        TotalCharges: Number(document.getElementById("TotalCharges").value)
    };

    // Show loading message
    resultDiv.style.display = "block";
    resultDiv.innerHTML = "Predicting churn...";

    try {

        // Send data to Flask
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(customerData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        // Display prediction
        const probability = (result.churn_probability * 100).toFixed(2);

        resultDiv.innerHTML = `
            <h3>Prediction Result</h3>
            <p>Churn Probability: <strong>${probability}%</strong></p>
            <p>Recommended Campaign: <strong>${result.campaign}</strong></p>
        `;

    } catch (error) {

        resultDiv.innerHTML = `
            <p style="color: red;">Error: ${error.message}</p>
        `;

    }

});
