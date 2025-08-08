// Save Job Button Function
function saveJob(button) {
  button.innerText = "✅ Saved";
  button.disabled = true;

  // Optional: Show a popup alert
  alert("Job saved successfully!");
}

// Remove Job Button Function
function removeJob(button) {
  button.innerText = "❌ Removed";
  button.disabled = true;

  // Optional: Show a popup alert
  alert("Job removed from saved list.");
}