import os
import glob
import re

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update phone numbers
    content = content.replace('074 180 4774', '+94 76 999 0269')
    content = content.replace('0741804774', '+94769990269')
    content = content.replace('94741804774', '94769990269')

    # Add LinkedIn to the footer if not already there
    if 'linkedin.com/in/dharuna-shan' not in content:
        linkedin_html = """
        <div style="margin-top: 1rem; margin-bottom: 1rem; display: flex; justify-content: center; gap: 15px;">
            <a href="https://www.linkedin.com/in/dharuna-shan-687a34427/" target="_blank" style="color: var(--primary-color); font-size: 1.5rem;"><i class="fab fa-linkedin"></i></a>
            <a href="https://wa.me/94769990269" target="_blank" style="color: #25D366; font-size: 1.5rem;"><i class="fab fa-whatsapp"></i></a>
        </div>
        """
        content = content.replace('<p>&copy; 2026 NexaForce Solutions', linkedin_html + '<p>&copy; 2026 NexaForce Solutions')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updates completed successfully.")
