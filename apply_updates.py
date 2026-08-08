import re

# 1. Update job-seekers.html (CV Optional)
with open('job-seekers.html', 'r', encoding='utf-8') as f:
    js_content = f.read()

js_content = js_content.replace(
    '<label class="form-label">Upload CV (PDF/DOC)</label>\n                                <input type="file" class="form-control" accept=".pdf,.doc,.docx" style="padding: 0.5rem;" required>',
    '<label class="form-label">Upload CV (Optional, PDF/DOC)</label>\n                                <input type="file" class="form-control" accept=".pdf,.doc,.docx" style="padding: 0.5rem;">'
)

with open('job-seekers.html', 'w', encoding='utf-8') as f:
    f.write(js_content)


# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()

# Add Apply buttons to ALL <li> tags inside the .accordion-content
# The <li> tags are basically <li>Job Title</li>
# But wait, there are also <li> tags in the navbar! 
# We ONLY want to replace <li> inside the accordion.
# Let's use a regex that only targets the job-list sections.
def replace_li(match):
    inner = match.group(1)
    # create url-friendly string if needed, but URL encoding happens naturally or we can just pass the raw string
    # we'll just use the raw text for the role parameter
    return f'<li><span>{inner}</span> <a href="job-seekers.html?role={inner.replace(" ", "%20")}" class="btn btn-primary" style="padding: 0.2rem 0.5rem; font-size: 0.75rem; margin-left: 10px; display: inline-block;">Apply</a></li>'

# We can find the block between '<ul class="job-list">' and '</ul>' and run the replacement in there.
def process_job_list(match):
    block = match.group(0)
    # replace li inside this block
    block = re.sub(r'<li>(.*?)</li>', replace_li, block)
    return block

idx_content = re.sub(r'<ul class="job-list">.*?</ul>', process_job_list, idx_content, flags=re.DOTALL)

# Add the Header ABOVE the Split Hero
header_html = """
    <!-- Main Header -->
    <header class="main-header" style="text-align: center; padding: 4rem 1rem 2rem; background: var(--white); margin-top: 0px;">
        <h1 style="font-size: 3.5rem; color: var(--primary-color);">NexaForce Solutions</h1>
        <p style="font-size: 1.2rem; color: var(--secondary-color); max-width: 800px; margin: 1rem auto 0;">Connecting the Right Talent with the Right Business across Sri Lanka.</p>
    </header>

    <!-- Split Hero Section -->
"""
idx_content = idx_content.replace('<!-- Split Hero Section -->', header_html)

# Also fix the CSS of split-hero so it doesn't overlap the new header
# In style.css, it was: .split-hero { display: flex; min-height: 85vh; margin-top: -80px; padding-top: 80px; flex-wrap: wrap;}
# We can just override it inline on the section
idx_content = idx_content.replace('<section class="split-hero">', '<section class="split-hero" style="margin-top: 0; padding-top: 0;">')


with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_content)

print("Updates applied to index.html and job-seekers.html")
