// ==============================
// MAIN JS - HOSPITAL SYSTEM
// ==============================

document.addEventListener("DOMContentLoaded", () => {

    console.log("System Loaded ✅");




    // ==============================
    // 🔍 TABLE SEARCH FUNCTION
    // ==============================
    window.searchTable = function(inputId, tableId) {
        let input = document.getElementById(inputId);
        let filter = input.value.toLowerCase();
        let table = document.getElementById(tableId);
        let rows = table.getElementsByTagName("tr");

        for (let i = 1; i < rows.length; i++) {
            let rowText = rows[i].innerText.toLowerCase();
            rows[i].style.display = rowText.includes(filter) ? "" : "none";
        }
    };

    // ==============================
    // ❌ DELETE CONFIRMATION
    // ==============================
    window.confirmDelete = function(type) {
        return confirm(`Are you sure you want to delete this ${type}?`);
    };

    // ==============================
    // 🧠 FORM VALIDATION
    // ==============================
    document.querySelectorAll("form").forEach(form => {
        form.addEventListener("submit", (e) => {
            let inputs = form.querySelectorAll("input[required]");
            let valid = true;

            inputs.forEach(input => {
                if (input.value.trim() === "") {
                    valid = false;
                    input.style.border = "2px solid red";
                } else {
                    input.style.border = "1px solid #ccc";
                }
            });

            if (!valid) {
                e.preventDefault();
                showToast("Please fill all required fields!");
            }
        });
    });

    // ==============================
    // 🎴 CARD CLICK ANIMATION
    // ==============================
    document.querySelectorAll(".card-box").forEach(card => {
        card.addEventListener("click", () => {
            card.style.transform = "scale(0.95)";
            setTimeout(() => {
                card.style.transform = "scale(1)";
            }, 150);
        });
    });

    // ==============================
    // 🔔 TOAST MESSAGE FUNCTION
    // ==============================
    function showToast(message) {
        let toast = document.createElement("div");

        toast.innerText = message;
        toast.style.position = "fixed";
        toast.style.bottom = "20px";
        toast.style.right = "20px";
        toast.style.background = "#333";
        toast.style.color = "#fff";
        toast.style.padding = "10px 20px";
        toast.style.borderRadius = "5px";
        toast.style.zIndex = "1000";

        document.body.appendChild(toast);

        setTimeout(() => {
            toast.remove();
        }, 3000);
    }

    // ==============================
    // 🎯 SUCCESS MESSAGE (OPTIONAL)
    // ==============================
    if (window.location.search.includes("success")) {
        showToast("Operation completed successfully!");
    }

});

