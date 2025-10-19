// Main JavaScript for Echo Report Analyzer

// Show alert message
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alertContainer');
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    alertContainer.appendChild(alert);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        alert.remove();
    }, 5000);
}

// Show/hide loading spinner
function toggleLoading(show) {
    const spinner = document.getElementById('loadingSpinner');
    const resultsSection = document.getElementById('resultsSection');
    
    if (show) {
        spinner.style.display = 'block';
        resultsSection.style.display = 'none';
    } else {
        spinner.style.display = 'none';
    }
}

// Load sample report
async function loadSample(sampleId) {
    try {
        showAlert('Loading sample report...', 'info');
        const response = await fetch(`/sample/${sampleId}`);
        const data = await response.json();
        
        if (response.ok) {
            const textarea = document.getElementById('reportText');
            textarea.value = data.text;
            // Switch to text tab
            const textTab = document.getElementById('text-tab');
            textTab.click();
            showAlert(`Sample report ${sampleId} loaded successfully! Click "Analyze Report" to process.`, 'success');
            console.log('Sample loaded, text length:', data.text.length);
        } else {
            showAlert(data.error || 'Failed to load sample report', 'danger');
        }
    } catch (error) {
        showAlert('Error loading sample report: ' + error.message, 'danger');
        console.error('Error loading sample:', error);
    }
}

// Format status text for display
function formatStatus(status) {
    if (!status) return '';
    
    const statusMap = {
        'normal': 'Normal',
        'borderline': 'Borderline',
        'abnormal': 'Abnormal',
        'mild_reduction': 'Mild Reduction',
        'moderate_reduction': 'Moderate Reduction',
        'severe_reduction': 'Severe Reduction',
        'elevated': 'Elevated',
        'enlarged': 'Enlarged',
        'small': 'Small'
    };
    
    return statusMap[status] || status;
}

// Get status class for styling
function getStatusClass(status) {
    if (!status) return '';
    
    const normalStatuses = ['normal'];
    const borderlineStatuses = ['borderline', 'enlarged', 'small'];
    const abnormalStatuses = ['abnormal', 'mild_reduction', 'moderate_reduction', 
                              'severe_reduction', 'elevated'];
    
    if (normalStatuses.includes(status)) {
        return 'status-normal';
    } else if (borderlineStatuses.includes(status)) {
        return 'status-borderline';
    } else if (abnormalStatuses.includes(status)) {
        return 'status-abnormal';
    }
    return '';
}

// Display Ejection Fraction
function displayEjectionFraction(data) {
    const valueEl = document.getElementById('efValue');
    const statusEl = document.getElementById('efStatus');
    const cardEl = document.getElementById('efCard');
    
    if (data.found && data.value !== null) {
        valueEl.textContent = `${data.value}%`;
        statusEl.textContent = formatStatus(data.status);
        statusEl.className = `metric-status ${getStatusClass(data.status)}`;
        cardEl.className = `card result-card h-100 ${getStatusClass(data.status)}`;
    } else {
        valueEl.textContent = 'Not found';
        statusEl.textContent = '';
        cardEl.className = 'card result-card h-100';
    }
}

// Display PA Pressure
function displayPAPressure(data) {
    const valueEl = document.getElementById('paValue');
    const statusEl = document.getElementById('paStatus');
    const cardEl = document.getElementById('paCard');
    
    if (data.found && data.value !== null) {
        valueEl.textContent = `${data.value} ${data.unit}`;
        statusEl.textContent = formatStatus(data.status);
        statusEl.className = `metric-status ${getStatusClass(data.status)}`;
        cardEl.className = `card result-card h-100 ${getStatusClass(data.status)}`;
    } else {
        valueEl.textContent = 'Not found';
        statusEl.textContent = '';
        cardEl.className = 'card result-card h-100';
    }
}

// Display Chambers (specifically LA in main cards)
function displayChambers(data) {
    // Left Atrium in main card
    const laValueEl = document.getElementById('laValue');
    const laStatusEl = document.getElementById('laStatus');
    const laCardEl = document.getElementById('laCard');
    
    if (data.left_atrium && data.left_atrium.found && data.left_atrium.value !== null) {
        laValueEl.textContent = `${data.left_atrium.value.toFixed(1)} ${data.left_atrium.unit}`;
        laStatusEl.textContent = formatStatus(data.left_atrium.status);
        laStatusEl.className = `metric-status ${getStatusClass(data.left_atrium.status)}`;
        laCardEl.className = `card result-card h-100 ${getStatusClass(data.left_atrium.status)}`;
    } else {
        laValueEl.textContent = 'Not found';
        laStatusEl.textContent = '';
        laCardEl.className = 'card result-card h-100';
    }
    
    // Other chambers in table
    const chambersTable = document.getElementById('chambersTable');
    chambersTable.innerHTML = '';
    
    const chambers = [
        { key: 'right_atrium', label: 'Right Atrium (RA)', range: '2.9-4.5 cm' },
        { key: 'right_ventricle', label: 'Right Ventricle (RV)', range: '2.0-2.8 cm' }
    ];
    
    chambers.forEach(chamber => {
        const chamberData = data[chamber.key];
        if (chamberData && chamberData.found && chamberData.value !== null) {
            const row = document.createElement('tr');
            const statusClass = getStatusClass(chamberData.status);
            row.innerHTML = `
                <td>${chamber.label}</td>
                <td class="table-value">${chamberData.value.toFixed(1)} ${chamberData.unit}</td>
                <td><span class="badge ${statusClass === 'status-normal' ? 'badge-normal' : statusClass === 'status-borderline' ? 'badge-mild' : 'badge-severe'}">${formatStatus(chamberData.status)}</span></td>
                <td><small class="text-muted">${chamber.range}</small></td>
            `;
            chambersTable.appendChild(row);
        }
    });
    
    if (chambersTable.children.length === 0) {
        chambersTable.innerHTML = '<tr><td colspan="4" class="text-center text-muted">No chamber data found</td></tr>';
    }
}

