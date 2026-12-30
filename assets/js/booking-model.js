"use strict";

// Pure booking rules: no DOM access, so they can be tested with Node.
(function (root) {
  const PHONE = /^\d{10}$/;
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const DAY_NAMES = [
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    "Saturday",
  ];

  const clean = (value) => String(value ?? "").trim();

  function normalisePhone(value) {
    return clean(value).replace(/[\s-]/g, "").replace(/^\+91/, "");
  }

  function isoDate(date) {
    const pad = (n) => String(n).padStart(2, "0");
    return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`;
  }

  // One rule per field: each returns an error message or an empty string.
  const RULES = {
    name: (v) => (v ? "" : "Enter your full name."),
    phone: (v) =>
      PHONE.test(normalisePhone(v)) ? "" : "Enter a 10-digit mobile number.",
    age: (v) =>
      !v || (/^\d{1,3}$/.test(v) && v >= 1 && v <= 120)
        ? ""
        : "Enter an age from 1 to 120.",
    email: (v) => (!v || EMAIL.test(v) ? "" : "Check the email address."),
    date: (v, today, closedDays) => {
      if (!v) return "";
      if (v < today) return "Choose today or a later date.";
      const day = new Date(`${v}T00:00:00`).getDay();
      return closedDays.includes(day)
        ? `We are closed on ${DAY_NAMES[day]}s.`
        : "";
    },
  };

  function validate(data, today, closedDays = []) {
    const errors = {};
    for (const [field, rule] of Object.entries(RULES)) {
      const message = rule(clean(data[field]), today, closedDays);
      if (message) errors[field] = message;
    }
    return errors;
  }

  function message(data) {
    const lines = [
      ["Name", clean(data.name)],
      ["Age", clean(data.age)],
      ["Phone", normalisePhone(data.phone)],
      ["Email", clean(data.email)],
      ["Service", clean(data.service) || "General consultation"],
      ["Preferred date", clean(data.date) || "To be confirmed"],
      ["Concern", clean(data.concern) || "Not specified"],
    ];
    const details = lines
      .filter(([, value]) => value)
      .map(([label, value]) => `${label}: ${value}`);
    return ["Hello Dr. Vishaka! 🙏", "", "New appointment request:", ...details]
      .join("\n");
  }

  function whatsappUrl(number, data) {
    return `https://wa.me/${number}?text=${encodeURIComponent(message(data))}`;
  }

  const api = { normalisePhone, isoDate, validate, message, whatsappUrl };
  if (typeof module !== "undefined") module.exports = api;
  else root.BookingModel = api;
})(this);
