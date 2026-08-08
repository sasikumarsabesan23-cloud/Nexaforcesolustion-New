import glob

# Files to update with just the nav change and google translate script
files_to_update = ['about.html', 'services.html', 'industries.html', 'job-seekers.html', 'contact.html']

nav_switcher = '''
            <div class="nav-lang-switcher">
                <i class="fas fa-globe"></i>
                <select id="langSwitcherTop" onchange="changeLanguage(this.value)">
                    <option value="en">English</option>
                    <option value="ta">தமிழ்</option>
                    <option value="si">සිංහල</option>
                </select>
            </div>
            <ul class="nav-links">
'''

google_translate_script = '''
    <!-- Google Translate Script -->
    <div id="google_translate_element" style="display:none;"></div>
    <script type="text/javascript">
        function googleTranslateElementInit() {
            new google.translate.TranslateElement({
                pageLanguage: 'en',
                includedLanguages: 'en,ta,si',
                layout: google.translate.TranslateElement.InlineLayout.SIMPLE,
                autoDisplay: false
            }, 'google_translate_element');
        }
    </script>
    <script type="text/javascript" src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit"></script>
</body>
'''

for filepath in files_to_update:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Update navigation
        if '<ul class="nav-links">' in content and 'nav-lang-switcher' not in content:
            content = content.replace('<ul class="nav-links">', nav_switcher)
            
        # 2. Add Google translate script at the bottom
        if 'google_translate_element' not in content:
            content = content.replace('</body>', google_translate_script)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")
    except Exception as e:
        print(f"Error on {filepath}: {e}")

print("Done updating secondary HTML files.")
