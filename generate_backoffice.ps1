$pages = @(
    @{ Name = "dashboard"; Title = "Overview"; ActiveKey = "__DASH_ACTIVE__" },
    @{ Name = "orders"; Title = "Orders"; ActiveKey = "__ORDERS_ACTIVE__" },
    @{ Name = "customers"; Title = "Customers"; ActiveKey = "__CUSTOMERS_ACTIVE__" },
    @{ Name = "products"; Title = "Products"; ActiveKey = "__PRODUCTS_ACTIVE__" },
    @{ Name = "analytics"; Title = "Analytics"; ActiveKey = "__ANALYTICS_ACTIVE__" },
    @{ Name = "inventory"; Title = "Inventory"; ActiveKey = "__INVENTORY_ACTIVE__" },
    @{ Name = "reviews"; Title = "Reviews"; ActiveKey = "__REVIEWS_ACTIVE__" }
)

$template = @"
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__PAGE_TITLE__ — Stackly Cosmetics Backoffice</title>
  <link rel="stylesheet" href="style.css" />
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script src="js/auth.js"></script>
  <script>
    document.addEventListener('DOMContentLoaded', () => {
      // Protect routes
      if (!authIsLoggedIn()) {
        window.location.href = 'login.html';
        return;
      }
      
      const user = authGetUser();
      if (user) {
        document.getElementById('sb-name').textContent = user.name;
        document.getElementById('sb-role').textContent = user.role;
        document.getElementById('sb-avatar').textContent = (user.name.charAt(0) || 'U').toUpperCase();
        document.getElementById('topbarAvatar').textContent = (user.name.charAt(0) || 'U').toUpperCase();
      }

      // Mobile Sidebar toggle
      const menuBtn = document.getElementById('mobileMenuBtn');
      const closeBtn = document.getElementById('sidebarClose');
      const sidebar = document.getElementById('sidebar');
      if (menuBtn && closeBtn && sidebar) {
        menuBtn.addEventListener('click', () => sidebar.classList.add('open'));
        closeBtn.addEventListener('click', () => sidebar.classList.remove('open'));
      }
    });
  </script>
</head>
<body class="dashboard-body">

<div class="dashboard-layout">
  <!-- Sidebar -->
  <aside class="dashboard-sidebar" id="sidebar">
    <div class="sidebar-header">
      <a href="index.html" class="sidebar-logo"><img src="images/logo-stackly.webp" alt="Stackly" /></a>
      <button class="sidebar-close" id="sidebarClose">✕</button>
    </div>
    
    <div class="sidebar-user">
      <div class="sidebar-user-avatar" id="sb-avatar">U</div>
      <div>
        <div class="sidebar-user-name" id="sb-name">User</div>
        <div class="sidebar-user-role" id="sb-role">Role</div>
      </div>
    </div>
    
    <nav class="sidebar-nav">
      <div class="nav-label">Main Menu</div>
      <a href="dashboard.html" class="sidebar-link __DASH_ACTIVE__">Overview</a>
      <a href="orders.html" class="sidebar-link __ORDERS_ACTIVE__">Orders</a>
      <a href="customers.html" class="sidebar-link __CUSTOMERS_ACTIVE__">Customers</a>
      <a href="reviews.html" class="sidebar-link __REVIEWS_ACTIVE__">Reviews</a>
      
      <div data-role="admin-only">
        <div class="nav-label" style="margin-top:1.5rem;">Admin Store Management</div>
        <a href="products.html" class="sidebar-link __PRODUCTS_ACTIVE__">Products</a>
        <a href="inventory.html" class="sidebar-link __INVENTORY_ACTIVE__">Inventory</a>
        <a href="analytics.html" class="sidebar-link __ANALYTICS_ACTIVE__">Analytics</a>
      </div>
    </nav>
    
    <div class="sidebar-footer">
      <button onclick="authLogout()" class="btn-sm" style="width:100%; text-align:center; color:#ef4444; border-color:#ef4444;">Logout</button>
    </div>
  </aside>

  <!-- Main Content -->
  <main class="dashboard-main">
    <header class="dashboard-topbar">
      <div style="display:flex;align-items:center;gap:1rem;">
        <button class="mobile-menu-btn" id="mobileMenuBtn">☰</button>
        <h1 class="dashboard-title">__PAGE_TITLE__</h1>
      </div>
      <div class="topbar-right">
        <a href="index.html" class="btn-sm">Storefront</a>
        <div class="sidebar-user-avatar" id="topbarAvatar" style="background:#42261c; color:white; width:36px; height:36px; cursor:pointer;">U</div>
      </div>
    </header>

    <div class="dashboard-content">
      __PAGE_CONTENT__
    </div>
  </main>
</div>

</body>
</html>
"@

