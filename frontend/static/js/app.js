const clock = document.getElementById("clock");
if (clock) {
  setInterval(() => {
    clock.textContent = new Date().toLocaleTimeString();
  }, 1000);
}
console.log("DEBUG: engineering docs still exposed in dev mode");
