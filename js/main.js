(() => {
  "use strict";
  const body = document.body;
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".primary-nav");

  const closeMenu = () => {
    body.classList.remove("menu-open");
    toggle?.setAttribute("aria-expanded", "false");
    toggle?.setAttribute("aria-label", "Abrir menu");
  };

  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const isOpen = body.classList.toggle("menu-open");
      toggle.setAttribute("aria-expanded", String(isOpen));
      toggle.setAttribute("aria-label", isOpen ? "Fechar menu" : "Abrir menu");
    });
    nav.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") closeMenu();
    });
    document.addEventListener("click", (event) => {
      if (body.classList.contains("menu-open") && !event.target.closest(".site-header")) closeMenu();
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 768) closeMenu();
    });
  }


  // Parallax decorativo: apenas as camadas de fundo se movimentam.
  const parallaxItems = Array.from(document.querySelectorAll("[data-parallax]"));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let parallaxFrame = null;
  let parallaxActive = false;

  const updateParallax = () => {
    parallaxFrame = null;

    if (reduceMotion.matches) {
      parallaxItems.forEach((item) => { item.style.transform = "none"; });
      return;
    }

    const mobileFactor = window.innerWidth <= 768 ? 0.38 : 1;
    const viewportCenter = window.innerHeight / 2;

    parallaxItems.forEach((item) => {
      const scene = item.closest(".parallax-scene");
      if (!scene) return;

      const rect = scene.getBoundingClientRect();
      if (rect.bottom < -100 || rect.top > window.innerHeight + 100) return;

      const sceneCenter = rect.top + rect.height / 2;
      const distance = sceneCenter - viewportCenter;
      const depth = Number(item.dataset.parallax) || 0.1;
      const offset = Math.max(-72, Math.min(72, -distance * depth * mobileFactor));
      item.style.transform = `translate3d(0, ${offset.toFixed(1)}px, 0)`;
    });
  };

  const requestParallaxUpdate = () => {
    if (parallaxFrame === null) {
      parallaxFrame = window.requestAnimationFrame(updateParallax);
    }
  };

  const startParallax = () => {
    if (parallaxActive || reduceMotion.matches) return;
    parallaxActive = true;
    window.addEventListener("scroll", requestParallaxUpdate, { passive: true });
    window.addEventListener("resize", requestParallaxUpdate, { passive: true });
    requestParallaxUpdate();
  };

  const stopParallax = () => {
    if (parallaxActive) {
      window.removeEventListener("scroll", requestParallaxUpdate);
      window.removeEventListener("resize", requestParallaxUpdate);
      parallaxActive = false;
    }
    if (parallaxFrame !== null) {
      window.cancelAnimationFrame(parallaxFrame);
      parallaxFrame = null;
    }
    parallaxItems.forEach((item) => { item.style.transform = "none"; });
  };

  if (parallaxItems.length) {
    const syncParallaxPreference = () => {
      if (reduceMotion.matches) stopParallax();
      else startParallax();
    };

    if (typeof reduceMotion.addEventListener === "function") {
      reduceMotion.addEventListener("change", syncParallaxPreference);
    } else if (typeof reduceMotion.addListener === "function") {
      reduceMotion.addListener(syncParallaxPreference);
    }

    syncParallaxPreference();
  }

  const year = document.querySelector("[data-current-year]");
  if (year) year.textContent = String(new Date().getFullYear());
})();