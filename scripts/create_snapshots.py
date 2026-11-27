# Generate all 4 SVG snapshots for SET Academic Report

import os

SVG_DIR = r"C:\Users\CHANDAN M\SET\static\report_snapshots"
os.makedirs(SVG_DIR, exist_ok=True)

# 1. Dashboard Snapshot SVG
svg_dashboard = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 580" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="cardShadow" x="-2%" y="-2%" width="104%" height="106%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.08"/>
    </filter>
    <linearGradient id="primaryGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4f46e5"/>
      <stop offset="100%" stop-color="#3730a3"/>
    </linearGradient>
  </defs>

  <!-- Browser Window Frame -->
  <rect x="5" y="5" width="910" height="570" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="5" y="5" width="910" height="38" rx="8" fill="#e2e8f0"/>
  <circle cx="25" cy="24" r="5" fill="#ef4444"/>
  <circle cx="42" cy="24" r="5" fill="#f59e0b"/>
  <circle cx="59" cy="24" r="5" fill="#10b981"/>
  <rect x="90" y="14" width="380" height="20" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="105" y="28" font-size="11" fill="#64748b">https://set-finance.internal/dashboard/</text>

  <!-- Navigation Bar -->
  <rect x="5" y="43" width="910" height="48" fill="#ffffff" stroke="#e2e8f0"/>
  <rect x="25" y="53" width="28" height="28" rx="6" fill="url(#primaryGrad)"/>
  <text x="33" y="72" font-size="16" font-weight="bold" fill="#ffffff">S</text>
  <text x="62" y="71" font-size="16" font-weight="bold" fill="#1e293b">SET <tspan font-weight="normal" fill="#64748b">| Treasury Tracker</tspan></text>
  
  <text x="560" y="71" font-size="12" font-weight="600" fill="#4f46e5">Dashboard</text>
  <text x="640" y="71" font-size="12" fill="#64748b">Transactions</text>
  <text x="730" y="71" font-size="12" fill="#64748b">CA Reports</text>
  <rect x="805" y="53" width="95" height="28" rx="6" fill="#4f46e5"/>
  <text x="822" y="71" font-size="11" font-weight="bold" fill="#ffffff">+ Ingest File</text>

  <!-- KPI Metric Cards Row -->
  <!-- Card 1: Total Inflow -->
  <g filter="url(#cardShadow)">
    <rect x="25" y="105" width="205" height="88" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="40" y="128" font-size="11" font-weight="600" fill="#64748b">TOTAL CASH INFLOW</text>
    <text x="40" y="156" font-size="19" font-weight="bold" fill="#047857">₹12,48,500.00</text>
    <rect x="40" y="166" width="60" height="16" rx="3" fill="#d1fae5"/>
    <text x="46" y="178" font-size="10" font-weight="bold" fill="#065f46">↑ 14.2% YoY</text>
  </g>

  <!-- Card 2: Total Outflow -->
  <g filter="url(#cardShadow)">
    <rect x="245" y="105" width="205" height="88" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="260" y="128" font-size="11" font-weight="600" fill="#64748b">OPERATING EXPENSES</text>
    <text x="260" y="156" font-size="19" font-weight="bold" fill="#b91c1c">₹8,14,250.00</text>
    <rect x="260" y="166" width="75" height="16" rx="3" fill="#fee2e2"/>
    <text x="266" y="178" font-size="10" font-weight="bold" fill="#991b1b">↓ 3.5% vs Prev</text>
  </g>

  <!-- Card 3: Net Margin -->
  <g filter="url(#cardShadow)">
    <rect x="465" y="105" width="205" height="88" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="480" y="128" font-size="11" font-weight="600" fill="#64748b">NET TREASURY SURPLUS</text>
    <text x="480" y="156" font-size="19" font-weight="bold" fill="#4338ca">₹4,34,250.00</text>
    <rect x="480" y="166" width="85" height="16" rx="3" fill="#e0e7ff"/>
    <text x="486" y="178" font-size="10" font-weight="bold" fill="#3730a3">Margin: 34.8%</text>
  </g>

  <!-- Card 4: Verified Transactions -->
  <g filter="url(#cardShadow)">
    <rect x="685" y="105" width="210" height="88" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="700" y="128" font-size="11" font-weight="600" fill="#64748b">VERIFIED TRANSACTIONS</text>
    <text x="700" y="156" font-size="19" font-weight="bold" fill="#0f172a">842 Records</text>
    <rect x="700" y="166" width="115" height="16" rx="3" fill="#f1f5f9"/>
    <text x="706" y="178" font-size="10" font-weight="bold" fill="#475569">0 Duplicates (SHA-256)</text>
  </g>

  <!-- Middle Section: Donut Chart on Left, Ledger Table on Right -->
  <!-- Left Panel: Category Breakdown Chart -->
  <g filter="url(#cardShadow)">
    <rect x="25" y="210" width="310" height="345" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="40" y="235" font-size="13" font-weight="bold" fill="#1e293b">Expense Category Breakdown</text>
    <text x="40" y="250" font-size="10" fill="#64748b">Sublinear TF-IDF + LinearSVC ML Engine</text>

    <!-- Simulated Donut Chart using SVG arc paths -->
    <circle cx="115" cy="335" r="55" fill="none" stroke="#e2e8f0" stroke-width="26"/>
    <circle cx="115" cy="335" r="55" fill="none" stroke="#4f46e5" stroke-width="26" stroke-dasharray="117 345" stroke-dashoffset="0"/>
    <circle cx="115" cy="335" r="55" fill="none" stroke="#10b981" stroke-width="26" stroke-dasharray="62 345" stroke-dashoffset="-117"/>
    <circle cx="115" cy="335" r="55" fill="none" stroke="#f59e0b" stroke-width="26" stroke-dasharray="48 345" stroke-dashoffset="-179"/>
    <circle cx="115" cy="335" r="55" fill="none" stroke="#ef4444" stroke-width="26" stroke-dasharray="35 345" stroke-dashoffset="-227"/>
    <circle cx="115" cy="335" r="55" fill="none" stroke="#64748b" stroke-width="26" stroke-dasharray="83 345" stroke-dashoffset="-262"/>

    <!-- Legend -->
    <g transform="translate(195, 275)" font-size="10" fill="#334155">
      <circle cx="6" cy="6" r="4" fill="#4f46e5"/>
      <text x="16" y="10">Payroll (34.0%)</text>
      
      <circle cx="6" cy="26" r="4" fill="#10b981"/>
      <text x="16" y="30">Cloud / IT (18.2%)</text>
      
      <circle cx="6" cy="46" r="4" fill="#f59e0b"/>
      <text x="16" y="50">Taxes &amp; GST (14.1%)</text>
      
      <circle cx="6" cy="66" r="4" fill="#ef4444"/>
      <text x="16" y="70">Logistics (10.3%)</text>
      
      <circle cx="6" cy="86" r="4" fill="#64748b"/>
      <text x="16" y="90">Vendor Supplies (15.4%)</text>
      
      <circle cx="6" cy="106" r="4" fill="#94a3b8"/>
      <text x="16" y="110">General &amp; Admin (8.0%)</text>
    </g>

    <!-- Bottom Metric in chart card -->
    <rect x="40" y="445" width="280" height="92" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="52" y="468" font-size="11" font-weight="bold" fill="#1e293b">Classification Engine Health</text>
    <text x="52" y="488" font-size="10" fill="#475569">• ML Model Accuracy: <tspan font-weight="bold" fill="#047857">96.4%</tspan> (24 Categories)</text>
    <text x="52" y="506" font-size="10" fill="#475569">• Active Memory User Rules: <tspan font-weight="bold" fill="#4f46e5">38 Rules Synced</tspan></text>
    <text x="52" y="524" font-size="10" fill="#475569">• Ingestion Throughput: <tspan font-weight="bold">1,250 txns/sec</tspan></text>
  </g>

  <!-- Right Panel: Recent Transactions Table -->
  <g filter="url(#cardShadow)">
    <rect x="350" y="210" width="545" height="345" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="368" y="235" font-size="13" font-weight="bold" fill="#1e293b">Recent Verified Transactions (Audited Ledger)</text>
    <text x="368" y="250" font-size="10" fill="#64748b">Equipped with B-Tree Composite Indexing &amp; Real-time Cryptographic Verification</text>

    <!-- Table Header -->
    <rect x="365" y="265" width="515" height="26" fill="#f1f5f9" rx="4"/>
    <text x="375" y="282" font-size="10" font-weight="bold" fill="#475569">DATE</text>
    <text x="440" y="282" font-size="10" font-weight="bold" fill="#475569">TRANSACTION NARRATION</text>
    <text x="635" y="282" font-size="10" font-weight="bold" fill="#475569">CATEGORY</text>
    <text x="735" y="282" font-size="10" font-weight="bold" fill="#475569">AMOUNT</text>
    <text x="830" y="282" font-size="10" font-weight="bold" fill="#475569">HASH</text>

    <!-- Row 1 -->
    <line x1="365" y1="322" x2="880" y2="322" stroke="#f1f5f9"/>
    <text x="375" y="310" font-size="10" fill="#334155">2025-10-14</text>
    <text x="440" y="310" font-size="10" font-weight="600" fill="#0f172a">Amazon Web Services Cloud</text>
    <rect x="630" y="297" width="70" height="18" rx="4" fill="#e0e7ff"/>
    <text x="638" y="310" font-size="9" font-weight="bold" fill="#3730a3">Subscription</text>
    <text x="735" y="310" font-size="10" font-weight="bold" fill="#b91c1c">-₹42,850.00</text>
    <rect x="825" y="297" width="50" height="18" rx="3" fill="#dcfce7"/>
    <text x="831" y="310" font-size="9" font-weight="bold" fill="#15803d">✓ Valid</text>

    <!-- Row 2 -->
    <line x1="365" y1="358" x2="880" y2="358" stroke="#f1f5f9"/>
    <text x="375" y="346" font-size="10" fill="#334155">2025-10-12</text>
    <text x="440" y="346" font-size="10" font-weight="600" fill="#0f172a">Client Retainer Inflow: TechCorp</text>
    <rect x="630" y="333" width="70" height="18" rx="4" fill="#dcfce7"/>
    <text x="643" y="346" font-size="9" font-weight="bold" fill="#15803d">Revenue</text>
    <text x="735" y="346" font-size="10" font-weight="bold" fill="#047857">+₹3,50,000.00</text>
    <rect x="825" y="333" width="50" height="18" rx="3" fill="#dcfce7"/>
    <text x="831" y="346" font-size="9" font-weight="bold" fill="#15803d">✓ Valid</text>

    <!-- Row 3 -->
    <line x1="365" y1="394" x2="880" y2="394" stroke="#f1f5f9"/>
    <text x="375" y="382" font-size="10" fill="#334155">2025-10-10</text>
    <text x="440" y="382" font-size="10" font-weight="600" fill="#0f172a">GST Electronic Challan 281</text>
    <rect x="630" y="369" width="70" height="18" rx="4" fill="#fef3c7"/>
    <text x="638" y="382" font-size="9" font-weight="bold" fill="#92400e">Taxes/GST</text>
    <text x="735" y="382" font-size="10" font-weight="bold" fill="#b91c1c">-₹68,400.00</text>
    <rect x="825" y="369" width="50" height="18" rx="3" fill="#dcfce7"/>
    <text x="831" y="382" font-size="9" font-weight="bold" fill="#15803d">✓ Valid</text>

    <!-- Row 4 -->
    <line x1="365" y1="430" x2="880" y2="430" stroke="#f1f5f9"/>
    <text x="375" y="418" font-size="10" fill="#334155">2025-10-08</text>
    <text x="440" y="418" font-size="10" font-weight="600" fill="#0f172a">BlueDart Express Freight Cargo</text>
    <rect x="630" y="405" width="70" height="18" rx="4" fill="#fee2e2"/>
    <text x="643" y="418" font-size="9" font-weight="bold" fill="#991b1b">Logistics</text>
    <text x="735" y="418" font-size="10" font-weight="bold" fill="#b91c1c">-₹14,200.00</text>
    <rect x="825" y="405" width="50" height="18" rx="3" fill="#dcfce7"/>
    <text x="831" y="418" font-size="9" font-weight="bold" fill="#15803d">✓ Valid</text>

    <!-- Row 5 -->
    <line x1="365" y1="466" x2="880" y2="466" stroke="#f1f5f9"/>
    <text x="375" y="454" font-size="10" fill="#334155">2025-10-05</text>
    <text x="440" y="454" font-size="10" font-weight="600" fill="#0f172a">Monthly Staff Payroll Disbursement</text>
    <rect x="630" y="441" width="70" height="18" rx="4" fill="#ede9fe"/>
    <text x="648" y="454" font-size="9" font-weight="bold" fill="#5b21b6">Salary</text>
    <text x="735" y="454" font-size="10" font-weight="bold" fill="#b91c1c">-₹2,85,000.00</text>
    <rect x="825" y="441" width="50" height="18" rx="3" fill="#dcfce7"/>
    <text x="831" y="454" font-size="9" font-weight="bold" fill="#15803d">✓ Valid</text>

    <!-- Pagination footer -->
    <text x="375" y="525" font-size="11" fill="#64748b">Showing 1 to 5 of 842 records</text>
    <rect x="740" y="508" width="65" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1"/>
    <text x="752" y="525" font-size="10" fill="#334155">Previous</text>
    <rect x="815" y="508" width="65" height="26" rx="4" fill="#4f46e5"/>
    <text x="834" y="525" font-size="10" font-weight="bold" fill="#ffffff">Next</text>
  </g>
