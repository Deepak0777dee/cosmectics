import os

css_append = """
/* ==========================================
   BACK OFFICE DASHBOARD STYLES
   ========================================== */
.dashboard-body {
  background-color: #f8f9fa;
  color: #333;
  margin: 0;
  font-family: var(--font-body);
}

.dashboard-layout {
  display: flex;
  min-height: 100vh;
}

/* Sidebar */
.dashboard-sidebar {
  width: 250px;
  background-color: var(--color-brown);
  color: var(--color-white);
  display: flex;
  flex-direction: column;
  transition: transform 0.3s ease;
  z-index: 1000;
}

.sidebar-header {
  padding: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.sidebar-logo img {
  height: 24px;
  filter: brightness(0) invert(1);
}

.sidebar-close {
  display: none;
  background: none;
  border: none;
  color: var(--color-white);
  cursor: pointer;
}

.sidebar-user {
  padding: 1.5rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.sidebar-user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background-color: rgba(255,255,255,0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  font-size: 1.1rem;
}

.sidebar-user-name {
  font-weight: 600;
  font-size: 0.9rem;
}

.sidebar-user-role {
  font-size: 0.75rem;
  opacity: 0.7;
}

.sidebar-nav {
  padding: 1.5rem 0;
  flex: 1;
}

.nav-label {
  padding: 0 1.5rem;
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  opacity: 0.5;
  margin-bottom: 0.5rem;
}

.sidebar-link {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.8rem 1.5rem;
  color: rgba(255,255,255,0.8);
  text-decoration: none;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.sidebar-link svg {
  width: 18px;
  height: 18px;
}

.sidebar-link:hover, .sidebar-link.active {
  background-color: rgba(255,255,255,0.1);
  color: var(--color-white);
  border-left: 3px solid var(--color-white);
}

.sidebar-footer {
  padding: 1.5rem;
  border-top: 1px solid rgba(255,255,255,0.1);
}

/* Main Content Area */
.dashboard-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow-x: hidden;
}

.dashboard-topbar {
  background-color: var(--color-white);
  padding: 1rem 2rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #eee;
}

.mobile-menu-btn {
  display: none;
  background: none;
  border: none;
  cursor: pointer;
  padding: 0.5rem;
}

.dashboard-title {
  font-family: var(--font-heading);
  font-size: 1.5rem;
  color: var(--color-brown);
}

.topbar-right {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.dashboard-content {
  padding: 2rem;
  flex: 1;
  overflow-y: auto;
}

/* Dashboard Grid & Cards */
.dash-stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.dash-stat-card {
  background: var(--color-white);
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.02);
  display: flex;
  align-items: center;
  gap: 1rem;
}

.dash-stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dash-stat-info h4 {
  font-size: 0.8rem;
  color: #666;
  margin-bottom: 0.25rem;
  font-weight: 500;
}

.dash-stat-info .val {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-brown);
}

.dash-row {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.dash-panel {
  background: var(--color-white);
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.02);
  padding: 1.5rem;
}

.dash-panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.dash-panel-title {
  font-family: var(--font-heading);
  font-size: 1.2rem;
  color: var(--color-brown);
}

/* Charts Placeholder */
.chart-container {
  position: relative;
  height: 300px;
  width: 100%;
}

/* Tables */
.table-wrapper {
  overflow-x: auto;
}

.dash-table {
  width: 100%;
  border-collapse: collapse;
}

.dash-table th, .dash-table td {
  padding: 1rem;
  text-align: left;
  border-bottom: 1px solid #eee;
  font-size: 0.9rem;
}

.dash-table th {
  color: #666;
  font-weight: 500;
  text-transform: uppercase;
  font-size: 0.75rem;
  letter-spacing: 0.5px;
}

/* Badges */
.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
}

.status-completed { background: #dcfce7; color: #166534; }
.status-pending { background: #fef9c3; color: #854d0e; }
.status-processing { background: #dbeafe; color: #1e40af; }
.status-cancelled { background: #fee2e2; color: #991b1b; }

/* Buttons */
.btn-sm {
  padding: 0.4rem 0.8rem;
  font-size: 0.8rem;
  border-radius: 4px;
  text-decoration: none;
  cursor: pointer;
  border: 1px solid #ddd;
  background: var(--color-white);
  color: var(--color-brown);
  transition: all 0.2s;
}

.btn-sm:hover {
  background: #f8f9fa;
}

/* Mobile Responsive */
@media (max-width: 992px) {
  .dash-row {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .dashboard-sidebar {
    position: fixed;
    top: 0;
    left: 0;
    height: 100vh;
    transform: translateX(-100%);
  }
  
  .dashboard-sidebar.open {
    transform: translateX(0);
  }
  
  .sidebar-close {
    display: block;
  }
  
  .mobile-menu-btn {
    display: block;
  }
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_append)
print("Backoffice styles appended.")
