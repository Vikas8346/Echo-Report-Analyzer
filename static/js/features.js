/**
 * Features Page Interactive Functionality
 */

// AI Analysis Demo
function showAIDemo() {
    const demoContent = document.getElementById('aiDemoContent');
    
    // Show analyzing state
    demoContent.innerHTML = `
        <div class="text-center analyzing">
            <div class="spinner-border text-primary mb-3" role="status">
                <span class="visually-hidden">Analyzing...</span>
            </div>
            <p class="text-muted">AI is analyzing echo patterns...</p>
        </div>
    `;
    
    // Simulate AI analysis
    setTimeout(() => {
        demoContent.innerHTML = `
            <div class="analysis-results">
                <div class="alert alert-success mb-3">
                    <i class="bi bi-check-circle-fill"></i> Analysis Complete!
                </div>
                
                <div class="analysis-progress mb-4">
                    <h6 class="mb-3">Pattern Recognition</h6>
                    <div class="mb-3">
                        <div class="d-flex justify-content-between mb-1">
                            <span class="small fw-semibold">Cardiac Structure</span>
                            <span class="small text-success">95%</span>
                        </div>
                        <div class="progress">
                            <div class="progress-bar bg-success" style="width: 95%">95%</div>
                        </div>
                    </div>
                    <div class="mb-3">
                        <div class="d-flex justify-content-between mb-1">
                            <span class="small fw-semibold">Valve Function</span>
                            <span class="small text-info">88%</span>
                        </div>
                        <div class="progress">
                            <div class="progress-bar bg-info" style="width: 88%">88%</div>
                        </div>
                    </div>
                    <div>
                        <div class="d-flex justify-content-between mb-1">
                            <span class="small fw-semibold">Chamber Sizes</span>
                            <span class="small text-warning">92%</span>
                        </div>
                        <div class="progress">
                            <div class="progress-bar bg-warning" style="width: 92%">92%</div>
                        </div>
                    </div>
                </div>

                <div class="detected-measurements">
                    <h6 class="mb-3">Detected Measurements</h6>
                    <div class="metric-card">
                        <div class="metric-label">Ejection Fraction (EF)</div>
                        <div class="d-flex justify-content-between align-items-end">
                            <div class="metric-value text-success">60%</div>
                            <div class="metric-status text-success">
                                <i class="bi bi-check-circle-fill"></i> Normal
                            </div>
                        </div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-label">Left Ventricle (LV)</div>
                        <div class="d-flex justify-content-between align-items-end">
                            <div class="metric-value text-primary">5.2 cm</div>
                            <div class="metric-status text-success">
                                <i class="bi bi-check-circle-fill"></i> Normal
                            </div>
                        </div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-label">Left Atrium (LA)</div>
                        <div class="d-flex justify-content-between align-items-end">
                            <div class="metric-value text-primary">3.8 cm</div>
                            <div class="metric-status text-success">
                                <i class="bi bi-check-circle-fill"></i> Normal
                            </div>
                        </div>
                    </div>
                </div>

                <div class="anomaly-detection mt-3">
                    <h6 class="mb-2">
                        <i class="bi bi-shield-check text-success"></i> Anomaly Detection
                    </h6>
                    <div class="alert alert-success mb-0">
                        <strong>No significant anomalies detected.</strong><br>
                        <small>All measurements are within normal reference ranges.</small>
                    </div>
                </div>
            </div>
        `;
    }, 2000);
}

