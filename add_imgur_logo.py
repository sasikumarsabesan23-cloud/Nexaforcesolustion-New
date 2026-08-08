import os
import glob

html_files = glob.glob('*.html')

navbar_logo_old = '''<div style="display: flex; align-items: center; gap: 10px;">
                    <i class="fas fa-users-cog" style="color: var(--primary-color); font-size: 2rem;"></i>
                    <div style="font-family: var(--font-heading); line-height: 1.1;">
                        <span style="color: var(--primary-color); font-weight: 800; font-size: 1.5rem;">NEXAFORCE</span><br>
                        <span style="color: var(--secondary-color); font-weight: 500; font-size: 1rem; letter-spacing: 2px;">SOLUTIONS</span>
                    </div>
                </div>'''

navbar_logo_new = '''<img src="https://i.imgur.com/Nu1dGnl.png" alt="NexaForce Solutions" class="site-logo">'''


footer_logo_old = '''<div style="display: flex; align-items: center; gap: 10px;">
                    <i class="fas fa-users-cog" style="color: var(--white); font-size: 2rem;"></i>
                    <div style="font-family: var(--font-heading); line-height: 1.1;">
                        <span style="color: var(--white); font-weight: 800; font-size: 1.5rem;">NEXAFORCE</span><br>
                        <span style="color: var(--secondary-color); font-weight: 500; font-size: 1rem; letter-spacing: 2px;">SOLUTIONS</span>
                    </div>
                </div>'''

footer_logo_new = '''<img src="https://i.imgur.com/Nu1dGnl.png" alt="NexaForce Solutions" class="site-logo-footer">'''


for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    content = content.replace(navbar_logo_old, navbar_logo_new)
    content = content.replace(footer_logo_old, footer_logo_new)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
        
print("Updated logos to use imgur direct link.")
