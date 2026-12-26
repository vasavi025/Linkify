/* =========================================================
   Django URL Shortener - Custom JavaScript
   ========================================================= */

document.addEventListener('DOMContentLoaded', function () {
    // Handle "Copy URL" buttons on the dashboard
    const copyButtons = document.querySelectorAll('.copy-btn');

    copyButtons.forEach(function (button) {
        button.addEventListener('click', function () {
            const targetId = button.getAttribute('data-copy-target');
            const targetEl = document.getElementById(targetId);
            if (!targetEl) return;

            const textToCopy = targetEl.textContent.trim();

            navigator.clipboard.writeText(textToCopy).then(function () {
                const originalHTML = button.innerHTML;
                button.innerHTML = '<i class="bi bi-check2"></i> Copied!';
                button.classList.remove('btn-outline-primary');
                button.classList.add('btn-success');

                setTimeout(function () {
                    button.innerHTML = originalHTML;
                    button.classList.remove('btn-success');
                    button.classList.add('btn-outline-primary');
                }, 1500);
            }).catch(function (err) {
                console.error('Could not copy text: ', err);
                alert('Failed to copy. Please copy manually: ' + textToCopy);
            });
        });
    });

    // Auto-dismiss alert messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) {
                bsAlert.close();
            }
        }, 5000);
    });
});