// Generate Sample Report
function generateSampleReport() {
    const reportContent = document.getElementById('reportContent');
    
    // Show generating state
    reportContent.innerHTML = `
        <div class="text-center analyzing">
            <div class="spinner-border text-success mb-3" role="status">
                <span class="visually-hidden">Generating...</span>
            </div>
            <p class="text-muted">Generating personalized report...</p>
        </div>
    `;
    
    // Simulate report generation
    setTimeout(() => {
        reportContent.innerHTML = `
            <div class="sample-report">
                <div class="alert alert-success mb-3">
                    <i class="bi bi-file-earmark-check-fill"></i> Report Generated Successfully!
                </div>

                <div class="report-section">
                    <h6><i class="bi bi-person-fill"></i> Patient Information</h6>
                    <div class="report-data">
                        <span class="report-label">Patient ID:</span>
                        <span class="report-value">DEMO-2025-001</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Report Date:</span>
                        <span class="report-value">${new Date().toLocaleDateString()}</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Analysis Type:</span>
                        <span class="report-value">Echocardiogram</span>
                    </div>
                </div>

                <div class="report-section">
                    <h6><i class="bi bi-activity"></i> Cardiac Function</h6>
                    <div class="report-data">
                        <span class="report-label">Ejection Fraction:</span>
                        <span class="report-value text-success">60% (Normal)</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">LV Systolic Function:</span>
                        <span class="report-value text-success">Normal</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Wall Motion:</span>
                        <span class="report-value text-success">Normal</span>
                    </div>
                </div>

                <div class="report-section">
                    <h6><i class="bi bi-rulers"></i> Chamber Measurements</h6>
                    <div class="report-data">
                        <span class="report-label">Left Ventricle (LV):</span>
                        <span class="report-value">5.2 cm (Normal: 3.9-5.3)</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Left Atrium (LA):</span>
                        <span class="report-value">3.8 cm (Normal: 2.7-4.0)</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Right Ventricle (RV):</span>
                        <span class="report-value">2.6 cm (Normal: 2.0-2.8)</span>
                    </div>
                </div>

                <div class="report-section">
                    <h6><i class="bi bi-diagram-3"></i> Valve Assessment</h6>
                    <div class="report-data">
                        <span class="report-label">Mitral Valve:</span>
                        <span class="report-value text-success">Normal function</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Aortic Valve:</span>
                        <span class="report-value text-success">Normal function</span>
                    </div>
                    <div class="report-data">
                        <span class="report-label">Tricuspid Valve:</span>
                        <span class="report-value text-success">Normal function</span>
                    </div>
                </div>

                <div class="mt-3">
                    <h6 class="mb-2"><i class="bi bi-lightbulb"></i> Clinical Summary</h6>
                    <div class="alert alert-info mb-0">
                        <strong>Overall Assessment:</strong> Normal cardiac structure and function. 
                        All measurements are within expected reference ranges. Continue regular monitoring 
                        and maintain a healthy lifestyle.
                    </div>
                </div>

                <div class="export-buttons">
                    <button class="btn btn-primary" onclick="exportReportPDF()">
                        <i class="bi bi-file-pdf"></i> Export PDF
                    </button>
                    <button class="btn btn-success" onclick="shareReport()">
                        <i class="bi bi-share"></i> Share Report
                    </button>
                    <button class="btn btn-outline-secondary" onclick="printReport()">
                        <i class="bi bi-printer"></i> Print
                    </button>
                </div>
            </div>
        `;
    }, 2000);
}

// Show Progress Demo
let progressChart = null;

function showProgressDemo() {
    const ctx = document.getElementById('progressChart');
    
    if (!ctx) return;
    
    // Destroy existing chart if any
    if (progressChart) {
        progressChart.destroy();
    }
    
    // Create sample data for the last 6 months
    const labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'];
    const efData = [58, 59, 60, 61, 60, 62];
    const lvData = [5.3, 5.2, 5.1, 5.2, 5.1, 5.2];
    
    progressChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Ejection Fraction (%)',
                    data: efData,
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    tension: 0.4,
                    fill: true,
                    yAxisID: 'y'
                },
                {
                    label: 'LV Size (cm)',
                    data: lvData,
                    borderColor: '#6366f1',
                    backgroundColor: 'rgba(99, 102, 241, 0.1)',
                    tension: 0.4,
                    fill: true,
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            interaction: {
                mode: 'index',
                intersect: false
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                },
                title: {
                    display: true,
                    text: '6-Month Cardiac Health Trends',
                    font: {
                        size: 16,
                        weight: 'bold'
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.dataset.label || '';
                            if (label) {
                                label += ': ';
                            }
                            label += context.parsed.y.toFixed(1);
                            if (context.datasetIndex === 0) {
                                label += '%';
                            } else {
                                label += ' cm';
                            }
                            return label;
                        }
                    }
                }
            },
            scales: {
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    title: {
                        display: true,
                        text: 'Ejection Fraction (%)'
                    },
                    min: 50,
                    max: 70
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    title: {
                        display: true,
                        text: 'LV Size (cm)'
                    },
                    grid: {
                        drawOnChartArea: false
                    },
                    min: 4.5,
                    max: 5.5
                }
            }
        }
    });
}

// Export Report Functions
function exportReportPDF() {
    alert('PDF Export Feature\n\nThis would generate a professional PDF report with all analysis results, measurements, and clinical references.\n\nFeature coming soon in the full version!');
}

function shareReport() {
    alert('Share Report Feature\n\nThis would allow you to share your report via email or secure link with healthcare providers.\n\nFeature coming soon in the full version!');
}

function printReport() {
    alert('Print Report Feature\n\nThis would open a printer-friendly version of your report.\n\nFeature coming soon in the full version!');
}

// Initialize progress chart on page load
document.addEventListener('DOMContentLoaded', function() {
    // Show initial progress demo
    setTimeout(() => {
        showProgressDemo();
    }, 500);
    
    // Add smooth scroll
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // Animate sections on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    document.querySelectorAll('.feature-section').forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(30px)';
        section.style.transition = 'all 0.8s ease-out';
        observer.observe(section);
    });
});
