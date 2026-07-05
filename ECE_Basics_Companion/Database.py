# database.py
import os



def generate_img_html(folder_path, width=400):
    html = ""
    if os.path.exists(folder_path):
        for file in sorted(os.listdir(folder_path)):
            if file.lower().endswith((".png", ".jpg", ".jpeg", ".gif")):
                # Use forward slashes for HTML paths
                img_path = folder_path.replace("\\", "/") + "/" + file
                html += f'<img src="{img_path}" width="{width}">\n'
    return html

# -------------------- TAB DEFINITIONS --------------------
TAB_TOPICS = {
    "Home": [
        "Electricity Basics",
        "History of Electronics",
        "Circuits",
        "Health & Safety",
        "Key Ideas",
        "Fun Facts"
    ],
    "Components": [
        "Resistor",
        "Capacitor",
        "Inductor",
        "Diode",
        "Inside Your Breadboard Kit"
    ],
    "Power Supply": [
        "All About Power Supplies",
        "Half-Wave Rectifier",
        "Full-Wave Rectifier",
        "Bridge Rectifier"
    ],
    "Tools & Equipment": [
        "Instruments",
        "Software",
        "Hand Tools",
        "Fabrication & Materials"
    ],
    "Formula Cheat Sheet": [
        "Ohm's Law and Power",
        "Charge & Current",
        "Series & Parallel Rules",
        "Resistance",
        "Capacitance (RC)",
        "Inductance (LR)"
    ],
    "Extras": [
        "Engineering Notation & Symbols",
        "Learning Resources (YouTube)",
        "Core Learning Websites",
        "Engineering References & Tools",
        "Study & Coding Tools",
        "GWA Calculator"
    ],
    "Help": [
        "About ECE Basics Companion",
        "How to Use This App",
        "References",
        "Motivation / Study Tips"
    ]
}

"""
==========================================()()()()()()()()()===========================================================
"""

