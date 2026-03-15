import os

files_to_update = ['index.html', 'bookings.html', 'halls.html', 'utensils.html']

khata_link = """                    <li class="nav-item">
                        <a href="khata.html" class="nav-link">
                            <i class='bx bx-book-bookmark nav-icon'></i>
                            <span class="nav-text">Digital Khata</span>
                        </a>
                    </li>"""

sidebar_footer = """            <div class="sidebar-footer" style="display: flex; flex-direction: column; gap: 0.5rem;">
                <button type="button" class="nav-link" id="openCalculatorBtn" style="border:none; cursor:pointer; width:100%; text-align:left; background:transparent;">
                    <i class='bx bx-calculator nav-icon'></i>
                    <span class="nav-text">Calculator</span>
                </button>
                <a href="#" class="nav-link">
                    <i class='bx bxs-cog nav-icon'></i>
                    <span class="nav-text">Settings</span>
                </a>
            </div>"""

calculator_html = """    <!-- Floating Calculator -->
    <div class="calculator-modal" id="calculatorModal">
        <div class="calc-header">
            <span>Quick Calculator</span>
            <button id="closeCalcBtn"><i class='bx bx-x'></i></button>
        </div>
        <div class="calc-display" id="calcDisplay">0</div>
        <div class="calc-keys">
            <button class="clear-btn" onclick="calcAction('C')">C</button>
            <button class="operator" onclick="calcAction('/')">/</button>
            <button class="operator" onclick="calcAction('*')">*</button>
            <button class="operator" onclick="calcAction('-')">-</button>
            
            <button onclick="calcAction('7')">7</button>
            <button onclick="calcAction('8')">8</button>
            <button onclick="calcAction('9')">9</button>
            <button class="operator" onclick="calcAction('+')" style="grid-row: span 2;">+</button>
            
            <button onclick="calcAction('4')">4</button>
            <button onclick="calcAction('5')">5</button>
            <button onclick="calcAction('6')">6</button>
            
            <button onclick="calcAction('1')">1</button>
            <button onclick="calcAction('2')">2</button>
            <button onclick="calcAction('3')">3</button>
            <button class="equals" onclick="calcAction('=')" style="grid-row: span 2;">=</button>
            
            <button onclick="calcAction('0')" style="grid-column: span 2;">0</button>
            <button onclick="calcAction('.')">.</button>
        </div>
    </div>
"""

for fname in files_to_update:
    if not os.path.exists(fname): continue
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Add Khata link right before Customers link
    if 'khata.html' not in content:
        content = content.replace("""                    <li class="nav-item">
                        <a href="#" class="nav-link">
                            <i class='bx bxs-group nav-icon'></i>
                            <span class="nav-text">Customers</span>
                        </a>
                    </li>""", f"""{khata_link}
                    <li class="nav-item">
                        <a href="#" class="nav-link">
                            <i class='bx bxs-group nav-icon'></i>
                            <span class="nav-text">Customers</span>
                        </a>
                    </li>""")
    
    # 2. Add Sidebar Footer
    if 'openCalculatorBtn' not in content:
        content = content.replace("""            <div class="sidebar-footer">
                <a href="#" class="nav-link">
                    <i class='bx bxs-cog nav-icon'></i>
                    <span class="nav-text">Settings</span>
                </a>
            </div>""", sidebar_footer)

    # 3. Inject Calculator HTML before closing body if not present
    if 'id="calculatorModal"' not in content:
        content = content.replace('</body>', f'{calculator_html}\n</body>')
        
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated files successfully.")
