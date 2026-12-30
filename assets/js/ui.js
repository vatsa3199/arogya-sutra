"use strict";

// Page behaviour unrelated to booking: menu, copy button and 3D tilt.
(function () {
  function setUpMenu() {
    const toggle = document.querySelector(".menu-toggle");
    const menu = document.getElementById("menu");
    const setOpen = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      menu.classList.toggle("open", open);
    };
    document.documentElement.classList.add("js");
    toggle.addEventListener("click", () =>
      setOpen(toggle.getAttribute("aria-expanded") !== "true"),
    );
    menu.addEventListener("click", (event) => {
      if (event.target.closest("a")) setOpen(false);
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") setOpen(false);
    });
  }

  function setUpCopy() {
    for (const button of document.querySelectorAll("[data-copy]")) {
      const source = document.getElementById(button.dataset.copy);
      button.addEventListener("click", () => {
        navigator.clipboard.writeText(source.textContent).then(
          () => (button.textContent = "UPI ID copied"),
          () => (button.textContent = "Press and hold the ID to copy it"),
        );
      });
    }
  }

  // Leans an element towards the pointer. The angles are read by the CSS.
  function tilt(target, area, degrees) {
    area.addEventListener("pointermove", (event) => {
      const box = area.getBoundingClientRect();
      const x = (event.clientX - box.left) / box.width - 0.5;
      const y = (event.clientY - box.top) / box.height - 0.5;
      target.style.setProperty("--tilt-x", `${(-y * degrees).toFixed(2)}deg`);
      target.style.setProperty("--tilt-y", `${(x * degrees).toFixed(2)}deg`);
    });
    area.addEventListener("pointerleave", () => {
      target.style.removeProperty("--tilt-x");
      target.style.removeProperty("--tilt-y");
    });
  }

  function setUpTilt() {
    const allowed = window.matchMedia(
      "(hover: hover) and (prefers-reduced-motion: no-preference)",
    );
    if (!allowed.matches) return;
    for (const target of document.querySelectorAll("[data-tilt]")) {
      const area = target.closest("[data-tilt-area]");
      tilt(target, area || target, area ? 24 : 8);
    }
  }

  setUpMenu();
  setUpCopy();
  setUpTilt();
})();
