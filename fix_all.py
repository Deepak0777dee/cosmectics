import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

correct_icons = """<div class="header-icons">
                <a href="login.html" class="icon-btn" style="text-decoration:none;"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg></a>
                <div class="divider"></div>
                <a href="404.html" class="icon-btn" style="text-decoration:none;"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg></a>
            </div>"""

correct_ham = """<button class="ham-btn" onclick="document.getElementById('mobile-menu').style.display='flex'" aria-label="Open menu">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
            </button>"""

svg_close = """<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    orig = content

    corrupted_pattern = r'<div class="header-icons">\s*<a href="login\.html"[\s\S]*?<div class="divider"></div>\s*<button class="ham-btn"[\s\S]*?</button>\s*<a href="404\.html"[\s\S]*?</a>\s*</div>'
    fixed_block = f"{correct_icons}\n            {correct_ham}"
    content = re.sub(corrupted_pattern, fixed_block, content)
        
    content = content.replace('âœ•', svg_close)
    content = content.replace('✕', svg_close)
    content = content.replace('&#10005;', svg_close)
    
    if orig != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
