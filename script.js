// =================================-------------------------
// 1. Firebase Initialization (இதை மிக மேலே பேஸ்ட் செய்ய வேண்டும்)
// =================================-------------------------
const firebaseConfig = {
    authDomain: "nexa-force-solution.firebaseapp.com",
    projectId: "nexa-force-solution",
    storageBucket: "nexa-force-solution.appspot.com"
};

// Firebase-ஐ தொடங்குதல்
if (typeof firebase !== 'undefined' && !firebase.apps.length) {
    firebase.initializeApp(firebaseConfig);
}

var db;
if (typeof firebase !== 'undefined' && firebase.apps.length > 0) {
    db = firebase.firestore();
}

// Mobile Menu Toggle
const mobileBtn = document.querySelector('.mobile-menu-btn');
const navLinks = document.querySelector('.nav-links');

if (mobileBtn) {
    mobileBtn.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        const icon = mobileBtn.querySelector('i');
        if (navLinks.classList.contains('active')) {
            icon.classList.remove('fa-bars');
            icon.classList.add('fa-times');
        } else {
            icon.classList.remove('fa-times');
            icon.classList.add('fa-bars');
        }
    });
}



// ---------------------------------------------------------
// Language Modal & Translation Logic
// ---------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    // Check if user has already selected a language
    const langModalOverlay = document.getElementById('langModalOverlay');
    const userLangPref = localStorage.getItem('nexaLanguage');
    
    if (langModalOverlay) {
        if (!userLangPref) {
            // First time visitor: show modal
            langModalOverlay.classList.remove('hidden');
        } else {
            // Hide modal and apply language
            langModalOverlay.classList.add('hidden');
            syncLanguageDropdown(userLangPref);
            // The google translate script handles the actual translation via cookies
        }
    } else {
        // If no modal (other pages), just sync the dropdown UI
        if(userLangPref) syncLanguageDropdown(userLangPref);
    }
});

// Called when user clicks a language on the splash screen
function selectInitialLanguage(langCode) {
    const langModalOverlay = document.getElementById('langModalOverlay');
    if (langModalOverlay) {
        langModalOverlay.classList.add('hidden');
    }
    changeLanguage(langCode);
}

// Called when user changes language from the navbar dropdown or splash screen
function changeLanguage(langCode) {
    localStorage.setItem('nexaLanguage', langCode);
    syncLanguageDropdown(langCode);

    // Google Translate uses the 'googtrans' cookie
    // e.g. /en/ta for Tamil, /en/si for Sinhala
    if (langCode === 'en') {
        // Clear translation
        document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
        document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 UTC; domain=" + window.location.hostname + "; path=/;";
    } else {
        const transVal = '/en/' + langCode;
        document.cookie = "googtrans=" + transVal + "; path=/";
        document.cookie = "googtrans=" + transVal + "; domain=" + window.location.hostname + "; path=/";
    }
    
    // Reload the page to let Google Translate script pick up the new cookie
    window.location.reload();
}

function syncLanguageDropdown(langCode) {
    const dropdown = document.getElementById('langSwitcherTop');
    if (dropdown) {
        dropdown.value = langCode;
    }
}


// ---------------------------------------------------------
// Accordion Logic (For Job Categories)
// ---------------------------------------------------------
function toggleAccordion(headerElement) {
    const item = headerElement.parentElement;
    
    // Check if it's already active
    const isActive = item.classList.contains('active');
    
    // Optional: Close all other accordions first (if you only want one open at a time)
    const allItems = document.querySelectorAll('.accordion-item');
    allItems.forEach(acc => {
        acc.classList.remove('active');
    });

    // If it wasn't active before, open it now
    if (!isActive) {
        item.classList.add('active');
    }
}


