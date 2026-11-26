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

    // 5. Matrix Binary (0/1) Rain Background
    const matrixCanvas = document.getElementById('matrix-bg');
    if (matrixCanvas) {
        const ctx = matrixCanvas.getContext('2d');
        const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        const binaryChars = ['0', '1'];
        const fontSize = 16;
        let width = 0;
        let height = 0;
        let drops = [];
        let speeds = [];
        let progress = [];
        let prevChars = [];
        let lastFrameTime = 0;
        const frameInterval = 45; // ~22fps for classic Matrix rain pacing

        function getThemeColors() {
            const isLight = document.documentElement.getAttribute('data-theme') === 'light';
            return isLight
                ? {
                    fade: 'rgba(247, 249, 250, 0.14)',
                    base: '#f7f9fa',
                    trail: '#059669',
                    head: '#064e3b',
                }
                : {
                    fade: 'rgba(10, 11, 13, 0.08)',
                    base: '#0a0b0d',
                    trail: '#00ff66',
                    head: '#d9ffea',
                };
        }

        function initMatrix() {
            const dpr = Math.min(window.devicePixelRatio || 1, 2);
            width = window.innerWidth;
            height = window.innerHeight;

            matrixCanvas.width = Math.floor(width * dpr);
            matrixCanvas.height = Math.floor(height * dpr);
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

            const columns = Math.ceil(width / fontSize);
            drops = new Array(columns);
            speeds = new Array(columns);
            progress = new Array(columns);
            prevChars = new Array(columns);

            for (let i = 0; i < columns; i++) {
                drops[i] = Math.floor(Math.random() * -(height / fontSize));
                speeds[i] = 0.65 + Math.random() * 0.7;
                progress[i] = 0;
                prevChars[i] = '';
            }

            const colors = getThemeColors();
            ctx.fillStyle = colors.base;
            ctx.fillRect(0, 0, width, height);
            ctx.font = `700 ${fontSize}px "Space Mono", monospace`;
        }

        function drawMatrixFrame() {
            const colors = getThemeColors();
            ctx.fillStyle = colors.fade;
            ctx.fillRect(0, 0, width, height);
            ctx.font = `700 ${fontSize}px "Space Mono", monospace`;

            for (let i = 0; i < drops.length; i++) {
                progress[i] += speeds[i];
                if (progress[i] < 1) continue;
                progress[i] -= 1;

                const x = i * fontSize;
                const prevRow = drops[i] - 1;
                if (prevRow >= 0 && prevChars[i]) {
                    ctx.fillStyle = colors.trail;
                    ctx.fillText(prevChars[i], x, prevRow * fontSize);
                }

                if (drops[i] >= 0) {
                    const char = binaryChars[(Math.random() * 2) | 0];
                    ctx.fillStyle = colors.head;
                    ctx.fillText(char, x, drops[i] * fontSize);
                    prevChars[i] = char;
                }

                drops[i] += 1;
                if (drops[i] * fontSize > height && Math.random() > 0.975) {
                    drops[i] = Math.floor(Math.random() * -12);
                    speeds[i] = 0.65 + Math.random() * 0.7;
                    prevChars[i] = '';
                }
            }
        }

        function animateMatrix(timestamp) {
            if (!document.hidden && timestamp - lastFrameTime >= frameInterval) {
                drawMatrixFrame();
                lastFrameTime = timestamp;
            }
            window.requestAnimationFrame(animateMatrix);
        }

        initMatrix();
        window.addEventListener('resize', initMatrix);

        if (themeToggleBtn) {
            themeToggleBtn.addEventListener('click', () => {
                const colors = getThemeColors();
                ctx.fillStyle = colors.base;
                ctx.fillRect(0, 0, width, height);
            });
        }

        if (prefersReducedMotion) {
            for (let step = 0; step < 30; step++) {
                drawMatrixFrame();
            }
        } else {
            window.requestAnimationFrame(animateMatrix);
        }
    }
});