$dashboardContent = @"
  <div class="dash-stats-grid">
    <div class="dash-stat-card">
      <div class="dash-stat-icon" style="background:rgba(201,168,76,0.1);color:#c9a84c;">$</div>
      <div class="dash-stat-info"><h4>Total Revenue</h4><div class="val">$24,590</div></div>
    </div>
    <div class="dash-stat-card">
      <div class="dash-stat-icon" style="background:rgba(16,185,129,0.1);color:#10b981;">#</div>
      <div class="dash-stat-info"><h4>Orders</h4><div class="val">1,248</div></div>
    </div>
    <div class="dash-stat-card">
      <div class="dash-stat-icon" style="background:rgba(59,130,246,0.1);color:#3b82f6;">👤</div>
      <div class="dash-stat-info"><h4>Customers</h4><div class="val">8,432</div></div>
    </div>
    <div class="dash-stat-card">
      <div class="dash-stat-icon" style="background:rgba(245,158,11,0.1);color:#f59e0b;">★</div>
      <div class="dash-stat-info"><h4>Avg Rating</h4><div class="val">4.8</div></div>
    </div>
  </div>

  <div class="dash-row">
    <div class="dash-panel">
      <div class="dash-panel-header">
        <h3 class="dash-panel-title">Sales Overview</h3>
      </div>
      <div class="chart-container">
        <canvas id="salesChart"></canvas>
      </div>
    </div>
    
    <div class="dash-panel">
      <div class="dash-panel-header">
        <h3 class="dash-panel-title">Recent Orders</h3>
        <a href="orders.html" class="btn-sm">View All</a>
      </div>
      <div class="table-wrapper">
        <table class="dash-table">
          <thead><tr><th>Order</th><th>Status</th><th>Total</th></tr></thead>
          <tbody>
            <tr><td>#ORD-893</td><td><span class="status-badge status-completed">Delivered</span></td><td>$124.00</td></tr>
            <tr><td>#ORD-894</td><td><span class="status-badge status-processing">Processing</span></td><td>$89.50</td></tr>
            <tr><td>#ORD-895</td><td><span class="status-badge status-pending">Pending</span></td><td>$210.00</td></tr>
            <tr><td>#ORD-896</td><td><span class="status-badge status-completed">Delivered</span></td><td>$45.00</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    document.addEventListener("DOMContentLoaded", function() {
      const ctx = document.getElementById('salesChart').getContext('2d');
      new Chart(ctx, {
        type: 'line',
        data: {
          labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
          datasets: [{
            label: 'Sales ($)',
            data: [1200, 1900, 1500, 2200, 1800, 2800, 3100],
            borderColor: '#42261c',
            backgroundColor: 'rgba(66, 38, 28, 0.1)',
            tension: 0.4,
            fill: true
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false }
          }
        }
      });
    });
  </script>
"@

$ordersContent = @"
  <div class="dash-panel">
    <div class="dash-panel-header">
      <h3 class="dash-panel-title">All Orders</h3>
    </div>
    <div class="table-wrapper">
      <table class="dash-table">
        <thead><tr><th>Order ID</th><th>Customer</th><th>Date</th><th>Status</th><th>Total</th></tr></thead>
        <tbody>
          <tr><td>#ORD-893</td><td>Emma Watson</td><td>Today</td><td><span class="status-badge status-completed">Delivered</span></td><td>$124.00</td></tr>
          <tr><td>#ORD-894</td><td>John Doe</td><td>Today</td><td><span class="status-badge status-processing">Processing</span></td><td>$89.50</td></tr>
          <tr><td>#ORD-895</td><td>Alice Smith</td><td>Yesterday</td><td><span class="status-badge status-pending">Pending</span></td><td>$210.00</td></tr>
          <tr><td>#ORD-896</td><td>Bob Johnson</td><td>Yesterday</td><td><span class="status-badge status-cancelled">Cancelled</span></td><td>$45.00</td></tr>
        </tbody>
      </table>
    </div>
  </div>
"@

$customersContent = @"
  <div class="dash-panel">
    <div class="dash-panel-header">
      <h3 class="dash-panel-title">Customer Directory</h3>
    </div>
    <div class="table-wrapper">
      <table class="dash-table">
        <thead><tr><th>Name</th><th>Email</th><th>Total Spent</th><th>Orders</th></tr></thead>
        <tbody>
          <tr><td>Emma Watson</td><td>emma@example.com</td><td>$845.00</td><td>8</td></tr>
          <tr><td>John Doe</td><td>john@example.com</td><td>$210.50</td><td>2</td></tr>
          <tr><td>Alice Smith</td><td>alice@example.com</td><td>$1,240.00</td><td>15</td></tr>
        </tbody>
      </table>
    </div>
  </div>
"@

