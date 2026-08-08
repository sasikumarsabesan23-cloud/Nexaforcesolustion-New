import glob

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    changed = False
    
    if 'href="#"' in content:
        print(f'Found # link in {file}')
        
    # check for social links missing target="_blank"
    if 'href="https://wa.me' in content and 'target="_blank"' not in content:
        print(f'Missing target blank for wa in {file}')
        content = content.replace('href="https://wa.me/94769990269"', 'href="https://wa.me/94769990269" target="_blank"')
        changed = True
        
    if changed:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
print('Link scan complete.')
