document.addEventListener("DOMContentLoaded", () => {
    // --- 1. MOBILE MENU LOGIC ---
    const menuIcon = document.getElementById("menu-icon");
    const navLinks = document.getElementById("nav-links");
    const links = document.querySelectorAll(".nav-links a");

    // Toggle the 'active' class to show/hide the menu on mobile
    if (menuIcon) {
        menuIcon.addEventListener("click", () => {
            navLinks.classList.toggle("active");
        });
    }

    // Close the menu automatically when a link is clicked
    links.forEach(link => {
        link.addEventListener("click", () => {
            navLinks.classList.remove("active");
        });
    });

    // --- 2. SKILL BARS ANIMATION ---
    // This uses an IntersectionObserver to trigger the animation only when visible
    const skillBars = document.querySelectorAll(".bar-fill");

    const animateSkills = (entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const bar = entry.target;
                const percentage = bar.getAttribute("data-percent");
                bar.style.width = percentage + "%";
                // Once it animates, we don't need to observe it anymore
                observer.unobserve(bar);
            }
        });
    };

    const skillObserver = new IntersectionObserver(animateSkills, {
        threshold: 0.5 // Trigger when 50% of the bar is visible
    });

    skillBars.forEach(bar => {
        skillObserver.observe(bar);
    });

    // --- 3. DYNAMIC NAVBAR SCROLL EFFECT ---
    // Adds a shadow/border-bottom after the user scrolls down
    const navbar = document.getElementById("navbar");
    window.addEventListener("scroll", () => {
        if (window.scrollY > 50) {
            navbar.style.boxShadow = "0 10px 30px rgba(0, 0, 0, 0.3)";
        } else {
            navbar.style.boxShadow = "none";
        }
    });
});