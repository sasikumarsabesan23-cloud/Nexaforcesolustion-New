js_to_append = """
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
"""

with open('script.js', 'a', encoding='utf-8') as f:
    f.write(js_to_append)

print("Form logic restored.")
