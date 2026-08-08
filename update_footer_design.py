import re
import glob

new_footer = """    <!-- Footer -->
    <footer class="footer" style="background-color: #214896; color: #ffffff; padding: 4rem 0 2rem; text-align: left;">
        <div class="container">
            <div style="max-width: 600px;">
                <a href="index.html" class="logo" style="margin-bottom: 1.5rem; display: inline-block;">
                    <img src="https://i.imgur.com/Nu1dGnl.png" alt="NexaForce Solutions" class="site-logo" style="height: 70px;">
                </a>
                <p style="font-size: 1.05rem; line-height: 1.8; margin-bottom: 2rem; opacity: 0.9;">
                    இலங்கை முழுவதும் தகவல் தொழில்நுட்பம்<br>
                    அல்லாத ஆட்சேர்ப்பு மற்றும் பணியாளர்<br>
                    நியமனங்களுக்கான உங்கள் நம்பிக்கைக்குரிய<br>
                    கூட்டாளி. வேகமான, நம்பகமான மற்றும்<br>
                    மனிதநேயம் சார்ந்த சேவை.
                </p>
                <div style="display: flex; gap: 15px; margin-bottom: 2rem;">
                    <a href="#" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 45px; height: 45px; background-color: rgba(255,255,255,0.15); border-radius: 50%; color: #ffffff; font-size: 1.2rem; text-decoration: none; transition: 0.3s;"><i class="fab fa-facebook-f"></i></a>
                    <a href="https://www.linkedin.com/in/dharuna-shan-687a34427/" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 45px; height: 45px; background-color: rgba(255,255,255,0.15); border-radius: 50%; color: #ffffff; font-size: 1.2rem; text-decoration: none; transition: 0.3s;"><i class="fab fa-linkedin-in"></i></a>
                    <a href="https://wa.me/94769990269" target="_blank" style="display: flex; align-items: center; justify-content: center; width: 45px; height: 45px; background-color: rgba(255,255,255,0.15); border-radius: 50%; color: #ffffff; font-size: 1.2rem; text-decoration: none; transition: 0.3s;"><i class="fab fa-whatsapp"></i></a>
                </div>
            </div>
            <div style="border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1.5rem; margin-top: 2rem; text-align: center; opacity: 0.7; font-size: 0.9rem;">
                <p>&copy; 2026 NexaForce Solutions (Pvt) Ltd. All Rights Reserved.</p>
            </div>
        </div>
    </footer>"""

html_files = glob.glob("*.html")
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Regex to find the current footer
    content = re.sub(r'<!-- Footer -->.*?</footer>', new_footer, content, flags=re.DOTALL)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Footer updated in all files.")
