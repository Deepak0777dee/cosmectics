import os

css_append = """
/* ==========================================
   AUTH PAGES (Login / Signup)
   ========================================== */
.auth-layout {
  display: flex;
  min-height: 100vh;
  background-color: var(--color-white);
}

.auth-image-side {
  flex: 1;
  position: relative;
  display: none;
}

@media (min-width: 992px) {
  .auth-image-side {
    display: block;
  }
}

.auth-image-side img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.auth-image-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  padding: 4rem;
  background: linear-gradient(to top, rgba(66,38,28,0.9), transparent);
  color: var(--color-white);
}

.auth-image-overlay h2 {
  font-family: var(--font-heading);
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.auth-back-link {
  position: absolute;
  top: 2rem;
  left: 2rem;
  color: var(--color-white);
  text-decoration: none;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  font-weight: 500;
  background: rgba(0,0,0,0.2);
  padding: 0.5rem 1rem;
  border-radius: 20px;
  backdrop-filter: blur(5px);
}

.auth-form-side {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 2rem;
}

.auth-form-container {
  width: 100%;
  max-width: 400px;
}

.auth-title {
  font-family: var(--font-heading);
  font-size: 2.5rem;
  color: var(--color-brown);
  margin-bottom: 0.5rem;
}

.auth-subtitle {
  color: #666;
  margin-bottom: 2.5rem;
  font-size: 0.95rem;
}

.auth-form .form-group {
  margin-bottom: 1.5rem;
}

.auth-form label {
  display: block;
  margin-bottom: 0.5rem;
  font-size: 0.85rem;
  font-weight: 500;
  color: var(--color-brown);
}

.auth-form input[type="email"],
.auth-form input[type="password"],
.auth-form input[type="text"] {
  width: 100%;
  padding: 0.8rem 1rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-family: var(--font-body);
  font-size: 1rem;
  transition: border-color 0.3s;
}

.auth-form input:focus {
  outline: none;
  border-color: var(--color-brown);
}

.form-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  font-size: 0.85rem;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
  margin: 0;
}

.forgot-link {
  color: var(--color-brown);
  text-decoration: underline;
}

.auth-submit-btn {
  width: 100%;
  padding: 1rem;
  background-color: var(--color-brown);
  color: var(--color-white);
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  transition: opacity 0.3s;
  margin-bottom: 1.5rem;
}

.auth-submit-btn:hover {
  opacity: 0.9;
}

.form-footer {
  text-align: center;
  font-size: 0.9rem;
  color: #666;
}

.form-footer a {
  color: var(--color-brown);
  font-weight: 600;
  text-decoration: underline;
}

.error-msg {
  color: #ef4444;
  font-size: 0.75rem;
  margin-top: 0.25rem;
  display: block;
  min-height: 15px;
}

.password-strength {
  height: 4px;
  background: #eee;
  margin-top: 0.5rem;
  border-radius: 2px;
  transition: all 0.3s;
  width: 0%;
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_append)
print("Auth styles appended.")
