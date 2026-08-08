css_overrides = """
/* ==========================================================================
   Premium Dark Theme Override (Navbar & Main Header)
   ========================================================================== */
.navbar {
    background-color: #0b0f19 !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}
.nav-links a {
    color: #e2e8f0 !important;
}
.nav-links a:hover, .nav-links a.active {
    color: var(--accent-color) !important;
}
.nav-lang-switcher i {
    color: #94a3b8 !important;
}
.nav-lang-switcher select {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: #e2e8f0 !important;
}
.nav-lang-switcher select option {
    background: #0b0f19;
    color: #e2e8f0;
}
.mobile-menu-btn {
    color: #e2e8f0 !important;
}

/* Main Header Premium Styling */
.main-header {
    background: linear-gradient(180deg, #0b0f19 0%, #111827 100%) !important;
    padding: 5rem 1rem 4rem !important;
    position: relative;
}
.main-header::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--accent-color), transparent);
    opacity: 0.5;
}
.main-header h1 {
    color: #ffffff !important;
    font-size: 4rem !important;
    letter-spacing: -1px;
    text-shadow: 0 4px 30px rgba(0, 102, 255, 0.4);
}
.main-header p {
    color: #94a3b8 !important;
    font-size: 1.25rem !important;
    font-weight: 300;
}
"""

with open('style.css', 'a', encoding='utf-8') as f:
    f.write(css_overrides)

print("Applied premium dark theme overrides to style.css")
