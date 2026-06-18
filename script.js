const toggle = document.querySelector(".menu-toggle");
const menu = document.querySelector(".nav-links");
const navLinks = document.querySelectorAll(".nav-links a");
const filters = document.querySelectorAll(".filter");
const cards = document.querySelectorAll(".place-card");

toggle.addEventListener("click", () => {
  const isOpen = menu.classList.toggle("open");
  toggle.setAttribute("aria-expanded", String(isOpen));
});

navLinks.forEach((link) => {
  link.addEventListener("click", () => {
    menu.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
  });
});

filters.forEach((button) => {
  button.addEventListener("click", () => {
    const selected = button.dataset.filter;

    filters.forEach((item) => item.classList.remove("active"));
    button.classList.add("active");

    cards.forEach((card) => {
      const shouldShow = selected === "todos" || card.dataset.category === selected;
      card.classList.toggle("is-hidden", !shouldShow);
    });
  });
});

const sections = [...document.querySelectorAll("section[id], footer[id]")];

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;

      navLinks.forEach((link) => {
        const isActive = link.getAttribute("href") === `#${entry.target.id}`;
        link.classList.toggle("active", isActive);
      });
    });
  },
  { rootMargin: "-35% 0px -55% 0px" }
);

sections.forEach((section) => observer.observe(section));

// ========================================
// VALIDACIÓN Y ENVÍO DEL FORMULARIO DE CONTACTO
// ========================================
const contactForm = document.getElementById("contact-form");

if (contactForm) {
  contactForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Obtener valores del formulario y validar
    const nombre = document.getElementById("nombre").value.trim();
    const correo = document.getElementById("correo").value.trim();
    const mensaje = document.getElementById("mensaje").value.trim();

    // Validación básica del cliente
    if (!nombre || !correo || !mensaje) {
      alert("Por favor, completa todos los campos del formulario.");
      return;
    }

    // Validación del formato de correo electrónico
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(correo)) {
      alert("Por favor, ingresa un correo electrónico válido.");
      return;
    }

    // Envío del formulario al servidor
    try {
      const response = await fetch("/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          nombre: nombre,
          correo: correo,
          mensaje: mensaje,
        }),
      });

      const result = await response.json();
      const message = result && result.message ? result.message : "Ocurrió un error al enviar el mensaje. Inténtalo nuevamente.";

      if (response.ok && result.success) {
        // Mensaje de éxito
        alert("Tu mensaje ha sido enviado correctamente.");
        // Limpiar el formulario
        contactForm.reset();
      } else {
        // Mensaje de error
        alert(message);
      }
    } catch (error) {
      console.error("Error al enviar el formulario:", error);
      alert("Ocurrió un error al enviar el mensaje. Inténtalo nuevamente.");
    }
  });
}
