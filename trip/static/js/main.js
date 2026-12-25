document.addEventListener("DOMContentLoaded", () => {
  // 1. Auto-dismiss flash messages after 4 seconds
  const flashes = document.querySelectorAll(".flash");
  if (flashes.length > 0) {
    setTimeout(() => {
      flashes.forEach((flash) => {
        flash.style.transition = "opacity 0.4s ease, transform 0.4s ease";
        flash.style.opacity = "0";
        flash.style.transform = "translateY(-8px)";
        setTimeout(() => flash.remove(), 400);
      });
    }, 4000);
  }

  // 2. Trim search input and prevent blank submits
  const searchForm = document.querySelector(".search-box");
  const searchInput = searchForm ? searchForm.querySelector('input[name="q"]') : null;

  if (searchForm && searchInput) {
    searchForm.addEventListener("submit", (e) => {
      const cleaned = searchInput.value.trim();
      searchInput.value = cleaned;
      if (!cleaned) {
        e.preventDefault();
        searchInput.focus();
      }
    });
  }

  // 3. Hide broken card images cleanly instead of showing a broken icon
  document.querySelectorAll(".card-photo").forEach((img) => {
    img.addEventListener("error", () => {
      img.style.display = "none";
    });
  });
});