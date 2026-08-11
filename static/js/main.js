// Main UI Interactions & Animations

document.addEventListener('DOMContentLoaded', () => {
    // 1. Theme Toggle Controls
    const themeToggleBtn = document.getElementById('theme-toggle-btn');
    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
            
            document.documentElement.setAttribute('data-theme', nextTheme);
            localStorage.setItem('sx-portfolio-theme', nextTheme);
        });
    }

    // 2. Mobile Menu Interactions
    const menuToggleBtn = document.getElementById('mobile-menu-toggle');
    const navMenu = document.getElementById('nav-menu-wrapper');
    if (menuToggleBtn && navMenu) {
        menuToggleBtn.addEventListener('click', () => {
            const isExpanded = menuToggleBtn.getAttribute('aria-expanded') === 'true';
            menuToggleBtn.setAttribute('aria-expanded', !isExpanded);
            navMenu.classList.toggle('is-open');
            document.body.classList.toggle('nav-lock-scroll');
        });
    }

    // 3. Scroll Reveal Animations (Intersection Observer)
    const revealElements = document.querySelectorAll('.reveal');
    if ('IntersectionObserver' in window && revealElements.length > 0) {
        // Respect prefers-reduced-motion
        const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        
        if (!prefersReducedMotion) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('active');
                        // Optional: unobserve once revealed
                        observer.unobserve(entry.target);
                    }
                });
            }, {
                threshold: 0.1,
                rootMargin: '0px 0px -50px 0px'
            });

            revealElements.forEach((el) => observer.observe(el));
        } else {
            // Instantly show everything if motion is disabled
            revealElements.forEach((el) => el.classList.add('active'));
        }
    }

    // 4. Mock Terminal Typewriter Simulator
    const terminalTextElement = document.getElementById('terminal-typewriter');
    if (terminalTextElement) {
        const textToType = terminalTextElement.getAttribute('data-text') || "python manage.py runserver";
        let index = 0;
        
        function typeChar() {
            if (index < textToType.length) {
                terminalTextElement.textContent += textToType.charAt(index);
                index++;
                setTimeout(typeChar, 100);
            }
        }
        
        // Start typing after short delay
        setTimeout(typeChar, 1000);
    }
});
