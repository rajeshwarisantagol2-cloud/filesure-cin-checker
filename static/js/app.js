
document.addEventListener("DOMContentLoaded", () => {

    // Get HTML elements
    const input = document.getElementById("identifierInput");
    const validateBtn = document.getElementById("validateBtn");
    const clearBtn = document.getElementById("clearBtn");
    const sampleBtn = document.getElementById("sampleBtn");
    const exportBtn = document.getElementById("exportBtn");

    const resultsSection = document.getElementById("resultsSection");
    const resultsContainer = document.getElementById("resultsContainer");

    const totalCount = document.getElementById("totalCount");
    const validCount = document.getElementById("validCount");
    const invalidCount = document.getElementById("invalidCount");

    const message = document.getElementById("message");

    // Store the latest validation results
    let latestResults = [];

    // Validate identifiers
    validateBtn.addEventListener("click", async () => {

        const identifiers = input.value.trim();

        if (!identifiers) {
            showMessage("Please enter at least one CIN or LLPIN.", "error");
            return;
        }

        validateBtn.disabled = true;
        validateBtn.textContent = "Validating...";

        resultsSection.hidden = true;
        latestResults = [];

        try {

            const response = await fetch("/api/validate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    identifiers: identifiers
                })
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(data.error || "Validation failed.");
            }

            displayResults(data);

            showMessage(
                "Validation completed successfully!",
                "success"
            );

        } catch (error) {

            showMessage(error.message, "error");

        } finally {

            validateBtn.disabled = false;
            validateBtn.textContent = "Validate identifiers";

        }
    });


    // Display validation results
    function displayResults(data) {

        latestResults = data.results;

        totalCount.textContent = data.total;
        validCount.textContent = data.valid_count;
        invalidCount.textContent = data.invalid_count;

        resultsContainer.replaceChildren();

        data.results.forEach(result => {

            const row = document.createElement("tr");

            const values = [
                result.input,
                result.entity_type,
                result.valid ? "Valid" : "Invalid",
                result.listing_status || "—",
                result.state || "—",
                result.year || "—",
                result.company_type || "—",
                [
                    ...(result.errors || []),
                    ...(result.warnings || [])
                ].join("; ") || "No errors"
            ];

            values.forEach((value, index) => {

                const cell = document.createElement("td");

                cell.textContent = value;

                if (index === 2) {
                    cell.className = result.valid
                        ? "status-valid"
                        : "status-invalid";
                }

                row.appendChild(cell);

            });

            resultsContainer.appendChild(row);

        });

        resultsSection.hidden = false;
    }


    // Show messages
    function showMessage(text, type) {

        message.textContent = text;
        message.className = "message " + type;

    }


    // Clear all data
    clearBtn.addEventListener("click", () => {

        input.value = "";

        latestResults = [];

        resultsContainer.replaceChildren();
        resultsSection.hidden = true;

        totalCount.textContent = "0";
        validCount.textContent = "0";
        invalidCount.textContent = "0";

        showMessage("", "");

    });


    // Load sample data
    sampleBtn.addEventListener("click", () => {

        input.value = [
            "L17110MH1973PLC019786",
            "U72900KA2020PTC134567",
            "AAA-1234",
            "INVALID123"
        ].join("\n");

        showMessage("Sample identifiers loaded.", "success");

    });


    // Download results as CSV
    exportBtn.addEventListener("click", () => {

        if (latestResults.length === 0) {

            showMessage(
                "No results available to download.",
                "error"
            );

            return;
        }

        const headers = [
            "Identifier",
            "Entity Type",
            "Status",
            "Listing Status",
            "State",
            "Year",
            "Company Type",
            "Errors",
            "Warnings"
        ];

        const rows = latestResults.map(result => [

            result.input,
            result.entity_type,
            result.valid ? "Valid" : "Invalid",
            result.listing_status || "Not available",
            result.state || "Not available",
            result.year || "Not available",
            result.company_type || "Not available",
            (result.errors || []).join("; "),
            (result.warnings || []).join("; ")

        ]);

        // Protect CSV values and spreadsheet formulas
        function escapeCSV(value) {

            let text = String(value ?? "");

            if (/^[=+\-@\t\r]/.test(text)) {
                text = "'" + text;
            }

            return '"' + text.replace(/"/g, '""') + '"';

        }

        const csvContent = [
            headers.map(escapeCSV).join(","),
            ...rows.map(row =>
                row.map(escapeCSV).join(",")
            )
        ].join("\r\n");

        const blob = new Blob(
            ["\uFEFF" + csvContent],
            { type: "text/csv;charset=utf-8;" }
        );

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;
        link.download = "FileSure_Validation_Results.csv";

        document.body.appendChild(link);

        link.click();

        link.remove();

        URL.revokeObjectURL(url);

        showMessage(
            "CSV downloaded successfully!",
            "success"
        );

    });

});
