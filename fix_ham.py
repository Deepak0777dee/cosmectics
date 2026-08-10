import os
import re

html_files = ["index.html", "shop.html", "about.html", "benefits.html", "bestsellers.html", "contact.html", "404.html"]

for file in html_files:
    if not os.path.exists(file):
        continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    btn_pattern = r'(<button class="ham-btn"[\s\S]*?</button>)'
    space_pattern = r'(\s*)'
    icons_pattern = r'(<div class="header-icons">[\s\S]*?</div>)'
    
    full_pattern = btn_pattern + space_pattern + icons_pattern
    
    new_content = re.sub(full_pattern, r'\3\2\1', content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
