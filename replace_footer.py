import os
import re
import glob

css_content = """
/* New Dark Footer Styles */
.footer-dark {
  background-color: #1a1a1a;
  color: #ffffff;
  padding: 5rem 0 2rem;
  font-family: var(--font-body);
}

.footer-grid-4 {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.5fr;
  gap: 3rem;
  margin-bottom: 4rem;
}

.footer-col-dark h4 {
  font-family: var(--font-body);
  font-size: 1.1rem;
  font-weight: 600;
  margin-bottom: 1.5rem;
  color: #ffffff;
}

.footer-col-dark ul {
  list-style: none;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.footer-col-dark ul a {
  color: #a0a0a0;
  text-decoration: none;
  font-size: 0.95rem;
  transition: color 0.3s;
}

.footer-col-dark ul a:hover {
  color: #f48a58;
}

.social-icons-dark {
  display: flex;
  gap: 1rem;
}

.social-icons-dark a {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.05);
  color: #a0a0a0;
  transition: all 0.3s;
}

.social-icons-dark a:hover {
  background: var(--color-brown);
  color: #ffffff;
}

.contact-info-col ul li {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  color: #a0a0a0;
  font-size: 0.95rem;
  line-height: 1.5;
}

.contact-icon {
  flex-shrink: 0;
  margin-top: 0.15rem;
}

.footer-bottom-dark {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: #a0a0a0;
  font-size: 0.9rem;
}

.footer-bottom-links {
  display: flex;
  gap: 2rem;
}

.footer-bottom-links a {
  color: #a0a0a0;
  text-decoration: none;
  transition: color 0.3s;
}

.footer-bottom-links a:hover {
  color: #ffffff;
}

@media (max-width: 992px) {
  .footer-grid-4 {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 768px) {
  .footer-grid-4 {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  .footer-bottom-dark {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
}
"""

html_footer = """    <footer class="footer-dark">
        <div class="container">
            <div class="footer-grid-4">
                <div class="footer-col-dark">
                    <a href="index.html" class="logo">
                        <img src="images/logo-stackly.webp" alt="Stackly Logo" style="filter: brightness(0) invert(1); height: 35px; margin-bottom: 1.5rem;">
                    </a>
                    <p style="color: #a0a0a0; font-size: 0.95rem; line-height: 1.7; margin-bottom: 2rem;">We redefine your skincare routine with uncompromising natural quality, transparency, and premium care.</p>
                    <div class="social-icons-dark">
                        <a href="404.html" aria-label="Facebook"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-facebook"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path></svg></a>
                        <a href="404.html" aria-label="X (Twitter)"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-twitter"><path d="M23 3a10.9 10.9 0 0 1-3.14 1.53 4.48 4.48 0 0 0-7.86 3v1A10.66 10.66 0 0 1 3 4s-4 9 5 13a11.64 11.64 0 0 1-7 2c9 5 20 0 20-11.5a4.5 4.5 0 0 0-.08-.83A7.72 7.72 0 0 0 23 3z"></path></svg></a>
                        <a href="404.html" aria-label="YouTube"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-youtube"><path d="M22.54 6.42a2.78 2.78 0 0 0-1.94-2C18.88 4 12 4 12 4s-6.88 0-8.6.46a2.78 2.78 0 0 0-1.94 2A29 29 0 0 0 1 11.75a29 29 0 0 0 .46 5.33 2.78 2.78 0 0 0 1.94 2c1.72.46 8.6.46 8.6.46s6.88 0 8.6-.46a2.78 2.78 0 0 0 1.94-2 29 29 0 0 0 .46-5.33 29 29 0 0 0-.46-5.33z"></path><polygon points="9.75 15.02 15.5 11.75 9.75 8.48 9.75 15.02"></polygon></svg></a>
                        <a href="404.html" aria-label="Instagram"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-instagram"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg></a>
                    </div>
                </div>
                <div class="footer-col-dark">
                    <h4>Explore</h4>
                    <ul>
                        <li><a href="index.html">Home</a></li>
                        <li><a href="shop.html">Shop</a></li>
                        <li><a href="benefits.html">Benefits</a></li>
                        <li><a href="404.html">Sustainability</a></li>
                    </ul>
                </div>
                <div class="footer-col-dark">
                    <h4>Company</h4>
                    <ul>
                        <li><a href="about.html">About Us</a></li>
                        <li><a href="contact.html">Contact Us</a></li>
                        <li><a href="404.html">Careers</a></li>
                        <li><a href="404.html">Press</a></li>
                    </ul>
                </div>
                <div class="footer-col-dark contact-info-col">
                    <h4>Contact Info</h4>
                    <ul>
                        <li>
                            <svg class="contact-icon" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f48a58" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>
                            <span>MMR Complex, Chinna Thirupathi,<br>Salem, TN 636008, India</span>
                        </li>
                        <li>
                            <svg class="contact-icon" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f48a58" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>
                            <span>info@thestackly.com</span>
                        </li>
                        <li>
                            <svg class="contact-icon" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f48a58" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
                            <span>+91 67585 85497</span>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom-dark">
                <p>&copy; 2026 Stackly Cosmetics. All Rights Reserved.</p>
                <div class="footer-bottom-links">
                    <a href="404.html">Privacy Policy</a>
                    <a href="404.html">Terms of Service</a>
                </div>
            </div>
        </div>
    </footer>"""

workspace = "c:/Users/D-ROCK/Desktop/cosmectics"

# 1. Append CSS
with open(os.path.join(workspace, "style.css"), "a", encoding="utf-8") as f:
    f.write(css_content)

# 2. Replace HTML
html_files = glob.glob(os.path.join(workspace, "*.html"))
pattern = re.compile(r'<footer class="footer">.*?</footer>', re.DOTALL)

for html_file in html_files:
    with open(html_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if pattern.search(content):
        new_content = pattern.sub(html_footer, content)
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated footer in {os.path.basename(html_file)}")
