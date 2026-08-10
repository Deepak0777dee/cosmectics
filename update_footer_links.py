import os

html_files = ["index.html", "shop.html", "about.html", "benefits.html", "bestsellers.html", "contact.html", "404.html"]

for file in html_files:
    if not os.path.exists(file):
        continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    orig = content
    
    # Replace email
    content = content.replace('<span>info@thestackly.com</span>', '<a href="mailto:info@thestackly.com" style="color: inherit; text-decoration: none;">info@thestackly.com</a>')
    
    # Replace phone
    content = content.replace('<span>+91 67585 85497</span>', '<a href="tel:+916758585497" style="color: inherit; text-decoration: none;">+91 67585 85497</a>')
    
    if orig != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
