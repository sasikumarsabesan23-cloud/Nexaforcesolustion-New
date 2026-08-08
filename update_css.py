import os
import glob

# 1. Append CSS
new_css = """
/* ==========================================================================
   Multi-Language Splash & Selectors
   ========================================================================== */
.lang-modal-overlay {
  position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(18, 22, 31, 0.95);
  display: flex; align-items: center; justify-content: center;
  z-index: 99999; backdrop-filter: blur(8px); opacity: 1; transition: opacity 0.5s ease;
}
.lang-modal-overlay.hidden { opacity: 0; pointer-events: none; }
.lang-modal {
  background: var(--white); padding: 3rem; border-radius: 12px;
  box-shadow: var(--shadow-lg); text-align: center; max-width: 500px; width: 90%;
  transform: translateY(0); transition: transform 0.5s ease;
}
.lang-modal-overlay.hidden .lang-modal { transform: translateY(20px); }
.lang-modal h2 { margin-bottom: 2rem; font-size: 1.8rem; }
.lang-options { display: grid; grid-template-columns: 1fr; gap: 1rem; }
.lang-btn {
  background: var(--bg-color); border: 2px solid var(--border-color); padding: 1rem;
  border-radius: 8px; font-size: 1.1rem; font-weight: 600; color: var(--primary-color);
  cursor: pointer; transition: var(--transition); display: flex; align-items: center; justify-content: center; gap: 0.5rem;
}
.lang-btn:hover { border-color: var(--accent-color); background: rgba(0, 102, 255, 0.05); transform: translateY(-2px); }
.nav-lang-switcher { display: flex; align-items: center; margin-left: 1rem; }
.nav-lang-switcher select {
  padding: 0.5rem; border-radius: 4px; border: 1px solid var(--border-color);
  font-family: var(--font-body); background: var(--bg-color); cursor: pointer; color: var(--primary-color); font-weight: 500;
}
/* Hide default google translate UI */
.skiptranslate iframe { display: none !important; }
body { top: 0 !important; }

/* ==========================================================================
   Split Hero (Home Page)
   ========================================================================== */
.split-hero { display: flex; min-height: 85vh; margin-top: -80px; padding-top: 80px; flex-wrap: wrap;}
.split-side {
  flex: 1; min-width: 300px; display: flex; flex-direction: column; justify-content: center;
  align-items: center; text-align: center; padding: 4rem 2rem; transition: all 0.5s ease;
  position: relative; overflow: hidden;
}
.split-side::before {
  content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0;
  background-size: cover; background-position: center; z-index: 1; transition: transform 0.5s ease;
}
.split-side-left::before { background-image: linear-gradient(135deg, rgba(0, 59, 153, 0.9) 0%, rgba(0, 30, 80, 0.95) 100%), url('https://images.unsplash.com/photo-1542744173-8e7e53415bb0?auto=format&fit=crop&q=80'); }
.split-side-right::before { background-image: linear-gradient(135deg, rgba(122, 132, 143, 0.9) 0%, rgba(60, 70, 80, 0.95) 100%), url('https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&q=80'); }
.split-side:hover { flex: 1.1; }
.split-side:hover::before { transform: scale(1.05); }
.split-content { position: relative; z-index: 2; color: var(--white); max-width: 500px; }
.split-content h2 { color: var(--white); font-size: 3.5rem; margin-bottom: 1rem; }
.split-content p { font-size: 1.2rem; opacity: 0.9; margin-bottom: 2rem; }

/* ==========================================================================
   Job Categories Accordion
   ========================================================================== */
.categories-section { padding: 6rem 0; background: var(--white); }
.accordion-container { max-width: 900px; margin: 0 auto; }
.accordion-item { border: 1px solid var(--border-color); border-radius: 8px; margin-bottom: 1rem; overflow: hidden; }
.accordion-header {
  background: var(--bg-color); padding: 1.5rem 2rem; display: flex; justify-content: space-between;
  align-items: center; cursor: pointer; transition: var(--transition);
}
.accordion-header h3 { margin: 0; font-size: 1.25rem; color: var(--text-color); }
.accordion-header i { color: var(--primary-color); transition: transform 0.3s ease; }
.accordion-header:hover { background: #E2E8F0; }
.accordion-item.active .accordion-header { background: var(--primary-color); }
.accordion-item.active .accordion-header h3, .accordion-item.active .accordion-header i { color: var(--white); }
.accordion-item.active .accordion-header i { transform: rotate(180deg); }
.accordion-content { max-height: 0; overflow: hidden; transition: max-height 0.4s ease-out; background: var(--white); }
.accordion-item.active .accordion-content { max-height: 2000px; }
.job-list { padding: 2rem; display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 1rem; }
.job-list li { position: relative; padding-left: 1.5rem; font-size: 0.95rem; color: var(--text-color); }
.job-list li::before { content: '•'; color: var(--accent-color); font-size: 1.5rem; position: absolute; left: 0; top: -4px; }

/* ==========================================================================
   Multi-Step Form
   ========================================================================== */
.multi-step-form { position: relative; overflow: hidden; min-height: 450px; }
.form-step {
  position: absolute; top: 0; left: 0; width: 100%; opacity: 0; transform: translateX(50px);
  pointer-events: none; transition: all 0.4s ease;
}
.form-step.active { position: relative; opacity: 1; transform: translateX(0); pointer-events: auto; }
.form-step.completed { transform: translateX(-50px); }
.step-indicator { display: flex; justify-content: center; margin-bottom: 3rem; gap: 1rem; position: relative;}
.step-dot {
  width: 40px; height: 40px; border-radius: 50%; background: var(--bg-color); border: 2px solid var(--border-color);
  display: flex; align-items: center; justify-content: center; color: var(--text-color); font-weight: 600;
  position: relative; z-index: 2; transition: var(--transition);
}
.step-dot.active { background: var(--primary-color); color: var(--white); border-color: var(--primary-color); }
.step-dot.completed { background: var(--accent-color); color: var(--primary-color); border-color: var(--accent-color); }
.form-actions { display: flex; justify-content: space-between; margin-top: 2rem; padding-top: 2rem; border-top: 1px solid var(--border-color); }
@media (max-width: 768px) {
  .split-side { padding: 3rem 1rem; }
  .split-content h2 { font-size: 2.5rem; }
}
"""
with open('style.css', 'a', encoding='utf-8') as f:
    f.write(new_css)

print("CSS updated.")
