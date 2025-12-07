function toggleFields() {
  let role = document.getElementById("role").value;

  if (role === "student" || role === "teacher" || role === "hod") {
    document.getElementById("branchField").style.display = "block";
  } else {
    document.getElementById("branchField").style.display = "none";
  }

  if (role === "student" || role ==="teacher") {
    document.getElementById("sectionField").style.display = "block";
  } else {
    document.getElementById("sectionField").style.display = "none";
  }
}
document.addEventListener("DOMContentLoaded", toggleFields);
