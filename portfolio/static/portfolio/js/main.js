(function () {
    const root = document.documentElement;
    const themeButton = document.querySelector(".theme-toggle");
    const menuToggle = document.querySelector(".menu-toggle");
    const nav = document.querySelector(".nav-links");
    const storedTheme = localStorage.getItem("portfolio-theme");

    function setTheme(theme) {
        root.dataset.theme = theme;
        localStorage.setItem("portfolio-theme", theme);
        if (themeButton) {
            themeButton.textContent = theme === "dark" ? "\uD83C\uDF19" : "\u2600";
            themeButton.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
        }
    }

    setTheme(storedTheme || root.dataset.theme || "light");

    if (themeButton) {
        themeButton.addEventListener("click", function () {
            setTheme(root.dataset.theme === "dark" ? "light" : "dark");
        });
    }

    if (menuToggle && nav) {
        menuToggle.addEventListener("click", function (event) {
            event.preventDefault();
            const isOpen = nav.classList.toggle("open");
            nav.classList.toggle("active", isOpen);
            menuToggle.classList.toggle("active", isOpen);
            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });

        nav.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", function () {
                nav.classList.remove("open", "active");
                menuToggle.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            });
        });

        window.addEventListener("resize", function () {
            if (window.innerWidth > 640) {
                nav.classList.remove("open", "active");
                menuToggle.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            }
        });
    }

    const marqueeContainer = document.querySelector(".project-marquee");
    const marqueeControls = document.querySelectorAll(".marquee-control");

    if (marqueeControls.length && marqueeContainer) {
        marqueeControls.forEach(function (button) {
            button.addEventListener("click", function () {
                const direction = button.getAttribute("data-direction");
                const amount = Math.min(360, marqueeContainer.clientWidth * 0.85);
                marqueeContainer.scrollBy({
                    left: direction === "right" ? amount : -amount,
                    behavior: "smooth"
                });
            });
        });
    }

    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");

                if (entry.target.classList.contains("bar-fill")) {
                    entry.target.style.width = entry.target.getAttribute("data-percent") + "%";
                }
            } else if (!entry.target.classList.contains("bar-fill")) {
                entry.target.classList.remove("visible");
            }
        });
    }, { threshold: 0.12 });

    document.querySelectorAll(".reveal").forEach(function (item) {
        observer.observe(item);
    });

    document.querySelectorAll(".bar-fill").forEach(function (bar) {
        bar.style.width = "0";
        observer.observe(bar);
    });
}());