$productsContent = @"
  <div class="dash-panel">
    <div class="dash-panel-header">
      <h3 class="dash-panel-title">Product Catalog</h3>
      <button class="btn-sm" style="background:var(--color-brown); color:white;">Add Product</button>
    </div>
    <div class="table-wrapper">
      <table class="dash-table">
        <thead><tr><th>Product</th><th>Category</th><th>Price</th><th>Status</th></tr></thead>
        <tbody>
          <tr><td>LumiDrop Serum</td><td>Skincare</td><td>$120.00</td><td><span class="status-badge status-completed">Active</span></td></tr>
          <tr><td>HydraGlow Moisturizer</td><td>Skincare</td><td>$85.00</td><td><span class="status-badge status-completed">Active</span></td></tr>
          <tr><td>Rose Water Mist</td><td>Toner</td><td>$45.00</td><td><span class="status-badge status-pending">Draft</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
"@

$analyticsContent = @"
  <div class="dash-row">
    <div class="dash-panel">
      <h3 class="dash-panel-title" style="margin-bottom:1.5rem;">Revenue by Category</h3>
      <div class="chart-container">
        <canvas id="categoryChart"></canvas>
      </div>
    </div>
    <div class="dash-panel">
      <h3 class="dash-panel-title" style="margin-bottom:1.5rem;">Traffic Sources</h3>
      <div class="chart-container">
        <canvas id="trafficChart"></canvas>
      </div>
    </div>
  </div>
  <script>
    document.addEventListener("DOMContentLoaded", function() {
      new Chart(document.getElementById('categoryChart').getContext('2d'), {
        type: 'doughnut',
        data: {
          labels: ['Skincare', 'Makeup', 'Haircare'],
          datasets: [{ data: [55, 30, 15], backgroundColor: ['#42261c', '#c9a84c', '#e2e8f0'] }]
        },
        options: { responsive: true, maintainAspectRatio: false }
      });
      new Chart(document.getElementById('trafficChart').getContext('2d'), {
        type: 'bar',
        data: {
          labels: ['Direct', 'Social', 'Organic', 'Referral'],
          datasets: [{ label: 'Visitors', data: [4000, 3000, 2000, 1000], backgroundColor: '#42261c' }]
        },
        options: { responsive: true, maintainAspectRatio: false }
      });
    });
  </script>
"@

$inventoryContent = @"
  <div class="dash-panel">
    <div class="dash-panel-header">
      <h3 class="dash-panel-title">Inventory Management</h3>
    </div>
    <div class="table-wrapper">
      <table class="dash-table">
        <thead><tr><th>SKU</th><th>Product</th><th>Stock Level</th><th>Status</th></tr></thead>
        <tbody>
          <tr><td>SKU-001</td><td>LumiDrop Serum</td><td>450</td><td><span class="status-badge status-completed">In Stock</span></td></tr>
          <tr><td>SKU-002</td><td>HydraGlow Moisturizer</td><td>12</td><td><span class="status-badge status-pending">Low Stock</span></td></tr>
          <tr><td>SKU-003</td><td>Rose Water Mist</td><td>0</td><td><span class="status-badge status-cancelled">Out of Stock</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
"@

$reviewsContent = @"
  <div class="dash-panel">
    <div class="dash-panel-header">
      <h3 class="dash-panel-title">Customer Reviews</h3>
    </div>
    <div class="table-wrapper">
      <table class="dash-table">
        <thead><tr><th>Customer</th><th>Product</th><th>Rating</th><th>Review</th></tr></thead>
        <tbody>
          <tr><td>Emma W.</td><td>LumiDrop Serum</td><td>★★★★★</td><td>"Absolutely amazing product!"</td></tr>
          <tr><td>John D.</td><td>HydraGlow Moisturizer</td><td>★★★★☆</td><td>"Very hydrating, but a bit thick."</td></tr>
          <tr><td>Alice S.</td><td>Rose Water Mist</td><td>★★★★★</td><td>"So refreshing in the morning."</td></tr>
        </tbody>
      </table>
    </div>
  </div>
"@

foreach ($page in $pages) {
    $content = $template.Replace("__PAGE_TITLE__", $page.Title)
    
    # Reset all active states
    foreach ($p in $pages) {
        $content = $content.Replace($p.ActiveKey, "")
    }
    
    # Set current active state
    $content = $content.Replace($page.ActiveKey, "active")
    
    # Inject page specific content
    $pageContent = ""
    switch ($page.Name) {
        "dashboard" { $pageContent = $dashboardContent }
        "orders" { $pageContent = $ordersContent }
        "customers" { $pageContent = $customersContent }
        "products" { $pageContent = $productsContent }
        "analytics" { $pageContent = $analyticsContent }
        "inventory" { $pageContent = $inventoryContent }
        "reviews" { $pageContent = $reviewsContent }
    }
    
    $content = $content.Replace("__PAGE_CONTENT__", $pageContent)
    
    $outPath = Join-Path -Path "." -ChildPath "$($page.Name).html"
    Set-Content -Path $outPath -Value $content -Encoding UTF8
    Write-Host "Generated $($page.Name).html"
}
