import os
import glob

# Add Contact link to Navbar
for html_file in glob.glob("*.html"):
    with open(html_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "Contact" not in content and "<a href=\"benefits.html\">Benefits</a>" in content:
        content = content.replace(
            '<a href="benefits.html">Benefits</a>',
            '<a href="benefits.html">Benefits</a>\n                <a href="contact.html">Contact</a>'
        )
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Added Contact link to {html_file}")
