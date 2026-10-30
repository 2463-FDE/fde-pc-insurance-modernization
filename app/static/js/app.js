document.documentElement.classList.add("js");

for (const button of document.querySelectorAll("[data-disclosure-button]")) {
  const target = document.getElementById(button.dataset.disclosureButton);
  if (!target) continue;
  button.addEventListener("click", () => {
    const willOpen = target.hidden;
    target.hidden = !willOpen;
    button.setAttribute("aria-expanded", String(willOpen));
    if (willOpen) target.querySelector("input, select, textarea")?.focus();
  });
}

for (const form of document.querySelectorAll("[data-progressive-form]")) {
  form.addEventListener("submit", () => {
    const submit = form.querySelector("button[type='submit']");
    if (!submit) return;
    submit.setAttribute("aria-busy", "true");
    submit.classList.add("is-loading");
    submit.disabled = true;
  });
}
