document.getElementById('leaveForm').addEventListener('submit', function(e) {
    let from = document.getElementById('from_date').value;
    let to = document.getElementById('to_date').value;
    let reason = document.getElementById('reason').value.trim();

    if (!from || !to || !reason) {
        alert("Please fill all fields before submitting.");
        e.preventDefault();
        return;
    }

    let fromDate = new Date(from);
    let toDate = new Date(to);
    let today = new Date();
    let currentYear = today.getFullYear();

    if (from > to) {
        alert(" 'From Date' cannot be after 'To Date'.");
        e.preventDefault();
        return;
    }

    if (fromDate < today || toDate < today) {
        alert(" You cannot apply for past dates.");
        e.preventDefault();
        return;
    }

  
    if (fromDate.getFullYear() !== currentYear || toDate.getFullYear() !== currentYear) {
        alert(` You can only apply for leaves within the year ${currentYear}.`);
        e.preventDefault();
    }
});