# -------------------- HTML DATABASE --------------------
DATABASE_HTML = {
    "Home": {
        "Electricity Basics": f"""
            <h2>Electricity Basics</h2>
            <img src="assets/images/Home/ElectricityBasics/ECEIntro.jpg" width="450", height="250", align="center">
            <ul>
                <li>Electricity is the behavior of charged particles like electrons and protons in matter, where valence electrons determine how well a material conducts.</li>
                <li>Voltage is the electrical "pressure" or potential difference that pushes charges, measured in volts (V).</li>
                <li>Current is the rate of flow of charge, measured in amperes (A); 1 A = 1 coulomb/second.</li>
                <li>Resistance is how much a material opposes current, measured in ohms (Ω), and depends on material, length, and cross-sectional area.</li>
                <li>Conductors (e.g., copper) have low resistance; insulators (e.g., rubber) have high resistance; semiconductors (e.g., silicon) are in between.</li>
            </ul>
            <img src="assets/images/Home/ElectricityBasics/OhmsLawDiag.jpg" width="300", height="250", align="center">
            <p><strong>Formula:</strong> V = I × R, where V = voltage, I = current, R = resistance.</p>
        """,

        "History of Electronics": f"""
            <h2>History of Electronics</h2>
            <img src="assets/images/Home/EvolutionOf ECE.png" width="500", height="400", align="center">
            
            <ul>
                <li>Electronics Timeline.</li>
                <li>Thales of Miletus (600 BC) – observed static electricity by rubbing amber with fur.</li>
                <li>Charles-Augustin de Coulomb (1785) – formulated Coulomb's Law, describing attraction/repulsion between charges.</li>
                <li>Alessandro Volta (1800) – invented the Voltaic Pile, the first true battery.</li>
                <li>Hans Christian Oersted (1820) – discovered that electric current creates magnetic fields.</li>
                <li>André-Marie Ampère (1827) – formulated electromagnetic force theory; unit of current (A) named after him.</li>
                <li>Michael Faraday (1831) – discovered electromagnetic induction; unit of capacitance (F) named after him.</li>
                <li>Georg Simon Ohm (1826) – defined relationship between voltage, current, resistance (Ohm's Law).</li>
                <li>J.J. Thomson (1897) – discovered the electron.</li>
                <li>Thomas Edison (1879) – patented the incandescent lamp and developed first electric power systems.</li>
                <li>Samuel Morse (1837) – invented telegraph and Morse code.</li>
                <li>Guglielmo Marconi (1895) – first wireless radio transmission.</li>
                <li>Fleming & De Forest (1904–1906) – vacuum diode and triode (early amplifiers).</li>
                <li>Bardeen, Shockley, Brattain (1948) – invented the transistor.</li>
                <li>Noyce & Kilby (1958) – developed integrated circuits (ICs).</li>
                <li>Nick Holonyak Jr. (1962) – invented visible-spectrum LED.</li>
            </ul>
        """,

        "Circuits": f"""
            <h2>Basic Circuits</h2>
            <img src="assets/images/Home/frontcoverCircuits.png" width="400", height="300", align="center">
            <h3>Parts of a Simple Circuit:</h3>
            <ul>
                <li>Source (Voltage Supply) – battery or generator provides energy.</li>
                <li>Conducting Path – wires that connect components.</li>
                <li>Control Element (Switch) – opens/closes current flow.</li>
                <li>Load (Resistance) – converts electrical energy into another form (light, motion, heat).</li>
            </ul>
            <img src="assets/images/Home/basicC.png" width="500", height="350", align="center">
            <p>Simplified analogy: like water in a pipe – battery pushes, wires carry, switch controls, load uses the flow.</p>
            <h3>Series Circuits</h3>
            <p>All components connected end-to-end, forming a single path. Current is the same everywhere. Removing one component breaks the circuit.</p>
            <h3>Parallel Circuits</h3>
            <p>Components connected side-by-side; each branch is independent. Removing one branch doesn’t stop current in others. Common in home wiring.</p>
            <h3>Combined Circuits</h3>
            <p>Combination of series and parallel connections. Often analyzed using series-parallel simplification.</p>
        """,

        "Health & Safety": f"""
            <h2>Health & Safety</h2>
            <h3>Effect of Electric Current on the Human Body</h3>
            <img src="assets/images/Home/Health.png" width="400", height="300", align="center">
        
            <h3>General Safety Practices</h3>
            <ul>
                <li>Always disconnect power and verify with a voltmeter before touching or modifying any circuit.</li>
                <li>Keep workspaces dry and clean; water, spills, and clutter increase shock and short-circuit risks.</li>
                <li>Use proper PPE such as insulated tools and safety glasses.</li>
                <li>Know emergency equipment locations: exits, fire extinguisher, first aid kit, eyewash, and safety shower.</li>
                <li>Even small currents (30–75 mA) can cause respiratory paralysis; a few hundred mA can be fatal.</li>
            </ul>
        
            <h3>⚠️ Electronics Lab Safety Guidelines</h3>
            <ul>
                <li>Unplug equipment before working.</li>
                <li>Insulate all live wires.</li>
                <li>Inspect cords and replace damaged ones.</li>
                <li>Use fume extraction when soldering.</li>
                <li>Keep flammable materials away from heat tools.</li>
                <li>No food or drinks in the lab.</li>
                <li>Avoid “octopus” wiring (multiple adapters chained together).</li>
                <li>Maintain proper grounding.</li>
                <li>Never play or run around electricity.</li>
            </ul>
        
            <p><strong>Simplified Rule:</strong> Treat electricity like fire — useful but dangerous. Always check power, stay dry, and stay alert.</p>
        """,

        "Key Ideas": f"""
            <h2>Key Ideas (Summary)</h2>
            {generate_img_html("assets/images/Home/KeyIdeas")}
        
            <ul>
                <li>All circuits are built from six basic quantities: voltage, current, resistance, charge, energy, and power.</li>
                <li>Ohm’s Law (V = IR) links voltage, current, and resistance and forms the backbone of DC circuit analysis.</li>
                <li>Series circuits share the same current; parallel circuits share the same voltage; combinations mix both behaviors.</li>
                <li>Passive components store or dissipate energy, while active components control and amplify signals.</li>
                <li>Simulation tools and lab instruments verify theoretical calculations using real or virtual measurements.</li>
            </ul>
        
            <h3>Expanded & Enriched Concepts</h3>
        
            <h4>1. The Six Fundamental Electrical Quantities</h4>
            <p>
                Voltage (V) is the electrical pressure driving electrons. Current (I) is the flow rate of charge.
                Resistance (R) opposes current flow. Charge (Q) measures total electron flow.
                Energy (W) is the ability to do work, while power (P) is the rate at which energy is used.
            </p>
        
            <p><strong>Key Relationships:</strong></p>
            <ul>
                <li>V = IR (Ohm’s Law)</li>
                <li>P = VI = I²R = V²/R</li>
                <li>Q = It</li>
                <li>W = Pt</li>
            </ul>
        
            <h4>2. Ohm’s Law — The Backbone of Circuit Analysis</h4>
            <p>
                Ohm’s Law explains how voltage causes current to flow through resistance.
                It applies to linear (ohmic) materials and breaks down in non-linear devices like diodes and transistors.
            </p>
        
            <h4>3. Series vs Parallel Circuits</h4>
            <ul>
                <li><strong>Series:</strong> Same current, voltages add, resistances add.</li>
                <li><strong>Parallel:</strong> Same voltage, currents add, total resistance decreases.</li>
                <li>Most real circuits are combinations of both.</li>
            </ul>
        
            <h4>4. Passive vs Active Components</h4>
            <p>
                Passive components (resistors, capacitors, inductors) shape and store energy.
                Active components (diodes, transistors) control, amplify, and switch signals.
            </p>
        
            <h4>5. Simulation & Measurement</h4>
            <p>
                Simulation tools (Multisim, Tinkercad, LTSpice) allow safe testing before hardware implementation.
                Lab instruments confirm theory through real measurements.
            </p>
        """,

        "Fun Facts": f"""
            <h2>Fun Facts</h2>
            <img src="assets/images/Home/Bug.jpeg" width="400", height="300", align="center">
        
            <ul>
                <li>The word <em>electron</em> comes from the Greek word for amber.</li>
                <li>1 ampere corresponds to about 6.25 × 10<sup>18</sup> electrons passing a point every second.</li>
                <li>LEDs became practical only in the 1960s and now dominate lighting and displays.</li>
                <li>A basic power supply already uses core ECEN 101 ideas: transformer, rectifier, filter capacitor, and regulator.</li>
            </ul>
        
            <h3>Obscure Historical Tidbits</h3>
            <ul>
                <li>The term “debugging” came from an actual moth found in a computer relay in 1947.</li>
                <li>Silicon transistors were once considered impossible — until working prototypes proved otherwise.</li>
                <li>The first fully transistorized computer was built in 1953.</li>
            </ul>
        
            <h3>Surprising Modern Impacts</h3>
            <ul>
                <li>Fiber-optic internet traces back to ECE research on low-loss glass.</li>
                <li>Integrated circuits enabled pocket calculators, smartphones, and modern computing.</li>
                <li>ECE research underpins radar, satellites, and high-speed communications.</li>
            </ul>
        """
    },
    "Components": {
        "Resistor": f"""
            <h2>Resistor</h2>
            <img src="assets/images/Components/ResistorsIntro.png" width="400", height="300", align="center">
            <h3>I. Definition</h3>
            <p>A resistor is a passive two-terminal electronic component that opposes the flow of electric current by converting electrical energy into heat (dissipation).</p>
            <h3>II. Key characteristics</h3>
            <ul>
                <li>Resistance R (Ω): Higher R means less current for same voltage (I=V/R).</li>
                <li>Power rating (W): Maximum heat it can handle without damage; larger physical size = higher rating.</li>
                <li>Non-polarized: Can connect either way.</li>
                <li>Linear: Follows Ohm's law exactly.</li>
            </ul>
            <p><em>Analogy:</em> Traffic cop on a road – controls flow rate based on road width.</p>
            <h3>III. Basic symbol & units</h3>
            <p>Symbol: Zigzag (IEEE) or rectangle (IEC). Unit: Ohm Ω (1 Ω = 1 V drop at 1 A current).</p>
            <h3>IV. Why it is used / main roles</h3>
            <ul>
                <li>Limit current (protect LEDs, etc.)</li>
                <li>Voltage divider (set specific levels for sensors/transistors)</li>
                <li>Bias networks (set operating points for amplifiers)</li>
                <li>Pull-up/down resistors (define digital logic levels)</li>
            </ul>
            <h3>V. Common types / variants</h3>
            <ul>
                <li>Fixed: Carbon composition, metal film, wirewound, SMD</li>
                <li>Variable: Potentiometer, rheostat, trimmer</li>
                <li>Special: Thermistor, LDR, varistor</li>
            </ul>
            <h3>VI. Simple example in a circuit</h3>
            <p>LED circuit: 5 V supply → 330 Ω resistor → LED → GND. Resistor limits current to ~10 mA.</p>
            <h3>VII. Common issues / failures</h3>
            <ul>
                <li>Open: Infinite R, no current</li>
                <li>Shorted: 0 Ω, excess current</li>
                <li>Drift: Value changes with age/heat</li>
            </ul>
            <h3>Resistor Color Coding</h3>
            <img src="assets/images/Components/RColorCode.png" width="400", height="300", align="center">
        """,

        "Capacitor": f"""
            <h2>Capacitor</h2>
            <img src="assets/images/Components/Capacitors.jpg" width="400", height="300", align="center">
            <h3>I. Definition</h3>
            <p>A capacitor stores electrical energy in an electric field between two conductive plates separated by a dielectric.</p>
            <h3>II. Key characteristics</h3>
            <ul>
                <li>Capacitance C (F): Charge storage per volt (Q=CV); 1 F = 1 C at 1 V</li>
                <li>Time constant with resistor: τ=RC</li>
                <li>Polarized types (electrolytic) have +/−; non-polarized (ceramic) don't</li>
            </ul>
            <p><em>Analogy:</em> Water bucket – voltage is water level, capacitance is bucket size.</p>
            <h3>III. Basic symbol & units</h3>
            <p>Symbol: Two parallel lines (non-polar) or one curved (polarized). Unit: Farad F.</p>
            <h3>IV. Why it is used / main roles</h3>
            <ul>
                <li>Filtering (smooth ripple)</li>
                <li>Timing (RC circuits)</li>
                <li>Coupling (pass AC, block DC)</li>
                <li>Energy storage (flash, backup power)</li>
            </ul>
            <h3>V. Common types / variants</h3>
            <ul>
                <li>Ceramic, Electrolytic, Film, Tantalum, Variable</li>
            </ul>
            <h3>VI. Simple example in a circuit</h3>
            <p>Power supply filter: After rectifier → 1000 µF cap → load.</p>
            <h3>VII. Common issues / failures</h3>
            <ul>
                <li>Open: No storage</li>
                <li>Shorted: 0 Ω</li>
                <li>Leaky: Partial short</li>
            </ul>
            <h3>Capacitor Color Coding</h3>
            <img src="assets/images/Components/CapacitorCCode.jpg" width="400", height="300", align="center">
        """,

        "Inductor": f"""
            <h2>Inductor</h2>
            <img src="assets/images/Components/inductors.png" width="400", height="300", align="center">
            <h3>I. Definition</h3>
            <p>An inductor (coil) stores energy in a magnetic field, created by current through coiled wire.</p>
            <h3>II. Key characteristics</h3>
            <ul>
                <li>Inductance L (H): Opposes current change (V_L = L di/dt)</li>
                <li>Time constant: τ = L/R</li>
                <li>Opposes AC more than DC</li>
            </ul>
            <p><em>Analogy:</em> Flywheel – smooths current like capacitor smooths voltage.</p>
            <h3>III. Basic symbol & units</h3>
            <p>Symbol: Coiled wire. Unit: Henry H.</p>
            <h3>IV. Why it is used / main roles</h3>
            <ul>
                <li>Filtering (chokes)</li>
                <li>Transformers</li>
                <li>Oscillators (LC tanks)</li>
                <li>Energy storage</li>
            </ul>
        """,

        "Diode": f"""
            <h2>Diode</h2>
            <img src="assets/images/Components/Diodes.png" width="400", height="300", align="center">
            <h3>I. Definition</h3>
            <p>A diode allows current to flow in one direction but blocks in the reverse.</p>
            <h3>II. Key characteristics</h3>
            <ul>
                <li>Forward voltage drop: ~0.7 V (Si)</li>
                <li>Reverse breakdown: High resistance until avalanche</li>
                <li>Polarized: Anode (+), cathode (bar end)</li>
            </ul>
            <p><em>Analogy:</em> One-way valve in plumbing</p>
            <h3>III. Basic symbol & units</h3>
            <p>Symbol: Triangle + bar. Rated by current (mA/A) and voltage (V).</p>
            <h3>IV. Main uses</h3>
            <ul>
                <li>Rectification (AC → DC)</li>
                <li>Protection</li>
                <li>Clamping/regulation</li>
                <li>Switching/signaling (LED)</li>
            </ul>
        """,

        "Inside Your Breadboard Kit": f"""
            <h2>Inside Your Breadboard Kit</h2>
            <img src="assets/images/Components/Breadboard.png" width="400", height="300", align="center">
            <h3>I. Definition</h3>
            <p>A breadboard is a solderless tool for temporary circuit prototyping.</p>
            <h3>II. Key characteristics</h3>
            <ul>
                <li>Power rails: Long strips (+/GND)</li>
                <li>Terminal strips: Rows connected internally</li>
                <li>Central gap separates halves</li>
                <li>No polarity, reusable</li>
            </ul>
            <p><em>Analogy:</em> Lego blocks – snap components together without solder.</p>
            <img src="assets/images/Components/BreadyHighlights.jpg" width="400", height="300", align="center">
        """
    },
"Power Supply": {
    "All About Power Supplies": f"""
        <h2>All About Power Supplies</h2>
        {generate_img_html("assets/images/PowerSupply/Overview")}
        <p>A power supply converts AC from the wall outlet into stable DC voltage for electronic devices. Basic components include transformer, rectifier, filter, and regulator.</p>

        <h3>Definition</h3>
        <p>Takes electricity from AC outlet and converts it into stable DC voltage. Ensures devices receive clean, regulated power free from fluctuations.</p>

        <h3>Block Diagram</h3>
        <p>AC → Transformer → Rectifier → Filter → Regulator → Load</p>

        <h3>Transformer</h3>
        <p>Steps down high AC voltage (e.g., 220V) to lower level for rectification. Operates on electromagnetic induction. Common types: single-tap, multi-tap, center-tap.</p>

        <h3>Rectifier</h3>
        <p>Converts AC to pulsating DC using diodes: half-wave, full-wave, or bridge. Peak outputs depend on circuit design.</p>

        <h3>Filter</h3>
        <p>Electrolytic capacitors smooth pulsating DC by reducing ripple voltage.</p>

        <h3>Regulator</h3>
        <p>Keeps load voltage constant despite input/load changes, e.g., Zener diode or LM317 IC.</p>

        <h3>RMS Voltage & Ripple</h3>
        <p>RMS voltage = effective DC-equivalent; Ripple = unwanted AC in DC output, minimized with filter.</p>

        <h3>Overview</h3>
        <ul>
            <li>Definition: AC → stable DC via transformer, rectifier, filter, regulator</li>
            <li>Key characteristics: Input 220V AC, Output 12V DC 1A, Efficiency 50–70%</li>
            <li>Analogy: Water treatment plant</li>
            <li>Basic symbol & units: Transformer → Diodes → Cap → Reg IC; Ripple in mV</li>
            <li>Main roles: Powers DC circuits, protects from mains, ensures stable voltage</li>
        </ul>

        <h3>Common Types / Variants</h3>
        <ul>
            <li>Linear: Simple, low noise</li>
            <li>Switching (SMPS): Efficient, compact</li>
            <li>Bench: Adjustable 0–30 V</li>
        </ul>

        <h3>Simple Example</h3>
        <p>220 VAC → 12 V transformer → diodes/cap → 9 V out. Add LM317 + resistors for adjustable 3–15 V output.</p>

        <h3>Common Issues / Failures</h3>
        <ul>
            <li>Diode short/open → no or wrong rectification</li>
            <li>Cap dry → high ripple</li>
            <li>Transformer open → no output</li>
        </ul>
    """,

    "Half-Wave Rectifier": f"""
        <h2>Half-Wave Rectifier</h2>
        {generate_img_html("assets/images/PowerSupply/HalfWave")}
        <h3>I. Definition</h3>
        <p>Simplest rectifier: Single diode passes one AC half-cycle, output pulsating DC. High ripple factor (~1.21).</p>

        <h3>II. Key Characteristics</h3>
        <ul>
            <li>Average Vout: Vp/π ≈ 0.32 Vp (no load)</li>
            <li>Ripple frequency: 60 Hz</li>
            <li>Efficiency: ~40.6%</li>
            <li>Peak Inverse Voltage (PIV): Vp</li>
        </ul>
        <p><em>Analogy:</em> One-way street – current flows one direction only, half the time.</p>

        <h3>III. Symbol / Units</h3>
        <p>Schematic: AC source → diode → load/cap; PIV = Vp</p>

        <h3>IV. Main Uses</h3>
        <ul>
            <li>Basic/low-power demo circuits</li>
            <li>Low-cost applications with few parts</li>
        </ul>

        <h3>V. Variants</h3>
        <ul>
            <li>With capacitor filter: smoother output (~4.2 Vp)</li>
            <li>No filter: very ripply output</li>
        </ul>

        <h3>VI. Example Circuit</h3>
        <p>12 VAC → 1N4007 → 1000 µF capacitor → ~3.8 V DC (high ripple)</p>

        <h3>VII. Issues / Failures</h3>
        <ul>
            <li>Diode reverse → no output</li>
            <li>High ripple damages sensitive ICs</li>
        </ul>
    """,

    "Full-Wave Rectifier": f"""
        <h2>Full-Wave Rectifier</h2>
        {generate_img_html("assets/images/PowerSupply/FullWave")}
        <h3>I. Definition</h3>
        <p>Uses center-tapped transformer + 2 diodes; both AC half-cycles rectified, yielding pulsating DC with lower ripple.</p>

        <h3>II. Key Characteristics</h3>
        <ul>
            <li>Average Vout: 2Vp/π ≈ 0.64 Vp</li>
            <li>Ripple frequency: 120 Hz</li>
            <li>Efficiency: ~81%</li>
            <li>Ripple factor: 0.482</li>
            <li>Peak Inverse Voltage (PIV): 2 Vmax per diode</li>
        </ul>
        <p><em>Analogy:</em> Two-way street – both halves of AC contribute to DC output.</p>

        <h3>III. Symbol / Units</h3>
        <p>Schematic: Center-tap xfmr → D1/D2 → load; PIV = 2Vp</p>

        <h3>IV. Uses</h3>
        <ul>
            <li>Better smoothing, less ripple than half-wave</li>
            <li>Higher average output voltage</li>
        </ul>

        <h3>V. Variants</h3>
        <ul>
            <li>Center-tap transformer full-wave rectifier</li>
            <li>With capacitor filter for smoother DC</li>
        </ul>

        <h3>VI. Example Circuit</h3>
        <p>12-0-12 VAC → D1/D2 → 1000 µF → ~9 V DC</p>

        <h3>VII. Issues / Failures</h3>
        <ul>
            <li>One diode fails → behaves like half-wave rectifier</li>
            <li>Open tap → no or low output</li>
        </ul>
    """,

    "Bridge Rectifier": f"""
        <h2>Bridge Rectifier</h2>
        {generate_img_html("assets/images/PowerSupply/Bridge")}
        <h3>I. Definition</h3>
        <p>4 diodes in a bridge; full-wave without center-tap; both half-cycles via different diode pairs.</p>

        <h3>II. Key Characteristics</h3>
        <ul>
            <li>Average Vout: 0.64 Vp minus diode drops</li>
            <li>Ripple: 120 Hz</li>
            <li>Efficiency: ~81%</li>
            <li>Peak Inverse Voltage (PIV): Vp per diode</li>
        </ul>
        <p><em>Analogy:</em> 4-way intersection with one-way valves – all paths lead forward.</p>

        <h3>III. Symbol / Units</h3>
        <p>Schematic: AC → D1-D2/D3-D4 → load</p>

        <h3>IV. Uses</h3>
        <ul>
            <li>Standard for most DC supplies</li>
            <li>Highest efficiency for full-wave rectification</li>
        </ul>

        <h3>V. Variants</h3>
        <ul>
            <li>Discrete 1N4007 x4</li>
            <li>Single IC (DB107)</li>
            <li>With filter/regulator for smooth DC</li>
        </ul>

        <h3>VI. Example Circuit</h3>
        <p>12 VAC → bridge → 2200 µF → ~10 V DC; LM317 optional for regulation</p>

        <h3>VII. Issues / Failures</h3>
        <ul>
            <li>One diode short → AC output</li>
            <li>All diodes open → no output</li>
            <li>Heat sink required for >1 A load</li>
        </ul>
    """
},


    "Tools & Equipment": {

        "Instruments": f"""
            <h1>Instruments</h1>
            
            <h2>Multimeter</h2>
            <img src="assets/images/Tools_Equipments/MultiM.png" width="400", height="300", align="center">
            <p>
            A multimeter (Volt-Ohm-Milliammeter or VOM) measures voltage, current,
            resistance, continuity, and sometimes capacitance.
            </p>
            <ul>
                <li><strong>Analog:</strong> Needle scale, trend visualization, ±3–5%</li>
                <li><strong>Digital (DMM):</strong> LCD display, auto-ranging, ±0.5%</li>
            </ul>
            <p><strong>Uses:</strong> Troubleshooting, component testing, circuit analysis</p>
    
            <h2>Oscilloscope</h2>
            <img src="assets/images/Tools_Equipments/O-scopes.jpg" width="400", height="300", align="center">
            <p>
            An oscilloscope displays voltage waveforms over time, allowing analysis
            of frequency, ripple, noise, and phase.
            </p>
            <ul>
                <li>Digital storage with FFT analysis</li>
                <li>10× probes for safe measurements</li>
                <li>100 MHz+ bandwidth for lab use</li>
            </ul>
    
            <h2>Wattmeter</h2>
            <img src="assets/images/Tools_Equipments/wattmeter.jpg" width="400", height="600", align="center">
            <p>
            Measures real electrical power using <strong>P = VI cos φ</strong>,
            essential for efficiency analysis.
            </p>
            <table border="1" cellpadding="5">
                <tr><th>Type</th><th>Principle</th><th>Use</th></tr>
                <tr><td>Electrodynamic</td><td>Torque</td><td>AC/DC circuits</td></tr>
                <tr><td>Digital</td><td>DSP</td><td>Efficiency studies</td></tr>
            </table>
        """,

        # ===================== SOFTWARE =====================
        "Software": f"""
            <h1>Software</h1>
    
            <h2>Multisim</h2>
            <img src="assets/images/Tools_Equipments/Multisim.png" width="400", height="400", align="center">
            <p>
            A SPICE-based circuit simulator used to design, analyze,
            and test electronic circuits before physical assembly.
            </p>
            <ul>
                <li>50,000+ component libraries</li>
                <li>Virtual instruments</li>
                <li>Ultiboard PCB integration</li>
            </ul>
    
            <h2>Tinkercad</h2>
            <img src="assets/images/Tools_Equipments/TInkerCAD.png" width="400", height="400", align="center">
            <p>
            A browser-based, beginner-friendly simulator focusing on
            breadboard layouts and Arduino projects.
            </p>
            <table border="1" cellpadding="5">
                <tr><th>Software</th><th>Strength</th></tr>
                <tr><td>Multisim</td><td>Professional simulation</td></tr>
                <tr><td>Tinkercad</td><td>Beginner-friendly</td></tr>
            </table>
        """,

        # ===================== HAND TOOLS =====================
        "Hand Tools": f"""
            <h1>Hand Tools</h1>
    
            <h2>Breadboard</h2>
            <img src="assets/images/Tools_Equipments/Bboard.jpg" width="400", height="400", align="center">
            <p>
            A breadboard allows temporary circuit construction without soldering,
            making it ideal for prototyping and testing.
            </p>
    
            <h2>Soldering Iron</h2>
            <img src="assets/images/Tools_Equipments/solder iron.jpg" width="400", height="350", align="center">
            <p>
            A soldering iron melts solder to permanently join electronic components.
            </p>
            <ul>
                <li>Pencil-type iron</li>
                <li>Temperature-controlled stations</li>
                <li>Cordless soldering irons</li>
            </ul>
    
            <h2>Pliers & Wire Stripper</h2>
            <img src="assets/images/Tools_Equipments/wirestrip.png" width="400", height="400", align="center">
            <ul>
                <li>Needle-nose pliers – precision work</li>
                <li>Side cutters – wire cutting</li>
                <li>Wire strippers – insulation removal</li>
            </ul>
    
            <h2>Desoldering Tools</h2>
            <img src="assets/images/Tools_Equipments/DesolderT.png" width="400", height="400", align="center">
            <ul>
                <li>Manual desoldering pump</li>
                <li>Desoldering wick (braid)</li>
                <li>Electric desoldering pump</li>
            </ul>
        """,

        # ===================== FABRICATION & MATERIALS =====================
        "Fabrication & Materials": f"""
            <h1>Fabrication & Materials</h1>
    
            <h2>Soldering Lead</h2>
            <img src="assets/images/Tools_Equipments/lead.png" width="400", height="400", align="center">
            
            <ul>
                <li>Lead-based (Sn-Pb): easy to work with, toxic</li>
                <li>Lead-free: RoHS-compliant, higher melting point</li>
            </ul>
    
            <h2>Printed Circuit Board (PCB)</h2>
            <img src="assets/images/Tools_Equipments/PCBtypes.jpg" width="400", height="400", align="center">
            
            <p>
            A PCB provides mechanical support and electrical connections
            using copper traces.
            </p>
            <ul>
                <li>Single-sided</li>
                <li>Double-sided</li>
                <li>Multi-layer</li>
            </ul>
    
            <h2>Ferric Chloride (FeCl₃)</h2>
            <img src="assets/images/Tools_Equipments/FeCl.jpg" width="400", height="400", align="center">
            
            <p>
            Ferric chloride is used to etch exposed copper during PCB fabrication.
            </p>
            <p><strong>Safety:</strong> Corrosive; use gloves and proper disposal.</p>
    
            
            <h2> Electronics Toolbox</h2>
            <img src="assets/images/Tools_Equipments/toolbox.jpg" width="400", height="400", align="center">
            
            <p>
            An electronics toolbox combines instruments, software, hand tools,
            and fabrication materials for designing, assembling,
            and troubleshooting electronic circuits.
            </p>
        """
    },
    "Formula Cheat Sheet": {
        "Ohm's Law and Power": f"""
            <h2>Ohm’s Law and Power</h2>
            <img src="assets/images/Formula_Cheat_Sheet/ohmslawformulawheel.png" width="600" height="600"
            <p>
            Ohm's Law: <strong>V = I × R</strong><br>
            Power: <strong>P = V × I = I² × R = V² / R</strong>
            </p>
        """,

        "Charge & Current": f"""
            <h2>Charge & Current</h2>
            <img src="assets/images/Formula_Cheat_Sheet/charge-current.png" width="400" height="300"
            <p>
            Charge: <strong>Q = I × t</strong><br>
            Current: <strong>I = ΔQ / Δt</strong>
            </p>
        """,

        "Series & Parallel Rules": f"""
            <h2>Series & Parallel Rules</h2>
            <img src="assets/images/Formula_Cheat_Sheet/SPRules.png" width="500" height="320"\n
            
            <ul>
            <strong>Parallel:<br>
            <strong>Series:<br>
            </ul>
        """,

        "Resistance": f"""
            <h2>Resistance</h2>
            <img src="assets/images/Formulas/Resistance.png" width="400" height="300" alt="Resistance Placeholder">
            <p>
            Resistance of a conductor: <strong>R = ρ × L / A</strong><br>
            where ρ = resistivity, L = length, A = cross-sectional area.
            </p>
        """,

        "Capacitance (RC)": f"""
            <h2>Capacitance (RC)</h2>
            <img src="assets/images/Formulas/Capacitance.png" width="400" height="300" alt="Capacitance Placeholder">
            <p>
            Capacitance: <strong>C = Q / V</strong><br>
            RC Time constant: <strong>τ = R × C</strong><br>
            Voltage across capacitor in charging: <strong>V(t) = V0 (1 - e^(-t/RC))</strong>
            </p>
        """,

        "Inductance (LR)": f"""
            <h2>Inductance (LR)</h2>
            <img src="assets/images/Formulas/Inductance.png" width="400" height="300" alt="Inductance Placeholder">
            <p>
            Inductance: <strong>V_L = L × (dI/dt)</strong><br>
            LR Time constant: <strong>τ = L / R</strong><br>
            Current growth in inductor: <strong>I(t) = I0 (1 - e^(-Rt/L))</strong>
            </p>
        """
    },

    "Extras": {

        "Engineering Notation & Symbols": f"""
            <h2>Engineering Notation & Symbols</h2>

            <h3>Engineering Notation Diagram</h3>
            <p>Engineering notation is a form of scientific notation where exponents are multiples of 3, making it compatible with SI prefixes (k, M, μ, n, etc.). It is widely used in electronics to simplify reading large and small values.</p>
            <img src="assets/images/Extras/EngrNotation.png" width="500", height="400", align="center">

            <h3>Common Symbols & Units</h3>
            <p>Standard electrical and engineering symbols are used universally in schematics, formulas, and technical documentation.</p>
            <img src="assets/images/Extras/ElectricalQuantities.png" width="500", height="400", align="center">
            <img src="assets/images/Extras/GreekLettersA.png" width="500", height="400", align="center">
            <img src="assets/images/Extras/GreekLettersB.png" width="500", height="400", align="center">
        """,

        "Learning Resources (YouTube)": f"""
            <h2>YouTube Learning Channels</h2>

            <h3>The Organic Chemistry Tutor</h3>
            <p><a href="https://www.youtube.com/channel/UCEWpbFLzoYGPfuWUMFPSaoA">Channel Link</a></p>
            <ul>
                <li>Covers algebra, trigonometry, precalculus, calculus, physics, and chemistry</li>
                <li>Step-by-step problem solving ideal for engineering fundamentals</li>
                <li>Very useful for kinematics, vectors, work–energy, and differential equations</li>
            </ul>

            <h3>Enginerdmath</h3>
            <p><a href="https://www.youtube.com/@enginerdmath">Channel Link</a></p>
            <ul>
                <li>Run by a Filipino electronics engineer</li>
                <li>Focuses on math, science, and engineering topics</li>
                <li>Helpful for CETs, college engineering courses, and board exam review</li>
            </ul>

            <h3>Other Highly Recommended Channels</h3>
            <ul>
                <li><strong>Neso Academy</strong> – Signals, control systems, digital electronics, engineering math<br>
                <a href="https://www.youtube.com/@NesoAcademy">Visit Channel</a></li>

                <li><strong>Learn Engineering</strong> – High-quality 3D animated explanations of engineering concepts<br>
                <a href="https://www.youtube.com/@LearnEngineering">Visit Channel</a></li>

                <li><strong>Engineer4Free</strong> – Structural analysis, mechanics, and engineering math<br>
                <a href="https://www.youtube.com/@engineer4free">Visit Channel</a></li>

                <li><strong>GreatScott!</strong> – Practical electronics, Arduino, PCB design<br>
                <a href="https://www.youtube.com/@GreatScottLab">Visit Channel</a></li>

                <li><strong>ElectroBOOM / EEVblog / Ben Eater</strong> – Entertaining yet deep dives into electronics and digital systems</li>
                <a href="https://youtube.com/@electroboom?si=Uni60AuDRTs6QCE-">Visit Channel</a></li> 
            </ul>
        """,

        "Core Learning Websites": f"""
            <h2>Core Learning Websites</h2>
            <ul>
                <li><strong>MIT OpenCourseWare</strong> – Free lecture notes, assignments, and exams<br>
                <a href="https://ocw.mit.edu">https://ocw.mit.edu</a></li>

                <li><strong>Coursera</strong> – University-level engineering courses (audit available)<br>
                <a href="https://www.coursera.org">https://www.coursera.org</a></li>

                <li><strong>Khan Academy</strong> – Mathematics and basic physics foundations<br>
                <a href="https://www.khanacademy.org">https://www.khanacademy.org</a></li>

                <li><strong>Engineer4Free Website</strong> – Organized engineering tutorials<br>
                <a href="https://www.engineer4free.com">https://www.engineer4free.com</a></li>

                <li><strong>Academic Earth</strong> – Free university courses<br>
                <a href="https://academicearth.org">https://academicearth.org</a></li>
            </ul>
        """,

        "Engineering References & Tools": f"""
            <h2>Engineering-Specific Reference Sites</h2>
            <ul>
                <li><strong>Engineering Toolbox</strong> – Tables, formulas, unit converters<br>
                <a href="https://www.engineeringtoolbox.com">engineeringtoolbox.com</a></li>

                <li><strong>eFunda</strong> – Mechanical design and materials reference<br>
                <a href="https://www.efunda.com">efunda.com</a></li>

                <li><strong>Sanfoundry</strong> – Practice quizzes for engineering subjects<br>
                <a href="https://www.sanfoundry.com">sanfoundry.com</a></li>

                <li><strong>Engineering.com</strong> – Articles, tutorials, and career resources<br>
                <a href="https://www.engineering.com">engineering.com</a></li>

                <li><strong>LearnChemE</strong> – Simulations for chemical and thermal processes<br>
                <a href="https://learncheme.com">learncheme.com</a></li>
            </ul>
        """,

        "Study & Coding Tools": f"""
            <h2>Study, Simulation, and Coding Tools</h2>

            <h3>Problem Solving & Visualization</h3>
            <ul>
                <li><strong>Wolfram Alpha</strong> – Solves equations and engineering problems<br>
                <a href="https://www.wolframalpha.com">wolframalpha.com</a></li>

                <li><strong>GeoGebra</strong> – Visual math and signal representations<br>
                <a href="https://www.geogebra.org">geogebra.org</a></li>

                <li><strong>Google Colab</strong> – Cloud-based Python simulations<br>
                <a href="https://colab.research.google.com">Google Colab</a></li>

                <li><strong>Trello</strong> – Task and project management<br>
                <a href="https://trello.com">trello.com</a></li>
            </ul>

            <h3>Coding & Computer Science</h3>
            <ul>
                <li><strong>Codecademy</strong> – Interactive programming courses<br>
                <a href="https://www.codecademy.com">codecademy.com</a></li>

                <li><strong>Brilliant</strong> – Logic-driven problem solving in math and physics<br>
                <a href="https://brilliant.org">brilliant.org</a></li>
            </ul>
        """,

        "GWA Calculator": f"""
            <h2>GWA Calculator</h2>
            <p>The General Weighted Average (GWA) is computed by multiplying each subject grade by its corresponding unit value, summing all results, and dividing by the total number of units.</p>

            <h3>Formula</h3>
            <p><strong>GWA = Σ(Grade × Units) / Σ Units</strong></p>

            <h3>Computation Process</h3>
            <ol>
                <li>Multiply each subject grade by its unit count</li>
                <li>Add all weighted grades</li>
                <li>Divide by the total number of units</li>
            </ol>

            <p>This calculator helps track academic performance and eligibility for honors or scholarships.</p>
        """
    },

    "Help": {
        "About ECE Basics Companion": f"""
            <h1>About ECE Basics Companion</h1>
            <p>
            The ECE Basics Companion is designed to help students in Electronics and Communications Engineering (ECE)
            grasp core concepts, practical tools, and laboratory techniques in one centralized platform.
            It combines explanations, diagrams, simulation guides, and curated external resources to make learning intuitive and effective.
            </p>
            <p>
            All content is intended solely for educational purposes. No material is intended for commercial distribution or copyright infringement.
            Sources include <strong>Grob's 14th Edition</strong>, <strong>PUP ECEN101 resources</strong>, and other open-access learning platforms.
            </p>
        """,

        "How to Use This App": f"""
            <h1>How to Use This App</h1>
            <p>
            Navigate the tabs to access curated ECE content. Each tab contains:
            </p>
            <ul>
                <li><strong>Topics:</strong> Click on a topic to view theory, images, and textual infos.</li>
                <li><strong>Interactive Tools:</strong> Use calculator to compute GWA.</li>
                <li><strong>Resources:</strong> Links to videos, textbooks, and online courses for deeper study.</li>
            </ul>
            <p>
            
        """,

        "References": f"""
            <h1>References</h1>
            <ul>
                <li><strong>Grob's 14th Edition – Basic Electronics</strong></li>
                <li><strong>PUP ECEN101 Resources</strong> – Laboratory manuals, lecture slides</li>
                <li>Open-source educational platforms, videos, and online tutorials for further study</li>
            </ul>
            <p><em>Note:</em> All material is provided strictly for learning and practice. No copyrighted content is used for commercial purposes.</p>
        """,

        "Motivation / Study Tips": f"""
            <h1>Motivation & Study Tips for Engineering Students</h1>
            <p>
            Engineering is not just a profession; it’s a journey that tests your mind, patience, and heart. Often, you will feel overwhelmed:
            the equations, circuits, labs, and deadlines may seem insurmountable. Yet, every challenge is an opportunity to grow.
            </p>
            <p>
            Study smart, not just hard. Break concepts into small pieces, visualize circuits, and connect theory to real-life experiments.
            Use active learning: simulate, calculate, build, and question everything. Mistakes are not failures—they are steps to mastery.
            </p>
            <p>
            Balance your time between textbooks, videos, and hands-on practice. Sleep, exercise, and proper nutrition fuel your brain
            as much as any lecture. Seek guidance from professors, peers, and reliable online sources when stuck.
            </p>
            <p>
            And remember—your journey may be lonely at times, but the moments when you finally debug a stubborn circuit or understand a complex concept
            will bring unmatched satisfaction. Cry if you must, but let your tears remind you that you care. Your perseverance now will shape the engineer you will become.
            </p>
            <p><strong>Tips:</strong></p>
            <ul>
                <li>Always connect theory to practical experiments.</li>
                <li>Use diagrams, flowcharts, and notes for visual memory.</li>
                <li>Form study groups to teach and learn collaboratively.</li>
                <li>Break study sessions into focused intervals (Pomodoro technique works!).</li>
                <li>Celebrate small victories; debugging is learning.</li>
            </ul>
        """
    }
}