</svg>
"""

# 2. Ingestion & Decryption Modal Snapshot SVG
svg_ingestion = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 520" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="modalShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#0f172a" flood-opacity="0.15"/>
    </filter>
  </defs>

  <!-- Background overlay representing dashboard behind modal -->
  <rect x="5" y="5" width="910" height="510" rx="8" fill="#f1f5f9" stroke="#cbd5e1"/>
  
  <!-- Active Modal Window -->
  <g filter="url(#modalShadow)">
    <rect x="110" y="30" width="700" height="460" rx="12" fill="#ffffff" stroke="#e2e8f0"/>
    
    <!-- Modal Header -->
    <rect x="110" y="30" width="700" height="56" rx="12" fill="#ffffff"/>
    <text x="140" y="65" font-size="16" font-weight="bold" fill="#1e293b">Upload Bank Statements &amp; Ingest Ledgers</text>
    <text x="770" y="65" font-size="18" fill="#94a3b8" cursor="pointer">×</text>
    <line x1="110" y1="86" x2="810" y2="86" stroke="#f1f5f9" stroke-width="1.5"/>

    <!-- Drag & Drop Zone -->
    <rect x="140" y="105" width="640" height="135" rx="8" fill="#f8fafc" stroke="#6366f1" stroke-width="2" stroke-dasharray="6 6"/>
    <circle cx="460" cy="145" r="20" fill="#e0e7ff"/>
    <path d="M 452 150 L 460 140 L 468 150 M 460 140 L 460 156" stroke="#4f46e5" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
    <text x="360" y="180" font-size="13" font-weight="bold" fill="#1e293b">Drag &amp; drop bank statements here</text>
    <text x="330" y="198" font-size="11" fill="#64748b">Supports PDF (text &amp; scanned), CSV, Excel (.xlsx, .xls), and TXT formats</text>
    <rect x="420" y="210" width="80" height="20" rx="4" fill="#4f46e5"/>
    <text x="432" y="224" font-size="10" font-weight="bold" fill="#ffffff">Browse Files</text>

    <!-- PDF Session Password Input Field -->
    <text x="140" y="268" font-size="12" font-weight="bold" fill="#334155">Statement PDF Password (If Encrypted)</text>
    <text x="360" y="268" font-size="10" fill="#64748b">Processed purely in-memory; never stored on disk</text>
    <rect x="140" y="278" width="640" height="38" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
    <text x="155" y="302" font-size="13" fill="#64748b">••••••••••••</text>
    <rect x="720" y="286" width="50" height="22" rx="4" fill="#f1f5f9"/>
    <text x="732" y="301" font-size="10" fill="#475569">Unlock</text>

    <!-- Real-time Processing Card with Progress & De-duplication Stats -->
    <rect x="140" y="332" width="640" height="88" rx="8" fill="#f0fdf4" stroke="#86efac"/>
    <circle cx="165" cy="355" r="12" fill="#22c55e"/>
    <text x="160" y="360" font-size="12" font-weight="bold" fill="#ffffff">✓</text>
    <text x="190" y="354" font-size="13" font-weight="bold" fill="#14532d">HDFC_Corporate_Account_Statement_Q3.pdf</text>
    <rect x="685" y="342" width="80" height="20" rx="4" fill="#dcfce7"/>
    <text x="696" y="356" font-size="10" font-weight="bold" fill="#15803d">100% Parsed</text>

    <text x="190" y="380" font-size="11" fill="#166534">
      • <tspan font-weight="bold">142 transactions</tspan> extracted successfully | <tspan font-weight="bold">12 duplicate rows skipped</tspan> via SHA-256 state fingerprinting
    </text>
    <text x="190" y="400" font-size="11" fill="#166534">
      • Account: <tspan font-weight="bold">HDFC Bank (A/C: *******4921)</tspan> | Classification Confidence: <tspan font-weight="bold">97.8%</tspan>
    </text>

    <!-- Modal Footer Buttons -->
    <rect x="585" y="438" width="85" height="34" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
    <text x="608" y="459" font-size="11" fill="#334155">Cancel</text>
    <rect x="685" y="438" width="95" height="34" rx="6" fill="#4f46e5"/>
    <text x="702" y="459" font-size="11" font-weight="bold" fill="#ffffff">View Ledger</text>
  </g>
</svg>
"""

