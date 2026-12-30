"use strict";

// Connects the booking form to BookingModel.
(function () {
  const model = window.BookingModel;
  const form = document.getElementById("booking-form");
  const ready = document.getElementById("booking-ready");
  const today = () => model.isoDate(new Date());

  const closedDays = form.dataset.closedDays
    .split(",")
    .filter(Boolean)
    .map(Number);

  form.elements.date.min = today();

  function showErrors(errors) {
    let first = null;
    for (const field of form.querySelectorAll("[aria-describedby]")) {
      const message = errors[field.name] || "";
      field.setAttribute("aria-invalid", String(Boolean(message)));
      document.getElementById(`${field.name}-error`).textContent = message;
      if (message) first = first || field;
    }
    if (first) first.focus();
    return !first;
  }

  function showReady(visible) {
    ready.hidden = !visible;
    form.hidden = visible;
    (visible ? ready : form.elements.name).focus();
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    if (!showErrors(model.validate(data, today(), closedDays))) return;
    document.getElementById("booking-preview").textContent = model.message(data);
    document.getElementById("booking-send").href = model.whatsappUrl(
      form.dataset.whatsapp,
      data,
    );
    showReady(true);
  });

  document
    .getElementById("booking-edit")
    .addEventListener("click", () => showReady(false));

  for (const link of document.querySelectorAll("[data-service]")) {
    link.addEventListener("click", () => {
      ready.hidden = true;
      form.hidden = false;
      form.elements.service.value = link.dataset.service;
    });
  }
})();
