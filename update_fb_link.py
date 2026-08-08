import glob

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the Facebook link in the footer
    content = content.replace(
        '<a href="#" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 45px; height: 45px; background-color: rgba(255,255,255,0.15); border-radius: 50%; color: #ffffff; font-size: 1.2rem; text-decoration: none; transition: 0.3s;"><i class="fab fa-facebook-f"></i></a>',
        '<a href="https://www.facebook.com/share/1DZp5iUzGF/" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 45px; height: 45px; background-color: rgba(255,255,255,0.15); border-radius: 50%; color: #ffffff; font-size: 1.2rem; text-decoration: none; transition: 0.3s;"><i class="fab fa-facebook-f"></i></a>'
    )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Facebook link added successfully to all files.")