// ---------------------------------------------------------
// Multi-Step Form Logic (For employers.html)
// ---------------------------------------------------------
function nextStep(currentStepNum) {
    const currentStep = document.getElementById(`step${currentStepNum}`);
    const nextStepEl = document.getElementById(`step${currentStepNum + 1}`);
    
    if (currentStep && nextStepEl) {
        // Validate inputs before moving
        const inputs = currentStep.querySelectorAll('input[required], select[required], textarea[required]');
        let isValid = true;
        inputs.forEach(input => {
            if (!input.value.trim()) {
                isValid = false;
                input.style.borderColor = 'red';
            } else {
                input.style.borderColor = 'var(--border-color)';
            }
        });

        if (!isValid) return; // Stop if form is invalid

        currentStep.classList.remove('active');
        currentStep.classList.add('completed');
        nextStepEl.classList.add('active');

        // Update indicators
        document.getElementById(`dot${currentStepNum}`).classList.add('completed');
        document.getElementById(`dot${currentStepNum + 1}`).classList.add('active');
    }
}

function prevStep(currentStepNum) {
    const currentStep = document.getElementById(`step${currentStepNum}`);
    const prevStepEl = document.getElementById(`step${currentStepNum - 1}`);
    
    if (currentStep && prevStepEl) {
        currentStep.classList.remove('active');
        
        prevStepEl.classList.remove('completed');
        prevStepEl.classList.add('active');

        // Update indicators
        document.getElementById(`dot${currentStepNum}`).classList.remove('active');
        document.getElementById(`dot${currentStepNum - 1}`).classList.remove('completed');
    }
}

// ---------------------------------------------------------
// ---------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    const candidateForm = document.getElementById('candidate-form');
    if (candidateForm) {
        candidateForm.addEventListener('submit', function(e) {
            e.preventDefault(); // Prevent page reload
            
            // Save to mock database
            try {
                const name = document.getElementById('cand-name')?.value || 'Unknown';
                const nic = document.getElementById('cand-nic')?.value || 'N/A';
                const phone = document.getElementById('cand-phone')?.value || 'N/A';
                const role = document.getElementById('cand-cat')?.value || 'General';
                const experience = document.getElementById('cand-exp')?.value || 'Entry';
                
                let candidatesDb = JSON.parse(localStorage.getItem('mock_db_candidates') || '[]');
                candidatesDb.push({
                    name: name,
                    nic: nic,
                    phone: phone,
                    role: role,
                    experience: experience,
                    date: new Date().toLocaleDateString()
                });
                localStorage.setItem('mock_db_candidates', JSON.stringify(candidatesDb));
            } catch(error) { console.error('Failed to save candidate', error); }

            // Show success message
            this.innerHTML = `
                <div style="text-align: center; padding: 3rem 0;">
                    <i class="fas fa-check-circle" style="font-size: 4rem; color: #28a745; margin-bottom: 1rem;"></i>
                    <h3 style="color: var(--primary-color);">Application Submitted Successfully!</h3>
                    <p style="color: var(--secondary-color); margin-top: 1rem;">Our recruitment team will review your profile and contact you soon.</p>
                    <button class="btn btn-outline mt-2" onclick="location.reload()">Submit Another</button>
                </div>
            `;
        });
    }
});