# 3. Conversational AI Co-pilot & SSML Voice Player Snapshot SVG
svg_copilot = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 540" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="chatShadow" x="-2%" y="-2%" width="104%" height="106%">
      <feDropShadow dx="0" dy="3" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Container Box -->
  <rect x="5" y="5" width="910" height="530" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>

  <!-- Chat Header -->
  <rect x="5" y="5" width="910" height="56" rx="10" fill="#ffffff" stroke="#e2e8f0"/>
  <circle cx="35" cy="33" r="16" fill="#4f46e5"/>
  <text x="29" y="39" font-size="16" font-weight="bold" fill="#ffffff">AI</text>
  <text x="65" y="30" font-size="14" font-weight="bold" fill="#1e293b">SET Financial Intelligence Co-pilot</text>
  <text x="65" y="46" font-size="10" fill="#10b981">● In-Memory Zero-Leakage RAG Engine Active (Offline)</text>
  
  <rect x="740" y="18" width="150" height="28" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="755" y="36" font-size="10" font-weight="bold" fill="#475569">Voice: en-US-JennyNeural</text>

  <!-- User Query Message Bubble -->
  <g filter="url(#chatShadow)">
    <rect x="360" y="80" width="530" height="55" rx="8" fill="#4f46e5"/>
    <text x="380" y="103" font-size="12" font-weight="bold" fill="#ffffff">User (Director of Finance):</text>
    <text x="380" y="122" font-size="12" fill="#e0e7ff">"What was our total AWS cloud infrastructure expenditure in Q3, and did it exceed Q2?"</text>
  </g>

  <!-- AI Co-pilot Response Bubble with RAG Citations -->
  <g filter="url(#chatShadow)">
    <rect x="25" y="150" width="865" height="260" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    
    <circle cx="50" cy="180" r="14" fill="#4f46e5"/>
    <text x="44" y="186" font-size="14" font-weight="bold" fill="#ffffff">AI</text>
    <text x="75" y="184" font-size="13" font-weight="bold" fill="#1e293b">SET Autonomous Accounting Auditor</text>
    <rect x="725" y="170" width="145" height="22" rx="4" fill="#ede9fe"/>
    <text x="735" y="185" font-size="10" font-weight="bold" fill="#6d28d9">✓ RAG Deterministic Grounding</text>

    <!-- Narrative text with exact figures -->
    <text x="50" y="218" font-size="12" fill="#334155">
      Based on your uploaded HDFC and ICICI bank statements, here is your quarterly cloud infrastructure audit:
    </text>

    <!-- Financial Metrics Box inside response -->
    <rect x="50" y="235" width="815" height="90" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="70" y="258" font-size="11" font-weight="bold" fill="#1e293b">• Q3 2025 AWS Total Outflow:</text>
    <text x="260" y="258" font-size="12" font-weight="bold" fill="#b91c1c">₹1,42,850.00</text>
    <text x="380" y="258" font-size="11" fill="#64748b">(Invoiced across July, August, September)</text>

    <text x="70" y="282" font-size="11" font-weight="bold" fill="#1e293b">• Q2 2025 AWS Benchmark:</text>
    <text x="260" y="282" font-size="12" font-weight="bold" fill="#047857">₹1,18,200.00</text>
    <text x="380" y="282" font-size="11" fill="#64748b">(Baseline quarterly expenditure)</text>

    <text x="70" y="306" font-size="11" font-weight="bold" fill="#1e293b">• Quarter-on-Quarter Variance:</text>
    <text x="260" y="306" font-size="12" font-weight="bold" fill="#b91c1c">+₹24,650.00 (+20.85%)</text>
    <text x="430" y="306" font-size="11" fill="#475569">Primary catalyst: Production database cluster resizing on 14th Sept.</text>

    <!-- Cited Transaction Ledger Entries -->
    <text x="50" y="350" font-size="11" font-weight="bold" fill="#475569">Verified Transaction Evidence (SHA-256 Grounded):</text>
    <text x="50" y="370" font-size="10" fill="#64748b">• 2025-07-15: AMZN WEB SERVICES AWS-49102 — ₹44,100.00 [Cat: Subscription | Conf: 0.98]</text>
    <text x="50" y="388" font-size="10" fill="#64748b">• 2025-08-14: AMZN WEB SERVICES AWS-83912 — ₹46,250.00 [Cat: Subscription | Conf: 0.98]</text>
    <text x="50" y="404" font-size="10" fill="#64748b">• 2025-09-14: AMZN WEB SERVICES AWS-99201 — ₹52,500.00 [Cat: Subscription | Conf: 0.98]</text>
  </g>

  <!-- Embedded Neural Audio Waveform Player (Edge-TTS + SSML) -->
  <g filter="url(#chatShadow)">
    <rect x="25" y="425" width="865" height="52" rx="8" fill="#1e293b"/>
    <!-- Play Button -->
    <circle cx="55" cy="451" r="16" fill="#4f46e5"/>
    <polygon points="51,443 63,451 51,459" fill="#ffffff"/>

    <text x="85" y="448" font-size="11" font-weight="bold" fill="#ffffff">Natural Auditory Briefing</text>
    <text x="85" y="464" font-size="9" fill="#94a3b8">SSML 500ms Punctuation Breath Pauses Enabled</text>

    <!-- Audio Waveform Visualization -->
    <g transform="translate(340, 440)" fill="#6366f1">
      <rect x="0" y="8" width="3" height="14" rx="1"/>
      <rect x="6" y="4" width="3" height="22" rx="1"/>
      <rect x="12" y="1" width="3" height="28" rx="1"/>
      <rect x="18" y="6" width="3" height="18" rx="1"/>
      <rect x="24" y="10" width="3" height="10" rx="1"/>
      <rect x="30" y="3" width="3" height="24" rx="1"/>
      <rect x="36" y="0" width="3" height="30" rx="1"/>
      <rect x="42" y="5" width="3" height="20" rx="1"/>
      <rect x="48" y="9" width="3" height="12" rx="1"/>
      <rect x="54" y="2" width="3" height="26" rx="1"/>
      <rect x="60" y="7" width="3" height="16" rx="1"/>
      <rect x="66" y="4" width="3" height="22" rx="1"/>
      <rect x="72" y="1" width="3" height="28" rx="1"/>
      <rect x="78" y="11" width="3" height="8" rx="1"/>
      <rect x="84" y="5" width="3" height="20" rx="1"/>
      <rect x="90" y="2" width="3" height="26" rx="1"/>
      <rect x="96" y="8" width="3" height="14" rx="1"/>
      <rect x="102" y="4" width="3" height="22" rx="1"/>
      <rect x="108" y="0" width="3" height="30" rx="1"/>
      <rect x="114" y="6" width="3" height="18" rx="1"/>
      <rect x="120" y="10" width="3" height="10" rx="1"/>
      <rect x="126" y="3" width="3" height="24" rx="1"/>
      <rect x="132" y="5" width="3" height="20" rx="1"/>
      <rect x="138" y="2" width="3" height="26" rx="1"/>
      <rect x="144" y="8" width="3" height="14" rx="1"/>
      <rect x="150" y="4" width="3" height="22" rx="1"/>
      <rect x="156" y="1" width="3" height="28" rx="1"/>
      <rect x="162" y="6" width="3" height="18" rx="1"/>
      <rect x="168" y="10" width="3" height="10" rx="1"/>
      <rect x="174" y="3" width="3" height="24" rx="1"/>
      <rect x="180" y="7" width="3" height="16" rx="1"/>
      <rect x="186" y="4" width="3" height="22" rx="1"/>
      <rect x="192" y="1" width="3" height="28" rx="1"/>
      <rect x="198" y="8" width="3" height="14" rx="1"/>
    </g>

    <!-- Playback Duration & Speed Indicator -->
    <text x="560" y="456" font-size="11" font-weight="bold" fill="#ffffff">0:24 / 0:38</text>
    <rect x="660" y="438" width="45" height="24" rx="4" fill="#334155"/>
    <text x="672" y="454" font-size="10" font-weight="bold" fill="#ffffff">1.0×</text>
    
    <rect x="715" y="438" width="160" height="24" rx="4" fill="#334155"/>
    <text x="725" y="454" font-size="9" fill="#cbd5e1">Prosody: -3% Rate | +0Hz Pitch</text>
  </g>

  <!-- Input Field at Bottom -->
  <rect x="25" y="488" width="770" height="34" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="40" y="510" font-size="11" fill="#94a3b8">Ask SET anything about your cashflow, vendor burn, or tax deductions...</text>
  <rect x="805" y="488" width="85" height="34" rx="6" fill="#4f46e5"/>
  <text x="828" y="510" font-size="11" font-weight="bold" fill="#ffffff">Send ↵</text>
