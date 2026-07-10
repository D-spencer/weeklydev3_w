
// ================================
// Community Incident Management System
// JavaScript File
// ================================

document.addEventListener("DOMContentLoaded", function () {

    // ------------------------------
    // Confirm Before Submitting Form
    // ------------------------------

    const form = document.querySelector("form");

    if (form && form.action.includes("/report")) {

        form.addEventListener("submit", function (event) {

            const confirmSubmit = confirm(
                "Are you sure you want to submit this incident report?"
            );

            if (!confirmSubmit) {

                event.preventDefault();

            }

        });

    }

    // ------------------------------
    // Auto Hide Flash Messages
    // ------------------------------

    const successMessage = document.querySelector(".success-message");

    const errorMessage = document.querySelector(".error-message");

    if (successMessage) {

        setTimeout(function () {

            successMessage.style.display = "none";

        }, 3000);

    }

    if (errorMessage) {

        setTimeout(function () {

            errorMessage.style.display = "none";

        }, 3000);

    }

    // ------------------------------
    // Confirm Delete Incident
    // ------------------------------

    const deleteLinks = document.querySelectorAll("a[href*='/delete/']");

    deleteLinks.forEach(function (link) {

        link.addEventListener("click", function (event) {

            const answer = confirm(
                "Do you really want to delete this incident?"
            );

            if (!answer) {

                event.preventDefault();

            }

        });

    });

    // ------------------------------
    // Highlight Active Navigation
    // ------------------------------

    const currentPage = window.location.pathname;

    const navLinks = document.querySelectorAll("nav a");

    navLinks.forEach(function (link) {

        if (link.getAttribute("href") === currentPage) {

            link.style.color = "#F39C12";

        }

    });

});
