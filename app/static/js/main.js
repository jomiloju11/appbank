// Apple-like simple modal logic
function showModal(message) {
    let modal = document.getElementById('appleModal');
    let modalMsg = document.getElementById('appleModalMsg');
    modalMsg.textContent = message;
    modal.style.display = 'flex';
}
function hideModal() {
    document.getElementById('appleModal').style.display = 'none';
}
document.addEventListener('DOMContentLoaded', function() {
    // Modal close event
    let modal = document.getElementById('appleModal');
    if (modal) modal.onclick = function(e) {
        if (e.target === modal) hideModal();
    };
    let closeBtn = document.getElementById('appleModalClose');
    if (closeBtn) closeBtn.onclick = hideModal;

    // Reminder logic (gentle nudge after 20s, only once per session)
    if (!sessionStorage.getItem('expenseRemind')) {
        setTimeout(() => {
            showModal("Don’t forget to log your expenses today! 💸");
            if (Notification && Notification.permission === "granted") {
                new Notification("Daily Reminder", {
                    body: "Don’t forget to log your expenses today!",
                    icon: "/static/apple-icon.png"
                });
            }
            sessionStorage.setItem('expenseRemind', '1');
        }, 20000);
    }

    // Web Notification permission
    if (window.Notification && Notification.permission !== "granted") {
        Notification.requestPermission();
    }

    // Light/dark mode toggle logic
    const modeBtn = document.getElementById('modeToggle');
    if (modeBtn) {
        modeBtn.onclick = function() {
            const html = document.documentElement;
            if (html.getAttribute('data-theme') === 'dark') {
                html.setAttribute('data-theme', 'light');
                localStorage.setItem('theme', 'light');
            } else {
                html.setAttribute('data-theme', 'dark');
                localStorage.setItem('theme', 'dark');
            }
        };
    }
    // Set theme on load
    function setThemeFromPref() {
        let theme = localStorage.getItem('theme');
        if (!theme) {
            theme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
        }
        document.documentElement.setAttribute('data-theme', theme);
    }
    setThemeFromPref();
});