// Display LV Dimensions
function displayLVDimensions(data) {
    const table = document.getElementById('lvDimensionsTable');
    table.innerHTML = '';
    
    const dimensions = [
        { key: 'lvidd', label: 'LVIDd', range: '3.9-5.3 cm' },
        { key: 'lvids', label: 'LVIDs', range: '2.1-4.0 cm' }
    ];
    
    dimensions.forEach(dim => {
        const dimData = data[dim.key];
        if (dimData && dimData.found && dimData.value !== null) {
            const row = document.createElement('tr');
            const statusClass = getStatusClass(dimData.status);
            row.innerHTML = `
                <td>${dim.label}</td>
                <td class="table-value">${dimData.value.toFixed(1)} ${dimData.unit}</td>
                <td><span class="badge ${statusClass === 'status-normal' ? 'badge-normal' : statusClass === 'status-borderline' ? 'badge-mild' : 'badge-severe'}">${formatStatus(dimData.status)}</span></td>
                <td><small class="text-muted">${dim.range}</small></td>
            `;
            table.appendChild(row);
        }
    });
    
    if (table.children.length === 0) {
        table.innerHTML = '<tr><td colspan="4" class="text-center text-muted">No LV dimension data found</td></tr>';
    }
}

// Display Valves
function displayValves(data) {
    const container = document.getElementById('valvesContent');
    container.innerHTML = '';
    
    const valves = [
        { key: 'mitral', label: 'Mitral Valve', icon: 'heart-fill' },
        { key: 'aortic', label: 'Aortic Valve', icon: 'heart' },
        { key: 'tricuspid', label: 'Tricuspid Valve', icon: 'heart-half' },
        { key: 'pulmonary', label: 'Pulmonary Valve', icon: 'lungs' }
    ];
    
    valves.forEach(valve => {
        const valveData = data[valve.key];
        if (valveData && valveData.found) {
            const col = document.createElement('div');
            col.className = 'col-md-3 col-sm-6 mb-3';
            
            let conditions = [];
            if (valveData.regurgitation) {
                conditions.push(`${valveData.regurgitation.charAt(0).toUpperCase() + valveData.regurgitation.slice(1)} Regurgitation`);
            }
            if (valveData.stenosis) {
                conditions.push(`${valveData.stenosis.charAt(0).toUpperCase() + valveData.stenosis.slice(1)} Stenosis`);
            }
            
            const statusClass = valveData.status ? getStatusClass(valveData.status) : '';
            const badgeClass = statusClass === 'status-normal' ? 'badge-normal' : 
                               statusClass === 'status-borderline' ? 'badge-mild' : 'badge-severe';
            
            col.innerHTML = `
                <div class="valve-card ${statusClass}">
                    <h6><i class="bi bi-${valve.icon}"></i> ${valve.label}</h6>
                    <div class="valve-status">
                        ${conditions.length > 0 ? conditions.map(c => `<span class="badge ${badgeClass} mb-1">${c}</span>`).join('<br>') : '<span class="badge badge-normal">Normal</span>'}
                    </div>
                </div>
            `;
            container.appendChild(col);
        }
    });
    
    if (container.children.length === 0) {
        container.innerHTML = '<div class="col-12 text-center text-muted">No valve data found</div>';
    }
}

// Display Wall Motion
function displayWallMotion(data) {
    const container = document.getElementById('wallMotionContent');
    
    if (data.found) {
        if (data.status === 'normal') {
            container.innerHTML = '<span class="badge badge-normal">Normal Wall Motion</span>';
        } else if (data.abnormalities && data.abnormalities.length > 0) {
            container.innerHTML = '<div class="mb-2"><strong>Abnormalities detected:</strong></div>';
            const ul = document.createElement('ul');
            ul.className = 'mb-0';
            data.abnormalities.forEach(abn => {
                const li = document.createElement('li');
                li.innerHTML = `<span class="badge badge-severe">${abn}</span>`;
                ul.appendChild(li);
            });
            container.appendChild(ul);
        } else {
            container.innerHTML = '<span class="text-muted">Status: ' + data.status + '</span>';
        }
    } else {
        container.innerHTML = '<span class="text-muted">Not specified in report</span>';
    }
}

