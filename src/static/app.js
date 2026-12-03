document.addEventListener("DOMContentLoaded", () => {
  const button = document.getElementById("generate");
  const card = document.getElementById("expression-card");
  const details = document.getElementById("expression-details");
  const status = document.getElementById("status");
  let previous = null;

  try {
    previous = sessionStorage.getItem("previous-expression");
  } catch {
    // The generator still works when browser storage is unavailable.
  }

  async function fetchExpression() {
    button.disabled = true;
    card.setAttribute("aria-busy", "true");
    status.hidden = false;
    status.textContent = "Loading an expression…";

    try {
      const query = previous ? `?previous=${encodeURIComponent(previous)}` : "";
      const response = await fetch(`/expressions/random${query}`, { cache: "no-store" });
      if (!response.ok) {
        throw new Error("Unable to load an expression");
      }
      const entry = await response.json();

      for (const field of ["language", "expression", "meaning", "explanation", "severity"]) {
        document.getElementById(field).textContent = entry[field];
      }
      document.getElementById("expression").lang = entry.language_code;
      previous = entry.id;
      try {
        sessionStorage.setItem("previous-expression", previous);
      } catch {
        // Keep the previous expression in memory if storage is blocked.
      }
      details.hidden = false;
      status.hidden = true;
    } catch {
      status.textContent = "Could not load an expression. Please try again.";
    } finally {
      button.disabled = false;
      card.setAttribute("aria-busy", "false");
    }
  }

  button.addEventListener("click", fetchExpression);
  fetchExpression();
});
