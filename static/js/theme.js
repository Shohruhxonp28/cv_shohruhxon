// Theme loader script - executed in head to prevent styling flashes (FOUC)

(function () {
    const savedTheme = localStorage.getItem('sx-portfolio-theme');
    const systemTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    const activeTheme = savedTheme || systemTheme;
    
    document.documentElement.setAttribute('data-theme', activeTheme);
})();
