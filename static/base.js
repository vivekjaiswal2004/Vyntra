function saveJob(button) {
  if (button.textContent.includes("Save")) {
    button.textContent = "✔ Saved";
    alert("Job saved successfully!");
  } else {
    button.textContent = "💾 Save Job";
    alert("Job removed from saved list.");
  }
}