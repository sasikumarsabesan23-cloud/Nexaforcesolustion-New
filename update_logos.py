import os
import glob

html_files = glob.glob('*.html')

navbar_logo_old = '''<a href="index.html" class="logo">
                <i class="fas fa-users-cog"></i> NexaForce<span>Solutions</span>
            </a>'''
navbar_logo_new = '''<a href="index.html" class="logo">
                <img src="logo.png" alt="NexaForce Solutions" class="site-logo">
            </a>'''

footer_logo_old = '''<a href="index.html" class="logo mb-1" style="color: white;">
                        <i class="fas fa-users-cog"></i> NexaForce<span style="color: var(--accent-color);">Solutions</span>
                    </a>'''
footer_logo_new = '''<a href="index.html" class="logo mb-1">
                        <img src="logo.png" alt="NexaForce Solutions" class="site-logo-footer">
                    </a>'''

for file in html_files:
    if file == 'about.html':
        continue # Already updated
        
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    content = content.replace(navbar_logo_old, navbar_logo_new)
    content = content.replace(footer_logo_old, footer_logo_new)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
        
print("Updated all HTML files.")
