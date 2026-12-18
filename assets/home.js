const filters = document.querySelectorAll("[data-filter]");
for (const button of filters) {
  button.addEventListener("click", () => {
    for (const filter of filters) filter.setAttribute("aria-pressed", String(button === filter));
    for (const paper of document.querySelectorAll("[data-unselected]")) {
      paper.hidden = button.dataset.filter === "selected";
    }
  });
}

for (const button of document.querySelectorAll("button[aria-controls]")) {
  const target = document.getElementById(button.getAttribute("aria-controls"));
  button.addEventListener("click", () => {
    target.hidden = !target.hidden;
    button.setAttribute("aria-expanded", String(!target.hidden));
    if (button.classList.contains("publication-tldr-toggle")) {
      button.textContent = target.hidden ? "show more" : "show less";
    }
  });
}

const backTop = document.querySelector(".back-top");
window.addEventListener("scroll", () => {
  backTop.hidden = window.scrollY < 300;
});
backTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