// ---------------------------------------------------------
// Employer Form Submission (Mock DB + Web3Forms)
// ---------------------------------------------------------
function submitForm() {
    const currentStep = document.getElementById('step3');
    if (!currentStep) return;
    
    // Basic validation
    const inputs = currentStep.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    inputs.forEach(input => {
        if (!input.value.trim()) {
            isValid = false;
            input.style.borderColor = 'red';
        } else {
            input.style.borderColor = 'var(--border-color)';
        }
    });

    if (!isValid) return;

    // 1. Save to mock database (localStorage) for Admin Dashboard
    try {
        const company = document.getElementById('emp-company')?.value || 'Unknown Company';
        const person = document.getElementById('emp-person')?.value || 'Unknown Person';
        const phone = document.getElementById('emp-phone')?.value || 'N/A';
        const roles = document.getElementById('emp-roles')?.value || 'Not specified';
        
        let employersDb = JSON.parse(localStorage.getItem('mock_db_employers') || '[]');
        employersDb.push({
            companyName: company,
            contactPerson: person,
            phone: phone,
            roles: roles,
            date: new Date().toLocaleDateString()
        });
        localStorage.setItem('mock_db_employers', JSON.stringify(employersDb));
    } catch(e) { console.error('Failed to save employer to local storage', e); }

    // 2. Submit to Web3Forms (Background)
    const form = document.getElementById('multiStepForm');
    if (form) {
        const formData = new FormData(form);
        // Add additional missing fields just in case
        formData.append('company', document.getElementById('emp-company')?.value || '');
        formData.append('contact_person', document.getElementById('emp-person')?.value || '');
        formData.append('phone', document.getElementById('emp-phone')?.value || '');
        formData.append('roles_needed', document.getElementById('emp-roles')?.value || '');
        formData.append('access_key', 'YOUR_ACCESS_KEY_HERE'); // User must replace this in the HTML or JS
        formData.append('subject', 'New Employer Request from NexaForce');
        
        fetch('https://api.web3forms.com/submit', {
            method: 'POST',
            body: formData
        }).catch(err => console.log('Web3Forms submit skipped or failed (check access key).'));
    }

    // 3. Simulate form submission UI
    currentStep.innerHTML = `
        <div style="text-align: center; padding: 3rem 0;">
            <i class="fas fa-check-circle" style="font-size: 4rem; color: #28a745; margin-bottom: 1rem;"></i>
            <h3>Request Submitted Successfully!</h3>
            <p style="color: var(--secondary-color); margin-top: 1rem;">Our team will review your requirements and contact you shortly.</p>
        </div>
    `;
    const dot3 = document.getElementById('dot3');
    if(dot3) dot3.classList.add('completed');
}

// ---------------------------------------------------------
// Job Seeker Form Submission (Mock DB + Web3Forms)
// ---------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    const candidateForm = document.getElementById('candidate-form');
    if (candidateForm) {
        candidateForm.addEventListener('submit', function(e) {
            e.preventDefault(); // Prevent page reload
            
            // 1. Save to mock database for Admin Dashboard
            try {
                const name = document.getElementById('cand-name')?.value || 'Unknown';
                const nic = document.getElementById('cand-nic')?.value || 'N/A';
                const phone = document.getElementById('cand-phone')?.value || 'N/A';
                const role = document.getElementById('cand-cat')?.value || 'General';
                const experience = document.getElementById('cand-exp')?.value || 'Entry';
                
                let candidatesDb = JSON.parse(localStorage.getItem('mock_db_candidates') || '[]');
                candidatesDb.push({
                    name: name,
                    nic: nic,
                    phone: phone,
                    role: role,
                    experience: experience,
                    date: new Date().toLocaleDateString()
                });
                localStorage.setItem('mock_db_candidates', JSON.stringify(candidatesDb));
            } catch(error) { console.error('Failed to save candidate to local storage', error); }

            // 2. Submit to Web3Forms (Background)
            const formData = new FormData(this);
            fetch('https://api.web3forms.com/submit', {
                method: 'POST',
                body: formData
            }).catch(err => console.log('Web3Forms submit skipped or failed (check access key).'));

            // 3. Show success message
            this.innerHTML = `
                <div style="text-align: center; padding: 3rem 0;">
                    <i class="fas fa-check-circle" style="font-size: 4rem; color: #28a745; margin-bottom: 1rem;"></i>
                    <h3 style="color: var(--primary-color);">Application Submitted Successfully!</h3>
                    <p style="color: var(--secondary-color); margin-top: 1rem;">Our recruitment team will review your profile and contact you soon.</p>
                    <button class="btn btn-outline mt-2" onclick="location.reload()">Submit Another</button>
                </div>
            `;
        });
    }
});
