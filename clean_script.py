with open('script.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# We want to remove the submitForm function and the candidateForm event listener
# submitForm() starts at line "function submitForm() {"
# candidateForm listener starts around "document.addEventListener("DOMContentLoaded", () => {" 
# that contains "const candidateForm ="

new_lines = []
skip = False
for line in lines:
    if line.startswith('function submitForm() {'):
        skip = True
        continue
    if skip and line.startswith('// ---------------------------------------------------------'):
        skip = False
        
    if line.startswith('// Job Seeker Form Submission (Mock Database)'):
        skip = True
        continue
        
    if not skip:
        new_lines.append(line)

with open('script.js', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("script.js cleaned up.")
