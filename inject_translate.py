import glob

translate_snippet = """
<!-- Google Translate -->
<div id="google_translate_element" style="display:none;"></div>
<script type="text/javascript">
function googleTranslateElementInit() {
  new google.translate.TranslateElement({pageLanguage: 'en', includedLanguages: 'en,ta,si', autoDisplay: false}, 'google_translate_element');
}
</script>
<script type="text/javascript" src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit"></script>
<script src="script.js"></script>
</body>
"""

html_files = glob.glob("*.html")
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # If the translate snippet isn't already in the file, add it before </body>
    if 'translate.google.com' not in content:
        # replace the original script tag and body tag
        content = content.replace('<script src="script.js"></script>\n</body>', translate_snippet)
        content = content.replace('<script src="script.js"></script></body>', translate_snippet)
        
        # fallback if script.js isn't exactly like that
        if 'translate.google.com' not in content:
            content = content.replace('</body>', translate_snippet.replace('<script src="script.js"></script>\n', ''))

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Google Translate script injected into all HTML files.")
