"""Generate Prior Authorization Competitive Scan PDF.
Compiles: Full competitive landscape, medical/surgical PA gap analysis,
and user complaints/demand signals research."""
from fpdf import FPDF


class ScanPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Prior Authorization Market - Deep Competitive Scan', align='R')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def section_title_lg(self, title):
        self.set_font('Helvetica', 'B', 18)
        self.set_text_color(21, 101, 192)
        self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(21, 101, 192)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.set_line_width(0.2)
        self.ln(6)

    def section_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(21, 101, 192)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(21, 101, 192)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sub_title(self, title):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(50, 50, 50)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def body_text_sm(self, text):
        self.set_font('Helvetica', '', 8)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 4.5, text)
        self.ln(1)

    def bullet(self, text, bold_prefix=None):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + 5)
        self.cell(5, 5.5, '-')
        if bold_prefix:
            self.set_font('Helvetica', 'B', 10)
            self.cell(self.get_string_width(bold_prefix) + 2, 5.5, bold_prefix)
            self.set_font('Helvetica', '', 10)
            self.multi_cell(0, 5.5, text)
        else:
            self.multi_cell(170, 5.5, text)
        self.ln(1)

    def callout_box(self, text, color='orange'):
        self.set_font('Helvetica', 'B', 10)
        if color == 'green':
            self.set_fill_color(232, 245, 233)
            self.set_draw_color(76, 175, 80)
        elif color == 'red':
            self.set_fill_color(255, 235, 238)
            self.set_draw_color(244, 67, 54)
        else:
            self.set_fill_color(255, 243, 224)
            self.set_draw_color(255, 152, 0)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + 5)
        self.multi_cell(180, 6, text, fill=True, border=1)
        self.ln(3)

    def add_table(self, headers, data, col_widths=None, highlight_rows=None, font_size=8):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        self.set_font('Helvetica', 'B', font_size)
        self.set_fill_color(21, 101, 192)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, h, border=1, fill=True, align='C')
        self.ln()
        self.set_font('Helvetica', '', font_size)
        for row_idx, row in enumerate(data):
            if highlight_rows and row_idx in highlight_rows:
                self.set_font('Helvetica', 'B', font_size)
                self.set_fill_color(200, 230, 201)
            else:
                self.set_font('Helvetica', '', font_size)
                if row_idx % 2 == 0:
                    self.set_fill_color(255, 255, 255)
                else:
                    self.set_fill_color(245, 245, 245)
            self.set_text_color(30, 30, 30)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6, str(cell), border=1, fill=True, align='C')
            self.ln()
        self.ln(3)

    def add_table_left(self, headers, data, col_widths=None, font_size=8):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        self.set_font('Helvetica', 'B', font_size)
        self.set_fill_color(21, 101, 192)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, h, border=1, fill=True, align='C')
        self.ln()
        self.set_font('Helvetica', '', font_size)
        for row_idx, row in enumerate(data):
            if row_idx % 2 == 0:
                self.set_fill_color(255, 255, 255)
            else:
                self.set_fill_color(245, 245, 245)
            self.set_text_color(30, 30, 30)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6, str(cell), border=1, fill=True, align='L')
            self.ln()
        self.ln(3)

    def page_break_check(self, h=40):
        if self.get_y() > 260 - h:
            self.add_page()


