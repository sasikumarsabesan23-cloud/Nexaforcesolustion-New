import glob

# For job-seekers.html
file = 'job-seekers.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

if '<form id="candidate-form">' in content:
    content = content.replace('<form id="candidate-form">', '<form action="https://api.web3forms.com/submit" method="POST" id="candidate-form">\n                            <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY_HERE">\n                            <input type="hidden" name="subject" value="New Job Application from NexaForce">')
    # add name attributes
    content = content.replace('id="cand-name" required>', 'id="cand-name" name="name" required>')
    content = content.replace('id="cand-nic" required>', 'id="cand-nic" name="nic" required>')
    content = content.replace('id="cand-phone" required>', 'id="cand-phone" name="phone" required>')
    content = content.replace('id="cand-cat" required>', 'id="cand-cat" name="category" required>')
    content = content.replace('id="cand-exp" required>', 'id="cand-exp" name="experience" required>')

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

# For contact.html
file = 'contact.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()
if '<form id="contact-form">' in content:
    content = content.replace('<form id="contact-form">', '<form action="https://api.web3forms.com/submit" method="POST" id="contact-form">\n                            <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY_HERE">')
    # add name attributes to inputs
    content = content.replace('<input type="text" class="form-control" required>', '<input type="text" name="name" class="form-control" required>', 1)
    content = content.replace('<input type="email" class="form-control" required>', '<input type="email" name="email" class="form-control" required>')
    content = content.replace('<input type="tel" class="form-control" required>', '<input type="tel" name="phone" class="form-control" required>')
    content = content.replace('<input type="text" class="form-control" required>', '<input type="text" name="subject" class="form-control" required>', 1)
    content = content.replace('<textarea class="form-control" required></textarea>', '<textarea name="message" class="form-control" required></textarea>')

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

# For employers.html
file = 'employers.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

if 'id="step1"' in content:
    # employers uses a multi-step form, we need to wrap the steps in a form tag
    content = content.replace('<div class="multi-step-form">', '<form action="https://api.web3forms.com/submit" method="POST" class="multi-step-form">\n                <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY_HERE">\n                <input type="hidden" name="subject" value="New Employer Request from NexaForce">')
    
    # We must replace the submit button onclick to type="submit" and remove onclick
    content = content.replace('<button class="btn btn-primary" onclick="submitForm()">Submit Request</button>', '<button type="submit" class="btn btn-primary">Submit Request</button>')
    
    # add name attributes
    content = content.replace('id="emp-company" required>', 'id="emp-company" name="company" required>')
    content = content.replace('id="emp-person" required>', 'id="emp-person" name="contact_person" required>')
    content = content.replace('id="emp-phone" required>', 'id="emp-phone" name="phone" required>')
    content = content.replace('id="emp-roles" required>', 'id="emp-roles" name="roles_needed" required>')
    
    # close form tag after multi-step-form ends
    # It's tricky to find the end, so I'll replace the closing div
    content = content.replace('<!-- End of step3 -->\n                    </div>\n                </div>', '<!-- End of step3 -->\n                    </div>\n                </form>')
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print('Forms updated to Web3Forms.')
