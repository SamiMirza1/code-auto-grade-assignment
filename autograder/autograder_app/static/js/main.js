// Main JavaScript for Auto-Grader

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips and other UI elements
    initializeUI();
    initializeEventListeners();
});

/**
 * Initialize UI components
 */
function initializeUI() {
    // Add smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
}

/**
 * Initialize event listeners
 */
function initializeEventListeners() {
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', validateForm);
    });

    // Code editor enhancements
    const codeEditor = document.getElementById('code');
    if (codeEditor) {
        codeEditor.addEventListener('input', updateCharCount);
        codeEditor.addEventListener('keydown', handleCodeEditorKeydown);
    }

    // Assignment filter
    const filterButtons = document.querySelectorAll('.filter-btn');
    filterButtons.forEach(btn => {
        btn.addEventListener('click', filterAssignments);
    });

    // Modal handlers
    initializeModals();
}

/**
 * Validate form before submission
 */
function validateForm(e) {
    const form = e.target;
    const requiredFields = form.querySelectorAll('[required]');
    
    let isValid = true;
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.style.borderColor = 'red';
            isValid = false;
        } else {
            field.style.borderColor = '';
        }
    });

    if (!isValid) {
        e.preventDefault();
        alert('Please fill in all required fields.');
    }

    return isValid;
}

/**
 * Update character count in code editor
 */
function updateCharCount() {
    const codeEditor = document.getElementById('code');
    const charCount = document.getElementById('charCount');
    if (charCount) {
        charCount.textContent = codeEditor.value.length;
    }
}

/**
 * Handle code editor keyboard events
 */
function handleCodeEditorKeydown(e) {
    const textarea = e.target;
    
    // Tab key handling
    if (e.key === 'Tab') {
        e.preventDefault();
        const start = textarea.selectionStart;
        const end = textarea.selectionEnd;
        const value = textarea.value;
        
        textarea.value = value.substring(0, start) + '\t' + value.substring(end);
        textarea.selectionStart = textarea.selectionEnd = start + 1;
    }
}

/**
 * Filter assignments by language/type
 */
function filterAssignments(e) {
    const filter = e.target.dataset.filter;
    const cards = document.querySelectorAll('.assignment-card');
    
    cards.forEach(card => {
        const language = card.dataset.language;
        if (filter === 'all' || language === filter) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

/**
 * Initialize modal dialogs
 */
function initializeModals() {
    // Modal close handlers
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        const closeBtn = modal.querySelector('.modal-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                modal.style.display = 'none';
            });
        }

        // Close on outside click
        window.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.style.display = 'none';
            }
        });
    });
}

/**
 * Submit code via AJAX
 */
function submitCodeAjax(assignmentId) {
    const code = document.getElementById('code').value;
    const submitBtn = document.getElementById('submitBtn');
    
    if (!code.trim()) {
        alert('Please enter some code before submitting.');
        return;
    }

    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Submitting...';

    fetch('/api/submit-code/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({
            assignment_id: assignmentId,
            code: code
        })
    })
    .then(response => response.json())
    .then(data => {
        submitBtn.disabled = false;
        
        if (data.success) {
            showAlert('Code submitted successfully!', 'success');
            displayGradingResults(data);
            setTimeout(() => {
                window.location.reload();
            }, 2000);
        } else {
            showAlert('Error: ' + data.error, 'error');
            submitBtn.innerHTML = '<i class="fas fa-upload"></i> Submit Code';
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showAlert('An error occurred while submitting your code.', 'error');
        submitBtn.disabled = false;
        submitBtn.innerHTML = '<i class="fas fa-upload"></i> Submit Code';
    });
}

/**
 * Display grading results
 */
function displayGradingResults(data) {
    const resultsDiv = document.getElementById('gradingResults');
    if (!resultsDiv) {
        return;
    }

    let resultsHTML = `
        <div class="grading-results">
            <h3>Grading Results</h3>
            <div class="score-display">
                <div class="score-value">${data.score}</div>
                <div class="score-max">/ 100 points</div>
            </div>
    `;

    if (data.test_results && data.test_results.length > 0) {
        resultsHTML += '<div class="test-results">';
        data.test_results.forEach(result => {
            const status = result.passed ? '✓ PASSED' : '✗ FAILED';
            const statusClass = result.passed ? 'passed' : 'failed';
            resultsHTML += `
                <div class="test-result ${statusClass}">
                    <h4>${result.test_name} - ${status}</h4>
                    ${result.error ? `<p class="error">${result.error}</p>` : ''}
                    ${result.output && !result.error ? `<p class="output">${result.output}</p>` : ''}
                </div>
            `;
        });
        resultsHTML += '</div>';
    }

    resultsHTML += '</div>';
    resultsDiv.innerHTML = resultsHTML;
}

/**
 * Show alert message
 */
function showAlert(message, type) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;
    
    const container = document.querySelector('.main-content') || document.body;
    container.insertBefore(alertDiv, container.firstChild);

    // Auto-hide after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

/**
 * Get CSRF token from cookies
 */
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

/**
 * Format code with syntax highlighting
 */
function formatCode(code, language) {
    // This would require a syntax highlighting library like Highlight.js
    // For now, returning the raw code
    return code;
}

/**
 * Download code file
 */
function downloadCode(filename) {
    const code = document.getElementById('code').value;
    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(code));
    element.setAttribute('download', filename);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
}

/**
 * Copy code to clipboard
 */
function copyToClipboard(elementId) {
    const element = document.getElementById(elementId);
    if (!element) return;

    const text = element.innerText || element.value;
    navigator.clipboard.writeText(text).then(() => {
        showAlert('Copied to clipboard!', 'success');
    }).catch(() => {
        showAlert('Failed to copy to clipboard.', 'error');
    });
}

/**
 * Toggle details visibility
 */
function toggleDetails(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.style.display = element.style.display === 'none' ? 'block' : 'none';
    }
}

/**
 * Export analytics data as CSV
 */
function exportAnalyticsCSV() {
    const table = document.querySelector('.analytics-table');
    if (!table) return;

    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const csvRow = [];
        cols.forEach(col => {
            csvRow.push(col.innerText);
        });
        csv.push(csvRow.join(','));
    });

    const csvContent = 'data:text/csv;charset=utf-8,' + csv.join('\n');
    const element = document.createElement('a');
    element.setAttribute('href', encodeURI(csvContent));
    element.setAttribute('download', 'analytics.csv');
    element.click();
}

/**
 * Sort table by column
 */
function sortTable(tableId, columnIndex) {
    const table = document.getElementById(tableId);
    if (!table) return;

    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    
    rows.sort((a, b) => {
        const aValue = a.cells[columnIndex].innerText.toLowerCase();
        const bValue = b.cells[columnIndex].innerText.toLowerCase();
        
        if (!isNaN(aValue) && !isNaN(bValue)) {
            return parseFloat(aValue) - parseFloat(bValue);
        }
        return aValue.localeCompare(bValue);
    });

    rows.forEach(row => tbody.appendChild(row));
}

// Export functions for external use
window.submitCodeAjax = submitCodeAjax;
window.copyToClipboard = copyToClipboard;
window.toggleDetails = toggleDetails;
window.exportAnalyticsCSV = exportAnalyticsCSV;
window.sortTable = sortTable;
window.downloadCode = downloadCode;
