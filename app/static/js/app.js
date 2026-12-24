document.addEventListener("DOMContentLoaded", () => {
  // Footer year
  const yearEl = document.getElementById("year");
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  // Theme toggle
  const toggleBtn = document.getElementById("theme-toggle");
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const isDark = document.documentElement.classList.toggle("dark");
      localStorage.setItem("portfolio-theme", isDark ? "dark" : "light");
    });
  }

  // Project category filter
  const filterBtns = document.querySelectorAll(".filter-btn");
  const projectCards = document.querySelectorAll(".project-card");
  if (filterBtns.length && projectCards.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const selected = btn.getAttribute("data-filter") || "all";
        filterBtns.forEach((b) => {
          b.classList.remove("active");
          b.setAttribute("aria-selected", "false");
        });
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");

        projectCards.forEach((card) => {
          const cat = card.getAttribute("data-category");
          const show = selected === "all" || cat === selected;
          card.classList.toggle("hidden", !show);
        });
      });
    });
  }

  // Copy email button
  const copyBtn = document.getElementById("copy-email");
  if (copyBtn) {
    const defaultLabel = copyBtn.textContent.trim();
    copyBtn.addEventListener("click", async () => {
      const email = copyBtn.getAttribute("data-email") || "";
      try {
        await navigator.clipboard.writeText(email);
        copyBtn.textContent = "Copied!";
        setTimeout(() => {
          copyBtn.textContent = defaultLabel;
        }, 1800);
      } catch {
        copyBtn.textContent = email;
      }
    });
  }
});
