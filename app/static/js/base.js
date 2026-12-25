
// ==================== MOBILE NAVIGATION ====================

const menuToggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector("#primary-navigation");


function closeMenu() {
    if (!menuToggle || !navigation) {
        return;
    }

    navigation.classList.remove("is-open");
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", "Ø¨Ø§Ø² Ú©Ø±Ø¯Ù† Ù…Ù†Ùˆ");
}


function toggleMenu() {
    if (!menuToggle || !navigation) {
        return;
    }

    const isOpen = navigation.classList.toggle("is-open");

    menuToggle.setAttribute("aria-expanded", String(isOpen));

menuToggle.setAttribute(
        "aria-label",
        isOpen ? menuToggle.dataset.closeLabel : menuToggle.dataset.openLabel
    );
}


if (menuToggle && navigation) {

    menuToggle.addEventListener("click", toggleMenu);

    navigation.querySelectorAll("a").forEach((link) => {

        link.addEventListener("click", closeMenu);

    });


    document.addEventListener("keydown", (event) => {

        if (event.key === "Escape") {
            closeMenu();
        }

    });


    document.addEventListener("click", (event) => {

        const clickedInsideMenu = navigation.contains(event.target);
        const clickedToggle = menuToggle.contains(event.target);

        if (!clickedInsideMenu && !clickedToggle) {
            closeMenu();
        }

    });

}


// ==================== FLASH MESSAGE CLOSING ====================

document.querySelectorAll(".flash-close").forEach((button) => {
    button.addEventListener("click", () => {
        const flash = button.closest(".flash");
        if (flash) {
            flash.remove();
        }
    });
});

// ==================== CURRENT YEAR ====================

const currentYear = document.querySelector("#current-year");

if (currentYear) {
    currentYear.textContent = new Date().getFullYear();
}
