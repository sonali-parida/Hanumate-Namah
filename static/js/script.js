// Get the current year from the computer.

const currentYear = new Date().getFullYear();

// Find the HTML element with the ID "year".

const yearElement = document.getElementById("year");

// Display the current year.

yearElement.textContent = currentYear;