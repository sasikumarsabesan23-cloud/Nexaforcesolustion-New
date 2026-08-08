import glob
import re

translate_snippet = """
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
</body>"""

# regex to find and remove all old translation scripts and divs
patterns_to_remove = [
    r'<!-- Google Translate(?: Script)? -->\s*',
    r'<div id="google_translate_element" style="display:none;"></div>\s*',
    r'<script type="text/javascript">\s*function googleTranslateElementInit.*?</script>\s*',
    r'<script type="text/javascript" src="(?:https:)?//translate.google.com/translate_a/element.js\?cb=googleTranslateElementInit"></script>\s*'
]

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove all instances of the translation elements using regex
    for pattern in patterns_to_remove:
        content = re.sub(pattern, '', content, flags=re.DOTALL)
    
    # Ensure there is a script.js tag before body if it's missing (it shouldn't be, but just in case we accidentally removed it)
    # Wait, my regex doesn't touch script.js, only translate.google.com
    
    # Now, append the fresh translate snippet right before </body>
    content = content.replace('</body>', translate_snippet)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Translation scripts cleaned and injected perfectly.")
