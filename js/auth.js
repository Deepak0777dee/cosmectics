/* ==========================================
   STACKLY — auth.js
   localStorage-based Auth + RBAC System
   Roles: Admin, Customer
   ========================================== */

const AUTH_KEY = 'stackly_user';

function authLogin(name, email, role, password) {
  const user = { name, email, role, password, loggedIn: true, ts: Date.now() };
  localStorage.setItem(AUTH_KEY, JSON.stringify(user));
  return user;
}

function authSignup(name, email, role, password) {
  const user = { name, email, role, password, loggedIn: true, ts: Date.now() };
  localStorage.setItem(AUTH_KEY, JSON.stringify(user));
  return user;
}

function authGetUser() {
  try {
    const raw = localStorage.getItem(AUTH_KEY);
    if (!raw) return null;
    const user = JSON.parse(raw);
    return user && user.loggedIn ? user : null;
  } catch { return null; }
}

function authIsLoggedIn() { return !!authGetUser(); }

function authLogout() {
  localStorage.removeItem(AUTH_KEY);
  window.location.href = 'login.html';
}

/* ---------- Sync Navbar (public pages) ---------- */
function authSyncNavbar() {
  const user = authGetUser();

  // Find the header icons container in the navbar
  const headerIcons = document.querySelector('.header-icons');
  
  if (headerIcons) {
    if (user) {
      const initial = (user.name || 'U')[0].toUpperCase();
      const firstName = user.name ? user.name.split(' ')[0] : 'User';
      
      // If admin, show backoffice link, else profile link
      const dashLink = 'dashboard.html';
      const dashLabel = user.role === 'Admin' ? 'Backoffice' : 'Dashboard';
      
      headerIcons.innerHTML = `
        <div class="nav-user-chip" id="nav-user-chip" style="display:flex; align-items:center; gap:0.5rem; cursor:pointer; position:relative; padding:0.3rem 0.6rem; border-radius:4px; transition:background 0.3s;">
          <div style="width:28px; height:28px; border-radius:50%; background:#42261c; color:white; display:flex; align-items:center; justify-content:center; font-weight:600; font-size:0.85rem;">${initial}</div>
          <span style="font-size:0.9rem; font-weight:500; color:#42261c;">${firstName}</span>
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#42261c" stroke-width="2.5"><path d="M6 9l6 6 6-6"/></svg>
          
          <div class="nav-user-dropdown" id="nav-user-dropdown" style="display:none; position:absolute; top:120%; right:0; background:white; box-shadow:0 10px 25px rgba(0,0,0,0.1); border-radius:8px; padding:0.5rem; min-width:180px; z-index:100; border:1px solid rgba(0,0,0,0.05);">
            <a href="${dashLink}" style="display:flex; align-items:center; gap:0.5rem; padding:0.7rem 1rem; color:#42261c; text-decoration:none; font-size:0.9rem; border-radius:4px;"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg> ${dashLabel}</a>
            <div style="height:1px; background:rgba(0,0,0,0.05); margin:0.3rem 0;"></div>
            <button onclick="authLogout()" style="width:100%; display:flex; align-items:center; gap:0.5rem; padding:0.7rem 1rem; color:#ef4444; background:transparent; border:none; text-align:left; font-size:0.9rem; border-radius:4px; cursor:pointer;"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg> Logout</button>
          </div>
        </div>
      `;

      const chip = document.getElementById('nav-user-chip');
      const dropdown = document.getElementById('nav-user-dropdown');
      
      if (chip && dropdown) {
        // Hover effects for the items
        dropdown.querySelectorAll('a, button').forEach(el => {
            el.addEventListener('mouseenter', () => el.style.background = 'rgba(0,0,0,0.04)');
            el.addEventListener('mouseleave', () => el.style.background = 'transparent');
        });

        chip.addEventListener('click', (e) => { 
            e.stopPropagation(); 
            const isVisible = dropdown.style.display === 'block';
            dropdown.style.display = isVisible ? 'none' : 'block';
        });
        document.addEventListener('click', () => { dropdown.style.display = 'none'; });
      }
    } else {
      // Not logged in -> Show default Login/Bag icons
      headerIcons.innerHTML = `
        <a href="login.html" class="icon-btn" style="text-decoration:none;"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg></a>
        <div class="divider"></div>
        <a href="404.html" class="icon-btn" style="text-decoration:none;"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg></a>
      `;
    }
  }
}

/* ---------- RBAC: Show/Hide elements by role ---------- */
function authApplyRBAC() {
  const user = authGetUser();
  if (!user) {
    // Hide all restricted elements if not logged in
    document.querySelectorAll('[data-role="admin-only"]').forEach(el => { el.style.display = 'none'; });
    document.querySelectorAll('[data-role="customer-only"]').forEach(el => { el.style.display = 'none'; });
    return;
  }
  
  const isAdmin = user.role === 'Admin';
  document.querySelectorAll('[data-role="customer-only"]').forEach(el => { el.style.display = isAdmin ? 'none' : ''; });
  document.querySelectorAll('[data-role="admin-only"]').forEach(el => { el.style.display = !isAdmin ? 'none' : ''; });
}

/* ---------- Init ---------- */
document.addEventListener('DOMContentLoaded', () => {
  authSyncNavbar();
  authApplyRBAC();
});