def generate_pdf():
    pdf = ScanPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # ── COVER PAGE ──
    pdf.ln(40)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_text_color(21, 101, 192)
    pdf.cell(0, 15, 'Prior Authorization Market', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, 'Deep Competitive Scan', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 10, 'Competitive Landscape | Medical/Surgical PA Gap | User Complaints', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.cell(0, 10, 'February 2026', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 8, '17 companies profiled | 25+ sources cited | 3 research agents', align='C', new_x="LMARGIN", new_y="NEXT")

    # ── TABLE OF CONTENTS ──
    pdf.add_page()
    pdf.section_title_lg('Table of Contents')
    toc = [
        '1. Executive Summary',
        '2. Market Overview',
        '3. Competitive Landscape (17 Companies)',
        '4. Competitive Matrix',
        '5. Medical/Surgical PA Gap Analysis',
        '6. User Complaints & Demand Signals',
        '7. Unmet Needs',
        '8. White Space Map',
        '9. Key Sources',
    ]
    for item in toc:
        pdf.set_font('Helvetica', '', 12)
        pdf.set_text_color(30, 30, 30)
        pdf.cell(0, 8, item, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    # ══════════════════════════════════════════════════════════════
    # SECTION 1: EXECUTIVE SUMMARY
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('1. Executive Summary')
    pdf.body_text(
        'The Prior Authorization (PA) software market is $2.5-2.8B today, projected to reach '
        '$5.8-8.2B by 2033 (10-19% CAGR). This scan profiles 17 companies across the PA automation '
        'landscape and identifies the single largest underserved segment: medical/surgical PA automation '
        'for small-to-mid specialty practices (5-50 physicians).'
    )
    pdf.callout_box(
        'KEY FINDING: No AI-native, self-service software product exists for small-to-mid specialty '
        'practices (orthopedics, cardiology, pain management, GI, neurology) that automates medical/surgical '
        'prior authorization. This is the largest underserved segment in the PA market.',
        'green'
    )
    pdf.sub_title('The Evidence')
    pdf.bullet('Only 35% of medical PAs are fully electronic vs 40-80% for pharmacy PAs')
    pdf.bullet('$10.97 per manual transaction vs $0.05 electronic -- 200x cost gap')
    pdf.bullet('25-35M medical PA transactions/year, mostly still fax/phone')
    pdf.bullet('83% of PA appeals succeed, but only 10% of denials are appealed')
    pdf.bullet('Appeal gap = $148K-$370K lost revenue per practice per year')
    pdf.bullet('CMS-0057-F mandates FHIR-based PA APIs by January 2027 (regulatory tailwind)')
    pdf.bullet('AMA 2024: 39 PAs/physician/week, 13 hours/week, 93% say PA delays care')

    pdf.sub_title('Who Serves What Today')
    pdf.add_table(
        ['Segment', 'State', 'Key Players'],
        [
            ['Medication PA (providers)', 'Saturated', 'Tandem, CoverMyMeds, Surescripts'],
            ['Medical PA (large systems)', 'Emerging', 'Humata, Waystar, Rhyme'],
            ['Medical PA (payers)', 'Cohere dominates', 'Cohere Health ($200M)'],
            ['Medical PA (specialty)', 'WIDE OPEN', 'No dominant player'],
            ['PA voice call follow-up', 'Infinitus owns it', 'Infinitus ($103M)'],
            ['PA + elig (therapy)', 'Silna early', 'Silna Health ($27M)'],
        ],
        col_widths=[55, 40, 95],
        highlight_rows=[3],
    )

    # ══════════════════════════════════════════════════════════════
    # SECTION 2: MARKET OVERVIEW
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('2. Market Overview')
    pdf.body_text(
        'The PA software market is estimated at $2.5-2.8B in 2024/2025, projected to reach '
        '$5.8-8.2B by 2033. Key tailwinds include CMS-0057 (effective Jan 2026, FHIR APIs by Jan 2027), '
        'the new WISeR Medicare pilot launching in 6 states for procedural PA, and growing payer adoption '
        'of AI-powered utilization management.'
    )
    pdf.sub_title('Market Size Estimates')
    pdf.add_table(
        ['Source', '2024 Value', '2032-33 Projection', 'CAGR'],
        [
            ['Market Research Intellect', '$1.2B', '$3.5B (2033)', '15.5%'],
            ['Verified Market Research', '$2.76B', '$5.99B (2032)', '10.2%'],
            ['Stratagem Market Insights', '$2.5B (2025)', '$8.2B (2033)', '15%'],
        ],
        col_widths=[55, 40, 50, 45],
    )
    pdf.sub_title('Two Fundamentally Different Markets')
    pdf.body_text(
        'The PA market splits into pharmacy benefit PA (medication) and medical benefit PA '
        '(procedures, imaging, surgery). These are structurally different:'
    )
    pdf.add_table(
        ['Dimension', 'Pharmacy Benefit PA', 'Medical Benefit PA'],
        [
            ['Electronic standard', 'NCPDP SCRIPT (mature)', 'X12-278 (35% adoption)'],
            ['Dominant network', 'Surescripts (universal)', 'NONE'],
            ['Typical submission', 'EHR-integrated ePA', 'Payer portal / fax / phone'],
            ['Data required', 'Structured (Dx, Rx)', 'Unstructured (notes, labs)'],
            ['Decision speed', 'Real-time or <24hr', '3-14 days'],
            ['Peer-to-peer reviews', 'Rare', 'Common'],
            ['Cost per manual txn', '~$10.97', '~$10.97 (more staff time)'],
            ['Time per transaction', '~20 minutes', '20-45 minutes'],
            ['Appeal process', 'Formulary exception', 'Clinical appeal + P2P'],
        ],
        col_widths=[45, 72, 73],
    )

    # ══════════════════════════════════════════════════════════════
    # SECTION 3: COMPETITIVE LANDSCAPE (17 COMPANIES)
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('3. Competitive Landscape')
    pdf.body_text('17 companies profiled across the PA automation ecosystem.')

    # --- Tandem ---
    pdf.section_title('3.1 Tandem')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medication only - pharmacy benefit PAs'],
            ['Who Pays', 'Pharma companies pay. Free to providers'],
            ['Target', 'Prescribing providers of all sizes'],
            ['Funding', '$137M+ raised. $100M Series C (Jan 2026). $1B valuation'],
            ['Differentiator', 'Fully free. PA forms within 24hrs, handles appeals'],
            ['Limitation', 'Medication/pharmacy benefit ONLY. No procedures/imaging/surgery'],
        ],
        col_widths=[35, 155],
    )

    # --- CoverMyMeds ---
    pdf.section_title('3.2 CoverMyMeds (McKesson)')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medication only - ePA and Real-Time Benefit Check'],
            ['Who Pays', 'Free to providers. Revenue from pharma/payers'],
            ['Scale', '950K+ providers, 50K+ pharmacies, 43M PAs in 2025'],
            ['EHR', 'Connected to 75% of EHR systems'],
            ['Differentiator', 'Largest ePA network. Acquired RxLightning + FastAuth'],
            ['Complaints', 'Degraded post-acquisition, poor error messaging, slow support'],
        ],
        col_widths=[35, 155],
    )

    # --- Cohere Health ---
    pdf.page_break_check(60)
    pdf.section_title('3.3 Cohere Health')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medical/surgical AND medication - full UM suite'],
            ['Who Pays', 'Payers pay. Free to providers via payer-contracted portal'],
            ['Funding', '$200M total. $90M Series C (May 2025) led by Temasek'],
            ['Scale', '660K+ providers, 12M+ PA requests/year'],
            ['Differentiator', 'Payer-side UM platform. 85% real-time. Trust-score PA adjustment'],
            ['Limitation', 'Providers dont choose Cohere - payers do'],
        ],
        col_widths=[35, 155],
    )

    # --- Infinitus ---
    pdf.page_break_check(60)
    pdf.section_title('3.4 Infinitus Health')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Both - but PA follow-up calls only, not submission'],
            ['Who Pays', 'Providers, health systems, life sciences companies'],
            ['Funding', '$103M total. $51.5M Series C (Oct 2024) by a16z'],
            ['Scale', '5M+ calls automated, 100M minutes saved, 44% of Fortune 50 HC'],
            ['Differentiator', 'AI voice agents that call payers, navigate IVR, talk to reps'],
            ['Limitation', 'Does NOT automate PA submission. Only phone call layer'],
        ],
        col_widths=[35, 155],
    )

    # --- Rhyme ---
    pdf.page_break_check(60)
    pdf.section_title('3.5 Rhyme (fka PriorAuthNow)')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medical/surgical AND medication - full PA network'],
            ['Who Pays', 'Payers sponsor provider access. Free to qualifying providers'],
            ['Funding', '$57-59M total (Series C). Insight Partners, Health2047'],
            ['Scale', '91 of largest hospital systems, 300+ payers, 5M+ PAs/year'],
            ['Differentiator', 'Two-sided network. LiveAuth real-time PA. Dragon Copilot partner'],
            ['Limitation', 'Enterprise only. Not accessible to small/mid practices'],
        ],
        col_widths=[35, 155],
    )

    # --- Silna Health ---
    pdf.page_break_check(60)
    pdf.section_title('3.6 Silna Health')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Both medication and medical/surgical + eligibility + benefits'],
            ['Who Pays', 'Providers pay'],
            ['Funding', '$27M total. $22M Series A (Mar 2025) by Accel + Bain Capital'],
            ['Target', 'Specialty practices - ABA, PT, OT, speech, behavioral health'],
            ['Differentiator', 'Care Readiness Platform. 30min to 30sec. 99.8% success rate'],
            ['Limitation', 'Focused on therapy/behavioral - not surgical/imaging specialties'],
        ],
        col_widths=[35, 155],
    )

    # --- Humata Health ---
    pdf.page_break_check(60)
    pdf.section_title('3.7 Humata Health')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medical/surgical focus - imaging, radiology, procedures'],
            ['Who Pays', 'Health systems/providers pay'],
            ['Funding', '$25M (Jun 2024). Blue Venture Fund, Optum Ventures'],
            ['Scale', '225+ hospitals, 42K+ physicians, 200K+ PAs/year'],
            ['Differentiator', 'Founded by ex-Olive AI pres + Mayo radiologist. 96% first-pass'],
            ['Limitation', 'Enterprise only (large health systems). Founded 2023'],
        ],
        col_widths=[35, 155],
    )

    # --- Waystar ---
    pdf.page_break_check(60)
    pdf.section_title('3.8 Waystar (NASDAQ: WAY)')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Both medical and medication - part of broader RCM platform'],
            ['Who Pays', 'Providers/health systems pay'],
            ['Revenue', 'Public company. FY2025: $1.1B. FY2026 guide: $1.27-1.29B'],
            ['Differentiator', 'Auth Accelerate: 70% faster, 85% auto-approval, 75% less wait'],
            ['Limitation', 'PA is one module in massive RCM suite. Enterprise pricing'],
        ],
        col_widths=[35, 155],
    )

    # --- Availity ---
    pdf.page_break_check(60)
    pdf.section_title('3.9 Availity')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Both medical and medication - PA submission and tracking'],
            ['Who Pays', 'Payers fund core network. Premium solutions to providers/payers'],
            ['Scale', '3.5M+ providers, 95% of payers. ~$330M revenue, ~$5.5B valuation'],
            ['Differentiator', 'Largest health info network. 80% touchless via Intelligent UM'],
            ['Complaints', '1.2/5 on PissedConsumer. "Worst provider portal on the market"'],
        ],
        col_widths=[35, 155],
    )

    # --- Surescripts ---
    pdf.page_break_check(60)
    pdf.section_title('3.10 Surescripts')
    pdf.add_table_left(
        ['Dimension', 'Detail'],
        [
            ['PA Type', 'Medication only - ePA network via CompletEPA'],
            ['Who Pays', 'Transaction fees to EHR vendors, PBMs, pharmacies'],
            ['Scale', 'Acquired by TPG for $1.8B (28x EBITDA). ~$435M revenue'],
            ['Differentiator', 'Touchless PA: median 22-second approval. 76K+ prescribers'],
            ['Limitation', 'Medication/pharmacy benefit ONLY. Infrastructure, not product'],
        ],
        col_widths=[35, 155],
    )

    # --- Additional Players ---
    pdf.page_break_check(50)
    pdf.section_title('3.11-3.14 Additional Players')
    pdf.add_table(
        ['Company', 'PA Type', 'Focus', 'Notes'],
        [
            ['Infinx', 'Medical/surgical', 'Specialty practices', 'AI + human hybrid. Radiology, ortho, cardio'],
            ['Myndshft/DrFirst', 'Both', 'All sizes', 'Acquired Apr 2024. Blockchain + AI. 600+ payers'],
            ['Valer Health', 'Both', 'Mid-large orgs', 'Single portal for all payers. 75+ integrations'],
            ['Develop Health', 'Medication (expanding)', 'Virtual care', '$14.3M Series A. GenAI-native. 12+ LLM pipelines'],
        ],
        col_widths=[35, 35, 40, 80],
    )

    # ══════════════════════════════════════════════════════════════
    # SECTION 4: COMPETITIVE MATRIX
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('4. Competitive Matrix')
    pdf.add_table(
        ['Company', 'Med PA', 'Surg PA', 'Who Pays', 'Target', 'Funding'],
        [
            ['Tandem', 'YES', 'NO', 'Pharma', 'All providers', '$137M'],
            ['CoverMyMeds', 'YES', 'NO', 'Pharma/Payer', 'All providers', 'McKesson'],
            ['Surescripts', 'YES', 'NO', 'Network fees', 'Infrastructure', '$1.8B acq'],
            ['Develop Health', 'YES', 'Planned', 'Providers', 'Virtual care', '$14.3M'],
            ['Cohere Health', 'YES', 'YES', 'Payers', 'Health plans', '$200M'],
            ['Rhyme', 'YES', 'YES', 'Payers', 'Large systems', '$57M'],
            ['Availity', 'YES', 'YES', 'Payers/Prov', 'All sizes', '~$5.5B val'],
            ['Waystar', 'YES', 'YES', 'Providers', 'Large systems', '$1.1B rev'],
            ['Humata Health', 'NO*', 'YES', 'Providers', 'Large systems', '$25M'],
            ['Infinx', 'NO*', 'YES', 'Providers', 'Specialty', 'Private'],
            ['Silna Health', 'YES', 'YES', 'Providers', 'Therapy/BH', '$27M'],
            ['Myndshft/DrFirst', 'YES', 'YES', 'Providers', 'All sizes', 'Acquired'],
            ['Valer Health', 'YES', 'YES', 'Providers', 'Mid-large', 'Private'],
            ['Infinitus', 'Calls', 'Calls', 'Providers', 'Enterprise', '$103M'],
        ],
        col_widths=[33, 20, 20, 32, 40, 45],
    )

    pdf.callout_box(
        'THE GAP: Medical/surgical PA automation for small-to-mid specialty practices (5-50 physicians) '
        '-- orthopedics, cardiology, pain management, GI, neurology, urology. No dominant player exists.',
        'green'
    )

    # ══════════════════════════════════════════════════════════════
    # SECTION 5: MEDICAL/SURGICAL PA GAP ANALYSIS
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('5. Medical/Surgical PA Gap Analysis')

    pdf.sub_title('Services Requiring Medical/Surgical PA')
    pdf.bullet('High-tech imaging: MRI, CT, PET/CT, nuclear medicine, interventional radiology')
    pdf.bullet('Surgical: Total knee/hip, spinal fusion, CABG, stent, bariatric, hernia')
    pdf.bullet('DME: Power wheelchairs, CPAP/BiPAP, prosthetics, orthotics, home oxygen')
    pdf.bullet('Outpatient: PT/OT, infusion therapy, radiation, dialysis, sleep studies, genetic testing')
    pdf.bullet('Referrals/Admissions: SNF stays, inpatient rehab, home health, hospice')

    pdf.sub_title('Specialties with Highest PA Burden')
    pdf.add_table(
        ['Specialty', 'PA Burden Rate', 'Key Pain Points'],
        [
            ['Radiation Oncology', '97%', 'Cancer treatment delays, highest PA prevalence'],
            ['Cardiology', '93%', 'High-volume imaging PAs, cath delays'],
            ['Diagnostic Radiology', '91%', 'Inconsistent payer rules, P2P for denials'],
            ['Orthopedics', 'Very High', 'Forced conservative tx before imaging'],
            ['Oncology/Hematology', 'Very High', 'Drug + procedure PAs, weeks of delay'],
            ['Rheumatology', '96% approved', 'Near-universal approval yet still required'],
        ],
        col_widths=[45, 35, 110],
    )

    pdf.sub_title('The Volume and Cost')
    pdf.bullet('Medicare Advantage alone: 53M PA determinations in 2024 (up from 44M in 2021)')
    pdf.bullet('Medical benefit PAs: ~10% of volume but majority of labor burden and cost')
    pdf.bullet('Manual PA cost: $10.97/transaction vs $1.88 electronic vs $0.05 fully automated')
    pdf.bullet('Industry savings from full electronic adoption: $515M annually (CAQH)')
    pdf.bullet('62% of providers lack technology to determine if PA is required before submitting')

    pdf.page_break_check(50)
    pdf.sub_title('The Appeal Paradox')
    pdf.callout_box(
        'APPEAL PARADOX: 83% of PA appeals succeed, yet only 10% of denials are appealed. '
        'In Medicare Advantage alone, 2.9M wrongful denials go unchallenged annually. '
        'Per practice: $148K-$370K in lost revenue per year from unappealed denials.',
        'red'
    )
    pdf.body_text(
        'Peer-to-peer reviews for orthopedic imaging (CT/MRI) result in nearly all denials being '
        'overturned -- yet physicians must spend 15-30 minutes per call, scheduled 5-10 days out. '
        'The process is so burdensome that most practices simply accept denials.'
    )

    pdf.sub_title('Why Medical PA Is Fundamentally Harder Than Medication PA')
    pdf.bullet('No unified electronic standard (Surescripts equivalent does not exist)')
    pdf.bullet('Requires unstructured clinical documentation -- chart notes, labs, imaging reports, letters of medical necessity')
    pdf.bullet('Payer fragmentation: 10 payers = 10 portals, 10 logins, 10 sets of rules')
    pdf.bullet('Radiology benefit managers add another layer (EviCore, Evolent/NIA)')
    pdf.bullet('Peer-to-peer reviews: unique to medical PA, 15-30 min physician time per call')
    pdf.bullet('Multi-step workflow: verify > determine > gather docs > submit > track > respond > P2P > appeal > update EHR')
    pdf.bullet('Time-sensitivity: delayed imaging delays surgery, cascading scheduling + financial impact')

    pdf.page_break_check(40)
    pdf.sub_title('Regulatory Tailwind: CMS-0057-F')
    pdf.body_text(
        'CMS Interoperability and Prior Authorization Final Rule mandates:'
    )
    pdf.bullet('FHIR-based PA APIs from all payers by January 2027')
    pdf.bullet('72-hour expedited and 7-day standard PA decision timelines (effective Jan 2026)')
    pdf.bullet('CMS WISeR pilot: 6 states, procedural PA for skin/tissue, nerve stimulators, knee arthroscopy')
    pdf.bullet('Creates a standardized API layer that new entrants can build on')

    # ══════════════════════════════════════════════════════════════
    # SECTION 6: USER COMPLAINTS & DEMAND SIGNALS
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('6. User Complaints & Demand Signals')

    pdf.sub_title('AMA 2024 Prior Authorization Physician Survey (1,000 physicians)')
    pdf.add_table(
        ['Metric', 'Finding'],
        [
            ['Avg PAs per physician per week', '39'],
            ['Hours spent on PA per week', '13 hours'],
            ['PA delays patient care', '93%'],
            ['PA contributes to burnout', '89%'],
            ['PA caused treatment abandonment', '82%'],
            ['PA caused serious adverse event', '29%'],
            ['PA led to patient paying out of pocket', '79%'],
            ['PA increases overall healthcare costs', '88%'],
            ['Physicians who always appeal denials', '20%'],
            ['Concern AI will increase denial rates', '61%'],
        ],
        col_widths=[100, 90],
    )

    pdf.sub_title('MGMA Practice Management Data')
    pdf.bullet('92% of practices have hired staff solely to handle PA volume')
    pdf.bullet('60% of practices need at least 3 employees per PA request')
    pdf.bullet('35% of practices spend 35+ minutes per PA request')
    pdf.bullet('PA staffing costs jumped 43% between 2019 and 2024')
    pdf.bullet('PA ranked #1 administrative burden year after year')

    pdf.page_break_check(50)
    pdf.sub_title('CAQH 2024 Index')
    pdf.add_table(
        ['Metric', 'Value'],
        [
            ['Manual PA cost per transaction', '$12.88'],
            ['Electronic PA cost per transaction', '$0.05'],
            ['% PAs processed electronically', 'Only 35%'],
            ['% supporting ePA API (CMS 2027)', 'Only 9%'],
            ['Annual savings from full e-adoption', '$20 billion'],
            ['Average time for manual PA', '24 minutes'],
            ['Fax usage trend', 'INCREASING (2024 vs 2023)'],
        ],
        col_widths=[100, 90],
    )

    pdf.page_break_check(60)
    pdf.sub_title('Product-Specific Complaints')

    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(0, 7, 'CoverMyMeds (4.0/5 Capterra, declining):', new_x="LMARGIN", new_y="NEXT")
    pdf.bullet('"It used to be very good but I will avoid using this system at all cost"')
    pdf.bullet('Unreliable submission status -- says PA not submitted when it was')
    pdf.bullet('Poor error messaging, degraded after McKesson acquisition')
    pdf.bullet('Missing state-specific standardized forms')

    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 7, 'Availity (1.2/5 PissedConsumer):', new_x="LMARGIN", new_y="NEXT")
    pdf.bullet('"The most frustrating application I have ever used" -- 40yr IT veteran')
    pdf.bullet('"Intentionally designed to slow submissions process down"')
    pdf.bullet('No appeal/reconsideration tab for preauthorizations')
    pdf.bullet('Authentication lockouts, 22-52 minute support wait times')
    pdf.bullet('CPT procedure code recognition failures')

    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 7, 'Waystar:', new_x="LMARGIN", new_y="NEXT")
    pdf.bullet('Enterprise pricing not accessible to small practices')
    pdf.bullet('Steep learning curve, complex implementation')

    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 7, 'Tandem:', new_x="LMARGIN", new_y="NEXT")
    pdf.bullet('Medication only -- no medical/surgical PA')
    pdf.bullet('Limited EHR integrations')
    pdf.bullet('Cannot handle phone-call-based authorizations')

    pdf.page_break_check(60)
    pdf.sub_title('Real Voices: Horror Stories')
    pdf.body_text(
        'From FixPriorAuth.org (AMA-supported):'
    )
    pdf.bullet(
        '"The medicine my doctor prescribed required prior authorization. While waiting for the appeal, '
        'my colon perforated. I received my approval letter the day I had emergency surgery to remove my colon."'
    )
    pdf.bullet(
        '"The insurance made me go through 2 weeks of resting, 3 weeks of physical therapy, plus a '
        'fluid removal attempt -- all before I could even get an MRI my ortho doc with 40 yrs experience '
        'knew I needed. From start to finish I was laid up 4 months and even lost my job."'
    )
    pdf.bullet(
        '"It\'s a guessing game. We don\'t actually know what piece of information the insurer is looking for, '
        'so we send a bunch of explanations. But if it doesn\'t exactly match, it won\'t get approved."'
    )

    pdf.sub_title('The AI Critique')
    pdf.body_text(
        '"Prior authorization AI is a case study in healthcare\'s tendency to automate dysfunction rather '
        'than fix it -- a faster version of a broken system, not a better one." (Healthcare Huddle)'
    )
    pdf.bullet('Payers use AI to deny faster; providers use AI to appeal faster. Net: same dysfunction')
    pdf.bullet('61% of physicians concerned AI will increase denial rates')
    pdf.bullet('75% of ePA users still use multiple PA methods simultaneously')

    # ══════════════════════════════════════════════════════════════
    # SECTION 7: UNMET NEEDS
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('7. Unmet Needs')
    pdf.body_text('Based on complaints, gaps, and frustrations across all sources:')

    needs = [
        ('Unified Medical + Pharmacy PA: ',
         'Most tools handle either pharmacy (CoverMyMeds, Tandem) or medical (Waystar, Cohere), not both. '
         'Providers need one platform for all PA types.'),
        ('EHR-Embedded Workflow: ',
         '75% of ePA users still use multiple methods. #1 frustration is context-switching between portals. '
         'PA should happen inside the EHR without opening a separate website.'),
        ('Real-Time Payer Transparency: ',
         '"We don\'t know what the insurer is looking for." Providers need exact payer criteria BEFORE submission.'),
        ('Surgical/Procedural PA Automation: ',
         'Most PA software is medication-focused. Surgical, DME, and imaging PAs remain largely manual.'),
        ('Appeal Automation: ',
         'Only 10% of denials appealed despite 83% success rate. Automated appeal letter generation is a major gap.'),
        ('Cross-Payer Status Tracking: ',
         'No unified dashboard to track pending PAs across all payers in real time.'),
        ('Small/Mid Practice Affordability: ',
         'Waystar and enterprise solutions are priced out of reach. CoverMyMeds is free but unreliable.'),
        ('Phone Call Elimination: ',
         '~20% of PA approvals still require phone calls. Infinitus automates follow-up but not full workflow.'),
        ('Payer-Specific Rules Engine: ',
         'Each payer has different criteria, forms, timelines. Auto-updating rules per CPT/HCPCS code needed.'),
        ('Proactive PA Detection: ',
         '"Physicians often don\'t know until the pharmacy whether treatments will be covered." '
         'Need to know at point of ordering if PA required and likelihood of approval.'),
    ]
    for i, (prefix, text) in enumerate(needs, 1):
        pdf.bullet(text, f'{i}. {prefix}')

    # ══════════════════════════════════════════════════════════════
    # SECTION 8: WHITE SPACE MAP
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('8. White Space Map')
    pdf.body_text(
        'The single largest underserved segment in the PA market:'
    )

    pdf.callout_box(
        'TARGET: Small-to-mid specialty practices (5-50 physicians) in orthopedics, cardiology, pain '
        'management, gastroenterology, neurology, and urology that submit high volumes of medical benefit '
        'PAs for procedures, imaging, and surgeries.',
        'green'
    )

    pdf.sub_title('Why This Segment Is Underserved')
    pdf.bullet('Too small for Waystar/Rhyme/Humata enterprise solutions')
    pdf.bullet('Not therapy/behavioral health (Silna\'s focus)')
    pdf.bullet('Need software, not outsourced human staff (Infinx\'s model)')
    pdf.bullet('No pharma-funded free model for medical PA (unlike medication PA)')
    pdf.bullet('No equivalent of Surescripts network for medical benefit PA')

    pdf.sub_title('Why Now')
    pdf.bullet('CMS-0057-F creates standardized FHIR API layer by Jan 2027 -- reduces integration cost')
    pdf.bullet('CMS WISeR pilot expands procedural PA requirements (more demand, more pain)')
    pdf.bullet('AI/LLM technology can now handle unstructured clinical documentation (chart notes, imaging reports)')
    pdf.bullet('Olive AI collapse ($4B peak) left a vacuum -- Humata acquired remnants but serves enterprise only')
    pdf.bullet('Fax usage is INCREASING -- the market is getting worse, not better, for small practices')

    pdf.sub_title('The Opportunity by the Numbers')
    pdf.add_table(
        ['Metric', 'Value'],
        [
            ['Addressable practices (specialty, 5-50 docs)', '~50,000-80,000 in the US'],
            ['Avg PAs per physician per week', '39 (AMA 2024)'],
            ['Hours spent on PA per physician per week', '13 hours'],
            ['Cost per manual PA transaction', '$10.97-$12.88'],
            ['Lost revenue from unappealed denials/practice', '$148K-$370K/year'],
            ['PA staffing cost per practice', '$68,274/practitioner/year'],
            ['Medical PA electronic adoption', 'Only 35% (vs 80% pharmacy)'],
            ['Appeal success rate', '83% (only 10% appealed)'],
            ['PA software market size (2025)', '$2.5-2.8B'],
            ['PA software market projection (2033)', '$5.8-8.2B'],
        ],
        col_widths=[110, 80],
    )

    pdf.page_break_check(40)
    pdf.sub_title('Defensibility Moats')
    pdf.bullet('Payer rules engine: building a comprehensive, auto-updating database of payer-specific criteria per CPT code is a compounding data asset')
    pdf.bullet('Clinical documentation AI: training models on specialty-specific chart notes for auto-generated letters of medical necessity')
    pdf.bullet('Network effects: as more practices submit through the platform, payer adoption and data improve for everyone')
    pdf.bullet('CMS FHIR mandate: first movers who build on the new API standard gain adoption before legacy players migrate')

    # ══════════════════════════════════════════════════════════════
    # SECTION 9: KEY SOURCES
    # ══════════════════════════════════════════════════════════════
    pdf.add_page()
    pdf.section_title_lg('9. Key Sources')
    sources = [
        'AMA - 2024 Prior Authorization Physician Survey',
        'AMA - Fixing Prior Auth: Nearly 40 Per Week',
        'AMA - Over 80% of PA Appeals Succeed',
        'KFF - 53M Medicare Advantage PA Determinations (2024)',
        'CAQH 2024 Index Report',
        'MGMA - The Prior Authorization Landscape in 2025',
        'Cohere Health - Humana Imaging Expansion',
        'Humata Health - $25M Funding Round (Fierce Healthcare)',
        'Silna Health - $27M Funding (BusinessWire)',
        'DrFirst Acquires Myndshft (DrFirst)',
        'Waystar Auth Accelerate (Waystar)',
        'CMS-0057-F Interoperability Rule',
        'Radiology Business - PA Burden by Specialty',
        'PubMed - Peer-to-Peer Reviews for CT/MRI',
        'Agadia - Electronic Medical PA',
        'CAQH - PA Cost Data',
        'Fierce Healthcare - PA Costs Increasing',
        'Surescripts - PA Challenges Data Brief',
        'Market Research Intellect - PA Software Market',
        'Tandem - $1B Valuation (Bloomberg, Jan 2026)',
        'Surescripts - TPG Acquisition $1.8B (Axios)',
        'Healthcare Huddle - PA AI Arms Race',
        'FixPriorAuth.org - Patient Stories',
        'Availity - PissedConsumer Reviews',
        'CoverMyMeds - Capterra Reviews',
    ]
    for s in sources:
        pdf.bullet(s)

    # ── Save ──
    out = 'PA_Competitive_Scan_Feb2026.pdf'
    pdf.output(out)
    print(f'Generated: {out} ({pdf.pages_count} pages)')


if __name__ == '__main__':
    generate_pdf()
