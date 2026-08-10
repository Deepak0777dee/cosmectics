import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# The current structure has <li> then <svg...> then <a href="mailto...">...</a> then </li>
# We want to replace it with <li><a href="..." target="_blank" style="display:flex; align-items:center; gap:0.5rem; color:inherit; text-decoration:none;"><svg...><span>...</span></a></li>

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    orig = content

    # Find the email block
    # It might look like:
    # <li>
    #     <svg ...>
    #     <a href="mailto:info@thestackly.com" ...>info@thestackly.com</a>
    # </li>
    
    email_pattern = r'(<li>)\s*(<svg class="contact-icon" [^>]*><path [^>]*></path><polyline [^>]*></polyline></svg>)\s*<a href="mailto:info@thestackly\.com"[^>]*>info@thestackly\.com</a>\s*(</li>)'
    email_replacement = r'\1\n                            <a href="mailto:info@thestackly.com" target="_blank" style="display: flex; align-items: center; gap: 10px; color: inherit; text-decoration: none;">\n                                \2\n                                <span>info@thestackly.com</span>\n                            </a>\n                        \3'
    
    content = re.sub(email_pattern, email_replacement, content)
    
    # Phone block:
    # <li>
    #     <svg ...>
    #     <a href="tel:+916758585497" ...>+91 67585 85497</a>
    # </li>
    phone_pattern = r'(<li>)\s*(<svg class="contact-icon" [^>]*><path [^>]*></path></svg>)\s*<a href="tel:\+916758585497"[^>]*>\+91 67585 85497</a>\s*(</li>)'
    phone_replacement = r'\1\n                            <a href="tel:+916758585497" target="_blank" style="display: flex; align-items: center; gap: 10px; color: inherit; text-decoration: none;">\n                                \2\n                                <span>+91 67585 85497</span>\n                            </a>\n                        \3'

    content = re.sub(phone_pattern, phone_replacement, content)
    
    if orig != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
