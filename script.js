const inputs = document.querySelectorAll("input");
const progress = document.getElementById("progress");

inputs.forEach(input => {
    input.addEventListener("input", updateProgress);
});

function updateProgress() {
    let filled = 0;

    inputs.forEach(input => {
        if (input.value !== "") filled++;
    });

    let percent = (filled / inputs.length) * 100;
    progress.style.width = percent + "%";
}

/* Optional Validation */
document.getElementById("form").addEventListener("submit", function(e) {
    let valid = true;

    inputs.forEach(input => {
        if (input.value === "") {
            valid = false;
            input.style.border = "2px solid red";
        }
    });

    if (!valid) {
        e.preventDefault();
        alert("Please fill all fields!");
    }
});