
async function addStudent() {
    let student = {
        name: document.getElementById("name").value,
        roll: document.getElementById("roll").value,
        dept: document.getElementById("dept").value
    };

    let response = await fetch("/add", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(student)
    });

    if (response.ok) {
        alert("Student Added Successfully!");
        loadStudents();
    }
}

async function loadStudents() {
    let response = await fetch("/students");
    let students = await response.json();

    document.getElementById("list").innerHTML =
        students.map(s =>
            `<li>${s.name} - ${s.roll} - ${s.dept}</li>`
        ).join("");
}

loadStudents();