// Display Pericardial Effusion
function displayPericardialEffusion(data) {
    const container = document.getElementById('effusionContent');
    
    if (data.found) {
        if (!data.present || data.severity === 'none') {
            container.innerHTML = '<span class="badge badge-normal">No Pericardial Effusion</span>';
        } else {
            const severityBadge = data.severity === 'small' ? 'badge-mild' : 
                                 data.severity === 'moderate' ? 'badge-moderate' : 'badge-severe';
            container.innerHTML = `<span class="badge ${severityBadge}">${data.severity.charAt(0).toUpperCase() + data.severity.slice(1)} Effusion Present</span>`;
        }
    } else {
        container.innerHTML = '<span class="text-muted">Not specified in report</span>';
    }
}

// Display Summary
function displaySummary(data) {
    const summaryRow = document.getElementById('summaryRow');
    const summaryList = document.getElementById('summaryList');
    
    if (data && data.length > 0) {
        summaryRow.style.display = 'block';
        summaryList.innerHTML = '';
        data.forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            summaryList.appendChild(li);
        });
    } else {
        summaryRow.style.display = 'none';
    }
}

// Display all results
function displayResults(data) {
    // Display each section
    displayEjectionFraction(data.ejection_fraction);
    displayPAPressure(data.pa_pressure);
    displayChambers(data.chambers);
    displayLVDimensions(data.lv_dimensions);
    displayValves(data.valves);
    displayWallMotion(data.wall_motion);
    displayPericardialEffusion(data.pericardial_effusion);
    displaySummary(data.summary);
    
    // Show results section with animation
    const resultsSection = document.getElementById('resultsSection');
    resultsSection.style.display = 'block';
    resultsSection.classList.add('fade-in');
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Handle text form submission
document.getElementById('textForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const reportText = document.getElementById('reportText').value;
    
    // Enhanced validation
    if (!reportText || !reportText.trim()) {
        showAlert('Please enter echo report text', 'warning');
        return;
    }
    
    if (reportText.trim().length < 10) {
        showAlert('Please enter at least 10 characters of report text', 'warning');
        return;
    }
    
    console.log('Submitting text, length:', reportText.length);
    
    toggleLoading(true);
    
    try {
        const formData = new FormData();
        formData.append('report_text', reportText);
        
        console.log('FormData created, report_text length:', reportText.length);
        
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResults(data);
            showAlert('Report analyzed successfully!', 'success');
        } else {
            showAlert(data.error || 'Failed to analyze report', 'danger');
        }
    } catch (error) {
        showAlert('Error: ' + error.message, 'danger');
    } finally {
        toggleLoading(false);
    }
});

// Handle file form submission
document.getElementById('fileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const fileInput = document.getElementById('fileUpload');
    const file = fileInput.files[0];
    
    if (!file) {
        showAlert('Please select a file to upload', 'warning');
        return;
    }
    
    toggleLoading(true);
    
    try {
        const formData = new FormData();
        formData.append('file', file);
        
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResults(data);
            showAlert('File analyzed successfully!', 'success');
        } else {
            showAlert(data.error || 'Failed to analyze file', 'danger');
        }
    } catch (error) {
        showAlert('Error: ' + error.message, 'danger');
    } finally {
        toggleLoading(false);
    }
});

// Initialize tooltips if Bootstrap tooltips are used
document.addEventListener('DOMContentLoaded', function() {
    // Initialize any Bootstrap components if needed
    console.log('Echo Report Analyzer initialized');
    
    // Check if we need to load a sample from dashboard
    const sampleToLoad = sessionStorage.getItem('loadSample');
    if (sampleToLoad) {
        console.log('Loading sample from dashboard:', sampleToLoad);
        sessionStorage.removeItem('loadSample');
        // Load the sample
        loadSample(parseInt(sampleToLoad));
        // Scroll to home section
        setTimeout(() => {
            const homeSection = document.getElementById('home');
            if (homeSection) {
                homeSection.scrollIntoView({ behavior: 'smooth' });
            }
        }, 500);
    }
    
    // Smooth scrolling for navigation links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
                
                // Update active nav link
                document.querySelectorAll('.navbar-nav .nav-link').forEach(link => {
                    link.classList.remove('active');
                });
                this.classList.add('active');
            }
        });
    });
    
    // Highlight active section on scroll
    window.addEventListener('scroll', function() {
        let current = '';
        const sections = document.querySelectorAll('section[id]');
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            if (pageYOffset >= sectionTop - 100) {
                current = section.getAttribute('id');
            }
        });
        
        document.querySelectorAll('.navbar-nav .nav-link').forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === `#${current}` || 
                (current === 'home' && link.getAttribute('href') === '/')) {
                link.classList.add('active');
            }
        });
    });
});
