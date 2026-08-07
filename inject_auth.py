import os
import glob

# Inject auth.js script right before </body>
for html_file in glob.glob("*.html"):
    with open(html_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "js/auth.js" not in content and "</body>" in content:
        content = content.replace("</body>", "    <script src=\"js/auth.js\"></script>\n</body>")
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Injected auth.js into {html_file}")
    else:
        print(f"Skipped {html_file}")