</svg>
"""

# 4. Statutory Tax & CA Audit Export Suite Snapshot SVG
svg_audit = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 520" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="auditShadow" x="-2%" y="-2%" width="104%" height="106%">
      <feDropShadow dx="0" dy="2" stdDeviation="5" flood-color="#0f172a" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Outer Frame -->
  <rect x="5" y="5" width="910" height="510" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>

  <!-- Top Action Header -->
  <rect x="5" y="5" width="910" height="60" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="25" y="32" font-size="16" font-weight="bold" fill="#1e293b">Chartered Accountant (CA) Statutory Audit &amp; Tax Suite</text>
  <text x="25" y="50" font-size="11" fill="#64748b">Compliant with Indian Income Tax Act 1961, GST Filings, and Companies Act 2013 Schedules</text>

  <!-- One-Click Export Buttons -->
  <rect x="560" y="16" width="160" height="34" rx="6" fill="#dc2626"/>
  <text x="575" y="37" font-size="11" font-weight="bold" fill="#ffffff">📄 Download CA PDF Audit</text>

  <rect x="735" y="16" width="160" height="34" rx="6" fill="#16a34a"/>
  <text x="748" y="37" font-size="11" font-weight="bold" fill="#ffffff">📊 Export Full Excel (.xlsx)</text>

  <!-- 3 Summary Cards for Tax Liabilities -->
  <g filter="url(#auditShadow)">
    <rect x="25" y="80" width="280" height="85" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="40" y="104" font-size="11" font-weight="bold" fill="#64748b">GST INPUT TAX CREDIT (ELIGIBLE)</text>
    <text x="40" y="132" font-size="18" font-weight="bold" fill="#047857">₹1,12,400.00</text>
    <text x="40" y="152" font-size="10" fill="#64748b">From 84 verified vendor invoices</text>
  </g>

  <g filter="url(#auditShadow)">
    <rect x="320" y="80" width="280" height="85" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="335" y="104" font-size="11" font-weight="bold" fill="#64748b">TDS WITHHELD (SECTION 194J/C)</text>
    <text x="335" y="132" font-size="18" font-weight="bold" fill="#4338ca">₹48,250.00</text>
    <text x="335" y="152" font-size="10" fill="#64748b">Contractor &amp; Professional Services</text>
  </g>

  <g filter="url(#auditShadow)">
    <rect x="615" y="80" width="280" height="85" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="630" y="104" font-size="11" font-weight="bold" fill="#64748b">STATUTORY TAX REMITTED</text>
    <text x="630" y="132" font-size="18" font-weight="bold" fill="#b91c1c">₹1,14,800.00</text>
    <text x="630" y="152" font-size="10" fill="#047857">✓ Verified via Electronic Challan 281</text>
  </g>

  <!-- Detailed Tax Breakdown Table -->
  <g filter="url(#auditShadow)">
    <rect x="25" y="180" width="870" height="310" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="45" y="208" font-size="13" font-weight="bold" fill="#1e293b">Audited Ledger Summary Schedule by Head of Expenditure</text>
    <text x="45" y="224" font-size="10" fill="#64748b">Categorised autonomously via LinearSVC machine learning model with 100% cryptographic de-duplication</text>

    <!-- Header -->
    <rect x="40" y="240" width="840" height="26" fill="#f1f5f9" rx="4"/>
    <text x="50" y="257" font-size="10" font-weight="bold" fill="#475569">HEAD OF ACCOUNT</text>
    <text x="260" y="257" font-size="10" font-weight="bold" fill="#475569">IT ACT SECTION</text>
    <text x="420" y="257" font-size="10" font-weight="bold" fill="#475569">TOTAL VALUE (INR)</text>
    <text x="580" y="257" font-size="10" font-weight="bold" fill="#475569">AUDIT STATUS</text>
    <text x="740" y="257" font-size="10" font-weight="bold" fill="#475569">RECONCILIATION</text>

    <!-- Row 1: Salary -->
    <line x1="40" y1="295" x2="880" y2="295" stroke="#f1f5f9"/>
    <text x="50" y="284" font-size="11" font-weight="600" fill="#1e293b">Staff Salaries &amp; Remuneration</text>
    <text x="260" y="284" font-size="10" fill="#64748b">Section 192 (Payroll)</text>
    <text x="420" y="284" font-size="11" font-weight="bold" fill="#0f172a">₹2,85,000.00</text>
    <rect x="575" y="271" width="70" height="18" rx="3" fill="#dcfce7"/>
    <text x="583" y="284" font-size="9" font-weight="bold" fill="#15803d">✓ Reconciled</text>
    <text x="740" y="284" font-size="10" fill="#047857">100% Bank Match</text>

    <!-- Row 2: Cloud / Software -->
    <line x1="40" y1="330" x2="880" y2="330" stroke="#f1f5f9"/>
    <text x="50" y="319" font-size="11" font-weight="600" fill="#1e293b">Cloud Hosting &amp; Software Licenses</text>
    <text x="260" y="319" font-size="10" fill="#64748b">Section 37(1) (Business)</text>
    <text x="420" y="319" font-size="11" font-weight="bold" fill="#0f172a">₹1,48,250.00</text>
    <rect x="575" y="306" width="70" height="18" rx="3" fill="#dcfce7"/>
    <text x="583" y="319" font-size="9" font-weight="bold" fill="#15803d">✓ Reconciled</text>
    <text x="740" y="319" font-size="10" fill="#047857">GST Invoices Present</text>

    <!-- Row 3: Professional Fees -->
    <line x1="40" y1="365" x2="880" y2="365" stroke="#f1f5f9"/>
    <text x="50" y="354" font-size="11" font-weight="600" fill="#1e293b">Legal &amp; Professional Retainers</text>
    <text x="260" y="354" font-size="10" fill="#64748b">Section 194J (TDS Applicable)</text>
    <text x="420" y="354" font-size="11" font-weight="bold" fill="#0f172a">₹72,000.00</text>
    <rect x="575" y="341" width="70" height="18" rx="3" fill="#dcfce7"/>
    <text x="583" y="354" font-size="9" font-weight="bold" fill="#15803d">✓ Reconciled</text>
    <text x="740" y="354" font-size="10" fill="#047857">TDS Challan Linked</text>

    <!-- Row 4: Logistics -->
    <line x1="40" y1="400" x2="880" y2="400" stroke="#f1f5f9"/>
    <text x="50" y="389" font-size="11" font-weight="600" fill="#1e293b">Freight &amp; Cargo Logistics</text>
    <text x="260" y="389" font-size="10" fill="#64748b">Section 194C (Contractor)</text>
    <text x="420" y="389" font-size="11" font-weight="bold" fill="#0f172a">₹84,200.00</text>
    <rect x="575" y="376" width="70" height="18" rx="3" fill="#dcfce7"/>
    <text x="583" y="389" font-size="9" font-weight="bold" fill="#15803d">✓ Reconciled</text>
    <text x="740" y="389" font-size="10" fill="#047857">E-Way Bills Verified</text>

    <!-- Bottom summary row -->
    <rect x="40" y="420" width="840" height="45" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="55" y="446" font-size="11" font-weight="bold" fill="#1e293b">TOTAL AUDITED OUTFLOW (Q3 2025): <tspan fill="#b91c1c">₹8,14,250.00</tspan></text>
    <text x="460" y="446" font-size="11" font-weight="bold" fill="#047857">100% Cryptographically Fingerprinted (0 Anomalies)</text>
  </g>
</svg>
"""

files = {
    "dashboard_snapshot.svg": svg_dashboard,
    "ingestion_snapshot.svg": svg_ingestion,
    "copilot_snapshot.svg": svg_copilot,
    "audit_export_snapshot.svg": svg_audit,
}

for name, content in files.items():
    path = os.path.join(SVG_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Generated {name} ({len(content)} bytes)")

print("All 4 SVG snapshots generated successfully.")
