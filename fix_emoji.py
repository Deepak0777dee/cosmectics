import re
import glob

for filename in glob.glob('*.html'):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace whatever is in the customer icon div with the proper emoji
    content = re.sub(
        r'<div class="dash-stat-icon" style="background:rgba\(59,130,246,0\.1\);color:#3b82f6;">.*?</div>',
        r'<div class="dash-stat-icon" style="background:rgba(59,130,246,0.1);color:#3b82f6;">👤</div>',
        content
    )

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
print("Replaced corrupted user emoji.")
