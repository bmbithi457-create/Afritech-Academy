
/* ==============================
   AfriTech Academy - Base JS
   Global JavaScript (ALL PAGES)
================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* ==============================
       1. FLASH MESSAGES AUTO HIDE
    ============================== */
    const flashes = document.querySelectorAll(".flash");

    if (flashes.length > 0) {
        flashes.forEach(flash => {
            setTimeout(() => {
                flash.style.opacity = "0";
                flash.style.transform = "translateY(-10px)";
                flash.style.transition = "0.5s ease";

                setTimeout(() => {
                    flash.remove();
                }, 500);

            }, 3000); // 3 seconds
        });
    }

    /* ==============================
       2. ACTIVE NAV LINK HIGHLIGHT
    ============================== */
    const navLinks = document.querySelectorAll(".nav-links a");

    navLinks.forEach(link => {
        if (link.href === window.location.href) {
            link.classList.add("active");
        }
    });

});

/* ==============================
   3. TOGGLE PASSWORD (LOGIN PAGE)
============================== */
function togglePassword() {
    const passwordInput = document.getElementById("password");

    if (!passwordInput) return;

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
    } else {
        passwordInput.type = "password";
    }
} 