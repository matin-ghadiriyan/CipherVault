
"use strict";

document.addEventListener("DOMContentLoaded", () => {
    const backButton = document.querySelector('[data-action="back"]');
    const reloadButton = document.querySelector('[data-action="reload"]');

    if (backButton) {
        backButton.addEventListener("click", () => {
            if (window.history.length > 1) {
                window.history.back();
            }
        });
    }

    if (reloadButton) {
        reloadButton.addEventListener("click", () => {
            window.location.reload();
        });
    }
});
