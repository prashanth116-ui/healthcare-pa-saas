"""Generate comprehensive Healthcare Digital Health Opportunities PDF.
Covers: Pain Points, Competitive Landscape, Financial Models,
Interview Scripts, and Technical Architecture."""
from fpdf import FPDF


class HealthPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Healthcare Digital Health Opportunities - Full Research', align='R')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', align='C')

    def section_title(self, title):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(21, 101, 192)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(21, 101, 192)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def section_title_lg(self, title):
        self.set_font('Helvetica', 'B', 18)
        self.set_text_color(21, 101, 192)
        self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(21, 101, 192)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.set_line_width(0.2)
        self.ln(6)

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

    def code_block(self, text):
        self.set_font('Courier', '', 8)
        self.set_fill_color(240, 240, 240)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + 5)
        self.multi_cell(180, 4.5, text, fill=True)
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
        """Table with left-aligned text columns."""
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
                align = 'L' if i > 0 else 'L'
                self.cell(col_widths[i], 6, str(cell), border=1, fill=True, align=align)
            self.ln()
        self.ln(3)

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

    def callout_box(self, text):
        self.set_font('Helvetica', 'B', 10)
        self.set_fill_color(255, 243, 224)
        self.set_draw_color(255, 152, 0)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + 5)
        self.multi_cell(180, 6, text, fill=True, border=1)
        self.ln(3)


def generate_pdf():
    pdf = HealthPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ==================== TITLE PAGE ====================
    pdf.add_page()
    pdf.ln(30)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_text_color(21, 101, 192)
    pdf.cell(0, 15, 'Healthcare Digital Health', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, 'Opportunities', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, 'Market Research, Competitive Analysis & Business Planning', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.set_font('Helvetica', 'I', 11)
    pdf.cell(0, 8, 'February 2026', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.set_draw_color(21, 101, 192)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(15)

    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(50, 50, 50)
    pdf.body_text('Contents:')
    pdf.bullet('Section 1: Pain Point Analysis & Opportunity Scoring')
    pdf.bullet('Section 2: Prior Authorization Automation - Deep Dive')
    pdf.bullet('Section 3: Care Transitions / Hospital Discharge - Deep Dive')
    pdf.bullet('Section 4: Specialist Referral & Access - Deep Dive')
    pdf.bullet('Section 5: Head-to-Head Comparison & Recommendation')
    pdf.bullet('Section 6: Financial Models (3-Year Projections)')
    pdf.bullet('Section 7: Customer Interview Scripts')
    pdf.bullet('Section 8: Go-to-Market Strategy')

    # ==================== SECTION 1: PAIN POINT ANALYSIS ====================
    pdf.add_page()
    pdf.section_title_lg('Section 1: Pain Point Analysis')

    pdf.body_text(
        'Seven major healthcare pain points were evaluated across market size, regulatory complexity, '
        'technical difficulty, competitive intensity, and time to revenue.'
    )

    pdf.add_table(
        ['#', 'Pain Point', 'Market', 'Competition', 'Time to Rev', 'Score'],
        [
            ['1', 'Prior Auth Automation', '$75-100B', 'High', '6-12 mo', 'A-'],
            ['2', 'Mental Health Matching', '$15-20B', 'Very High', '3-6 mo', 'B'],
            ['3', 'Chronic Disease RPM', '$50-60B', 'High', '12-18 mo', 'B-'],
            ['4', 'Care Transitions', '$65-75B', 'Medium', '6-12 mo', 'A'],
            ['5', 'Rx Price Transparency', '$100B', 'High', '3-6 mo', 'B+'],
            ['6', 'Specialist Referral', '$50-70B', 'Medium', '6-9 mo', 'A'],
            ['7', 'Medical Billing', '$250-350B', 'Very High', '6-12 mo', 'B+'],
        ],
        col_widths=[10, 50, 30, 30, 30, 20],
        highlight_rows=[0, 3, 5],
    )

    pdf.sub_title('Top 3 Picks')

    pdf.bullet(
        'Sweet spot of large market, medium competition, clear ROI (hospitals pay to avoid '
        'readmission penalties), no device/FDA risk. Hospitals are desperate and already budget for this.',
        '1. Care Transitions: '
    )
    pdf.bullet(
        'Lowest regulatory burden, fragmented market with no dominant player, transaction-based '
        'revenue scales naturally. Every PCP office deals with this daily.',
        '2. Specialist Referral: '
    )
    pdf.bullet(
        'Massive pain, everyone hates it, clear $200-500/provider/month willingness to pay. '
        'Competition is high but the market is so big it doesn\'t matter.',
        '3. Prior Auth Automation: '
    )

    pdf.ln(3)
    pdf.sub_title('Avoided')
    pdf.bullet('Chronic Disease RPM - hardware = capital intensive')
    pdf.bullet('Mental Health Matching - regulatory nightmare + BetterHelp/Talkspace entrenched')
    pdf.bullet('Medical Billing - Waystar, Athena, Change Healthcare dominate')

    # ==================== SECTION 2: PRIOR AUTH DEEP DIVE ====================
    pdf.add_page()
    pdf.section_title_lg('Section 2: Prior Authorization Automation')

    pdf.section_title('Competitive Landscape')
    pdf.add_table_left(
        ['Tier', 'Company', 'Focus', 'Funding'],
        [
            ['Dominant', 'CoverMyMeds (McKesson)', 'Medication ePA network', '43M PAs/yr'],
            ['Dominant', 'Waystar', 'Provider-side RCM + PA', 'Public (85% auto-appr)'],
            ['Dominant', 'Availity', 'Payer-provider connectivity', 'Acq. Olive AI assets'],
            ['AI-native', 'Cohere Health', 'Payer-side UM/PA', '$106M+'],
            ['AI-native', 'Infinitus Health', 'AI voice agents for PA calls', '$51.5M (a16z)'],
            ['AI-native', 'Rhyme', 'PA + payer bridge', '$58.8M'],
            ['AI-native', 'Silna Health', 'PA + eligibility', '$27M Series A'],
            ['AI-native', 'Develop Health', 'GenAI medication PA', '$17.6M Series A'],
            ['Cautionary', 'Olive AI', 'Tried to do everything', 'Was $4B -- DEAD'],
        ],
        col_widths=[25, 50, 60, 55],
    )

    pdf.section_title('Regulatory Catalyst: CMS-0057-F')
    pdf.callout_box(
        'CMS Final Rule creates a forced buying wave:\n'
        'Jan 2026: Payers must respond within 72h (urgent) / 7d (standard) + public reporting\n'
        'Jan 2027: Payers must implement FHIR-based Prior Auth API (Da Vinci PAS v2.1.0)'
    )
    pdf.body_text(
        'Applies to Medicare Advantage, Medicaid managed care, ACA exchange plans. Every payer must modernize.'
    )

    pdf.section_title('The Numbers')
    pdf.bullet('39 PAs per physician per week, consuming 13 hours of staff time')
    pdf.bullet('$35 billion/year spent on PA administration')
    pdf.bullet('25% of physicians report PA has led to a serious adverse event')
    pdf.bullet('88% of pharmacists say PA delays treatment')
    pdf.bullet('45-59% of PAs still submitted by phone/fax')

    pdf.section_title('Market Gaps')
    pdf.bullet('Small practices underserved - enterprise solutions too expensive for 1-10 physician practices')
    pdf.bullet('Cross-payer fragmentation - every payer has different forms, portals, rules')
    pdf.bullet('Appeals automation is a blue ocean - nobody automates denial/appeal well')
    pdf.bullet('Specialty-specific intelligence missing - oncology PA != cardiology PA')

    pdf.section_title('MVP Scope (3-6 months)')
    pdf.add_table(
        ['Feature', 'What It Does'],
        [
            ['Payer rules engine', 'DB of PA requirements by payer + CPT code'],
            ['Smart form auto-fill', 'Pull patient data via FHIR to pre-populate'],
            ['Multi-payer submission', 'RPA/API submission to top 10-15 payers'],
            ['Status dashboard', 'Track all pending PAs in one view'],
            ['AI appeal drafting', 'Auto-generate appeal with clinical citations'],
        ],
        col_widths=[50, 140],
    )

    pdf.body_text(
        'Target: Mid-size specialty practices (5-20 physicians) in ortho, oncology, cardiology.\n'
        'Pricing: $5-15/PA transaction or $500-2K/month SaaS.\n'
        'Market: $3.1B growing to $16.1B by 2033 (19% CAGR).'
    )

    # ==================== SECTION 3: CARE TRANSITIONS ====================
    pdf.add_page()
    pdf.section_title_lg('Section 3: Care Transitions / Hospital Discharge')

    pdf.section_title('Competitive Landscape')
    pdf.add_table_left(
        ['Tier', 'Company', 'Focus', 'Funding/Status'],
        [
            ['Dominant', 'CarePort (WellSky)', 'Post-acute referral network', '2,500 hospitals, 54M ref/yr'],
            ['AI leader', 'Qventus', 'AI discharge timing/ops', '$105M Series D, $400M val'],
            ['Engagement', 'CipherHealth', 'Post-discharge follow-up', 'Established'],
            ['Engagement', 'Memora Health', 'SMS patient engagement', 'Acq. by Commure Dec 2024'],
            ['Post-acute', 'Olio Health', 'Cross-setting coordination', '$11M Series B'],
            ['Post-acute', 'Post Acute Analytics', 'Analytics-driven', '$43M (Humana, Warburg)'],
            ['Early AI', 'Casera', 'AI case manager agent', '$1M seed Dec 2025'],
            ['Early AI', 'Vital', 'AI discharge summaries', 'Early stage'],
        ],
        col_widths=[25, 45, 55, 65],
    )

    pdf.section_title('Regulatory Tailwinds')
    pdf.callout_box(
        'HRRP Penalties Increasing: 240 hospitals (8.1%) face 1%+ penalties in FY2026\n'
        'CMS TEAM Model (Jan 2026): Mandatory 5-year bundled payment, 188 geographic areas\n'
        'Hospitals financially responsible for 30-day post-discharge costs\n'
        'FY2027: Medicare Advantage patients added to readmission evaluations'
    )

    pdf.section_title('The Numbers')
    pdf.bullet('$52.4 billion/year in readmission costs, $25-45B avoidable')
    pdf.bullet('3.8M readmissions/year at $15,200 average cost')
    pdf.bullet('Average penalized hospital faces $760K+/year in readmission costs')
    pdf.bullet('84% of hospitals using FHIR still struggle with data exchange')

    pdf.section_title('Market Gaps')
    pdf.bullet('No AI-native end-to-end platform (Qventus=inpatient ops, CipherHealth=calls, CarePort=referrals)')
    pdf.bullet('Safety-net hospitals underserved - highest penalties, lowest budgets')
    pdf.bullet('Social determinants ignored - #1 readmission driver but no platform addresses SDOH at discharge')
    pdf.bullet('Case managers doing manual busywork - chasing PAs, following up referrals (automatable)')

    pdf.section_title('MVP Scope (3-6 months)')
    pdf.add_table(
        ['Feature', 'Timeline'],
        [
            ['Readmission risk scoring at admission (HL7v2 ADT feed)', '6 weeks'],
            ['Condition-specific discharge checklists + task tracking', '6 weeks'],
            ['Automated post-discharge SMS/voice (Day 1, 3, 7, 14, 30)', '6 weeks'],
            ['TCM billing capture (CPT 99495/99496 - immediate revenue)', '6 weeks'],
        ],
        col_widths=[140, 50],
    )

    pdf.body_text(
        'Target: Community hospitals (150-400 beds) paying HRRP penalties.\n'
        'Pricing: $3-8/discharge (undercut enterprise at $500K+/year).\n'
        'Go-to-market: 90-day free pilot on 1-2 units, prove readmission reduction + TCM billing.'
    )

    # ==================== SECTION 4: SPECIALIST REFERRAL ====================
    pdf.add_page()
    pdf.section_title_lg('Section 4: Specialist Referral & Access')

    pdf.section_title('Competitive Landscape')
    pdf.add_table_left(
        ['Tier', 'Company', 'Focus', 'Funding/Status'],
        [
            ['Pure-play', 'ReferralMD', 'AI referral + fax intake', 'Undisclosed'],
            ['Pure-play', 'AristaMD', 'eConsult + referral', '$76.6M Series C'],
            ['Pure-play', 'Blockit', 'Network integrity, leakage', '$10-14M'],
            ['Pure-play', 'LeadingReach', 'Connected referral network', 'Bootstrapped, 50K+ orgs'],
            ['Pure-play', 'Luma Health', 'Patient engagement + referral', '$156M, merged Nov 2025'],
            ['eConsult', 'RubiconMD', 'PCP-to-specialist eConsults', 'Acq. by CVS/Oak Street'],
            ['Enterprise', 'Innovaccer', 'AI data + referral module', '$375M+'],
            ['Enterprise', 'Kyruus Health', 'Provider search + scheduling', 'Acq. by RevSpring Oct 2025'],
        ],
        col_widths=[25, 38, 60, 67],
    )

    pdf.callout_box(
        'M&A is accelerating: Kyruus, RubiconMD, Luma Health, Thea Health all acquired 2021-2025.\n'
        'Consolidation = opportunity for new entrants.'
    )

    pdf.section_title('The Gaps')
    pdf.bullet('The "dead zone" between referral sent and patient seen is least-innovated workflow')
    pdf.bullet('50% of 100M+ annual referrals never completed (55-65% leakage rate)')
    pdf.bullet('70% of referrals still arrive by fax')
    pdf.bullet('No eConsult-to-referral continuity - platforms are separate silos')
    pdf.bullet('No closed-loop feedback - PCPs rarely learn what happened at specialist visit')

    pdf.section_title('MVP Scope (3-5 months)')
    pdf.add_table(
        ['Feature', 'Timeline'],
        [
            ['AI fax-to-digital intake (Trojan horse)', '4-6 weeks'],
            ['Referral tracking dashboard with aging alerts', '4-6 weeks'],
            ['Provider directory with availability', '3-4 weeks'],
            ['Patient SMS/email automation + self-scheduling', '2-3 weeks'],
            ['Closed-loop PCP notification', '2-3 weeks'],
        ],
        col_widths=[140, 50],
    )

    pdf.body_text(
        'Target: Pilot with one specialty (ortho, cardio, GI) at a mid-size health system.\n'
        'Pricing: $5K-15K/mo pilot, scale to $50K-200K/year.\n'
        'Market: $16B growing to $28B by 2030 (17% CAGR). Under-funded relative to size.'
    )

    # ==================== SECTION 5: HEAD-TO-HEAD ====================
    pdf.add_page()
    pdf.section_title_lg('Section 5: Head-to-Head Comparison')

    pdf.add_table(
        ['Factor', 'Prior Auth', 'Care Transitions', 'Specialist Referral'],
        [
            ['Market size', '$3.1B-$16.1B', '$25-45B avoidable', '$16B-$28B'],
            ['Regulatory tailwind', 'CMS 2026/2027', 'HRRP + TEAM model', 'Weak'],
            ['Competition', 'High', 'Medium', 'Low (fragmented)'],
            ['MVP build time', '3-6 months', '3-6 months', '3-5 months'],
            ['Sales cycle', '1-3 months', '12-18 months', '6-12 months'],
            ['Time to revenue', 'Fastest', 'Slowest', 'Medium'],
            ['Buyer', 'Practice managers', 'CMO/VP Quality', 'Care coord director'],
            ['Buyer pain level', 'Extreme (13h/wk)', 'High ($760K penalties)', 'High (50% leakage)'],
            ['Moat potential', 'Payer rules DB', 'Outcomes data', 'Network effects'],
        ],
        col_widths=[35, 50, 55, 50],
    )

    pdf.section_title('The Case for Each')

    pdf.sub_title('Prior Auth - Pick for SPEED')
    pdf.body_text(
        'Fastest to revenue (sell to practices in 1-3 months), massive regulatory tailwind '
        '(CMS forces payers to build FHIR APIs by 2027), pain is visceral (39 PAs/week, 13h staff time). '
        'Risk: crowded field, but gap for small/mid practices + medical/surgical PA is wide open.'
    )

    pdf.sub_title('Care Transitions - Pick for BIGGEST OUTCOME')
    pdf.body_text(
        'Largest avoidable market ($25-45B), mandatory TEAM model forces hospitals to own 30-day costs, '
        'no AI-native end-to-end platform exists. Risk: hospital sales cycles 12-18 months, competing with '
        '$400M Qventus and entrenched CarePort.'
    )

    pdf.sub_title('Specialist Referral - Pick for EASIEST ENTRY')
    pdf.body_text(
        'Lowest competition, simplest MVP, 70% of referrals still arrive by fax (huge automation opportunity), '
        '50% never completed. Risk: weakest regulatory push, harder to build urgency without penalties.'
    )

    pdf.section_title('Recommendation')
    pdf.callout_box(
        'PRIOR AUTH. The CMS 2027 FHIR mandate is a once-in-a-decade regulatory forcing function. '
        'Every payer must comply, every provider wants relief. Olive AI failure cleared the field. '
        'Remaining players focused on enterprise, leaving specialty practices underserved. '
        'Revenue in months, not years.'
    )

    # ==================== SECTION 6: FINANCIAL MODELS ====================
    pdf.add_page()
    pdf.section_title_lg('Section 6: Financial Models')

    # ---- MODEL 1: PRIOR AUTH ----
    pdf.section_title('Model 1: Prior Authorization Automation')

    pdf.sub_title('Unit Economics Foundation')
    pdf.add_table(
        ['Metric', 'Assumption', 'Rationale'],
        [
            ['Avg physicians/practice', '10', 'Mid-range of 5-20 target'],
            ['PAs per physician/week', '39', 'Industry data'],
            ['PAs per practice/month', '1,690', '10 x 39/wk x 4.33 wks'],
            ['SaaS base fee', '$1,000/mo', 'Mid-range of $500-2K'],
            ['Per-PA transaction fee', '$8', 'Mid-range of $5-15'],
            ['Blended revenue/mo', '$14,520', '$1K + (1,690 x $8)'],
            ['Annual rev/customer', '$174,240', 'Blended monthly x 12'],
            ['Annual churn', '8%', 'Healthcare SaaS benchmark'],
            ['Customer lifetime', '12.5 years', '1/0.08'],
            ['Sales cycle', '2 months', 'Mid-range of 1-3'],
        ],
        col_widths=[50, 50, 90],
        font_size=7,
    )

    pdf.sub_title('3-Year P&L Projection')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['Customers (end of year)', '18', '117', '357'],
            ['MRR (end of year)', '$261K', '$1,699K', '$5,183K'],
            ['ARR (end of year)', '$3,136K', '$20,386K', '$62,194K'],
            ['Recognized Revenue', '$1,568K', '$11,777K', '$41,290K'],
            ['Gross Profit', '$1,253K', '$10,665K', '$38,039K'],
            ['Gross Margin', '79.9%', '90.6%', '92.1%'],
            ['Total OpEx', '$730K', '$1,430K', '$2,810K'],
            ['Net Income', '$523K', '$9,235K', '$35,229K'],
            ['Net Margin', '33.4%', '78.4%', '85.3%'],
        ],
        col_widths=[45, 48, 48, 48],
        highlight_rows=[2, 7],
    )

    pdf.sub_title('Unit Economics')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['CAC', '$11,667', '$5,200', '$4,440'],
            ['LTV', '$1.63M', '$1.70M', '$1.79M'],
            ['LTV:CAC', '140:1', '327:1', '402:1'],
        ],
        col_widths=[45, 48, 48, 48],
    )

    pdf.callout_box('Breakeven: Month 4-5 (after ~3 customers). Funding needed: $200-300K.')

    # ---- MODEL 2: CARE TRANSITIONS ----
    pdf.add_page()
    pdf.section_title('Model 2: Care Transitions / Hospital Discharge')

    pdf.sub_title('Unit Economics Foundation')
    pdf.add_table(
        ['Metric', 'Assumption', 'Rationale'],
        [
            ['Avg discharges/hospital/yr', '15,000', 'Mid-range of 10K-25K'],
            ['Per-discharge fee', '$5', 'Conservative start of $3-8'],
            ['Annual rev/hospital', '$75,000', '15,000 x $5'],
            ['Annual churn', '5%', 'Sticky once integrated'],
            ['Customer lifetime', '20 years', 'Hospitals switch slowly'],
            ['Gross margin (Y1)', '65%', 'Clinical data costs; scales to 75%'],
            ['Sales cycle', '15 months', '12-18mo + 90-day pilot'],
            ['Pilot conversion', '60%', '90-day free pilot filters poor fits'],
        ],
        col_widths=[50, 45, 95],
        font_size=7,
    )

    pdf.sub_title('3-Year P&L Projection')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['Customers (end of year)', '4', '26', '74'],
            ['ARR (end of year)', '$300K', '$2,145K', '$7,215K'],
            ['Recognized Revenue', '$150K', '$1,238K', '$4,875K'],
            ['Gross Profit', '$72K', '$962K', '$4,100K'],
            ['Total OpEx', '$985K', '$1,730K', '$3,100K'],
            ['Net Income (Loss)', '($913K)', '($768K)', '$1,000K'],
            ['Monthly Burn', '$76K', '$64K', 'Profitable'],
            ['Cumulative Cash', '($913K)', '($1,681K)', '($681K)'],
        ],
        col_widths=[45, 48, 48, 48],
        highlight_rows=[5],
    )

    pdf.sub_title('Unit Economics')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['CAC', '$81,250', '$34,091', '$27,600'],
            ['LTV', '$975K', '$1,155K', '$1,463K'],
            ['LTV:CAC', '12.0:1', '33.9:1', '53.0:1'],
        ],
        col_widths=[45, 48, 48, 48],
    )

    pdf.callout_box('Breakeven: Month 28-30 (early Year 3, ~40 hospitals). Funding needed: $2.0-2.5M.')

    pdf.body_text(
        'Key advantage: TCM billing capture can generate $100-300K/year per hospital in '
        'previously uncaptured revenue, making the product self-funding from Day 1.'
    )

    # ---- MODEL 3: SPECIALIST REFERRAL ----
    pdf.section_title('Model 3: Specialist Referral & Access')

    pdf.sub_title('Unit Economics Foundation')
    pdf.add_table(
        ['Metric', 'Assumption', 'Rationale'],
        [
            ['Avg hospitals/system', '10', 'Mid-range of 5-20'],
            ['Avg physicians/system', '400', '200+ employed physicians'],
            ['Referrals per physician/yr', '250', 'Conservative estimate'],
            ['Per-referral fee', '$8', 'Mid-range of $5-15'],
            ['Blended annual rev (Y1)', '$120,000', 'Pilots at lower volume'],
            ['Scales to (Y3)', '$200,000', 'Adoption grows within systems'],
            ['Annual churn', '7%', 'Moderate switching costs'],
            ['Customer lifetime', '14.3 years', '1/0.07'],
        ],
        col_widths=[50, 45, 95],
        font_size=7,
    )

    pdf.sub_title('3-Year P&L Projection')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['Customers (end of year)', '5', '25', '62'],
            ['ARR (end of year)', '$600K', '$4,000K', '$12,400K'],
            ['Recognized Revenue', '$300K', '$2,400K', '$8,600K'],
            ['Gross Profit', '$210K', '$2,022K', '$7,460K'],
            ['Total OpEx', '$730K', '$1,560K', '$3,040K'],
            ['Net Income (Loss)', '($520K)', '$462K', '$4,420K'],
            ['Monthly Burn', '$43K', 'Profitable', 'Profitable'],
            ['Cumulative Cash', '($520K)', '($58K)', '$4,362K'],
        ],
        col_widths=[45, 48, 48, 48],
        highlight_rows=[5],
    )

    pdf.sub_title('Unit Economics')
    pdf.add_table(
        ['Metric', 'Year 1', 'Year 2', 'Year 3'],
        [
            ['CAC', '$50,000', '$30,000', '$33,000'],
            ['LTV', '$1,201K', '$1,693K', '$2,231K'],
            ['LTV:CAC', '24.0:1', '56.4:1', '67.6:1'],
        ],
        col_widths=[45, 48, 48, 48],
    )

    pdf.callout_box('Breakeven: Month 17-19 (mid Year 2, ~12 systems). Funding needed: $600-800K.')

    # ---- COMPARISON ----
    pdf.add_page()
    pdf.section_title('Side-by-Side Comparison')

    pdf.add_table(
        ['Metric', 'Prior Auth', 'Care Transitions', 'Specialist Referral'],
        [
            ['Year 1 ARR', '$3.1M', '$300K', '$600K'],
            ['Year 2 ARR', '$20.4M', '$2.1M', '$4.0M'],
            ['Year 3 ARR', '$62.2M', '$7.2M', '$12.4M'],
            ['Breakeven', 'Month 4-5', 'Month 28-30', 'Month 17-19'],
            ['Funding Needed', '$200-300K', '$2.0-2.5M', '$600-800K'],
            ['LTV:CAC (Y1)', '140:1', '12:1', '24:1'],
            ['LTV:CAC (Y3)', '402:1', '53:1', '68:1'],
            ['Gross Margin (Y3)', '92%', '84%', '87%'],
            ['Rev/Employee (Y3)', '$2.9M', '$375K', '$614K'],
            ['Path to $10M ARR', 'Mid Year 2', 'Late Year 3', 'Month 30-32'],
        ],
        col_widths=[40, 50, 50, 50],
        highlight_rows=[0, 3],
    )

    pdf.section_title('Sensitivity Analysis (Prior Auth)')
    pdf.body_text('What happens if assumptions are wrong:')

    pdf.add_table(
        ['Scenario', 'Y3 ARR', 'Breakeven', 'Funding', 'LTV:CAC'],
        [
            ['Base case', '$62.2M', 'Mo 4-5', '$200-300K', '402:1'],
            ['2x slower acq.', '$31.0M', 'Mo 7-8', '$400-500K', '402:1'],
            ['30% lower price', '$43.5M', 'Mo 5-6', '$250-350K', '268:1'],
            ['2x higher churn', '$57.0M', 'Mo 4-5', '$200-300K', '201:1'],
            ['All combined', '$19.8M', 'Mo 10-12', '$600-800K', '46:1'],
        ],
        col_widths=[38, 35, 30, 42, 30],
        highlight_rows=[0],
    )

    pdf.callout_box(
        'Combined worst case still reaches $10M ARR by mid-Year 3 and profitability. '
        'Prior Auth is the clear winner across every financial metric.'
    )

    pdf.sub_title('Key Financial Takeaways')
    pdf.bullet('Prior Auth wins across every metric -- even worst-case needs under $800K funding')
    pdf.bullet('Transaction model is the differentiator -- per-PA fee on high-volume creates revenue density')
    pdf.bullet('Care Transitions is capital-intensive -- 2.5 years to breakeven, $2-2.5M funding')
    pdf.bullet('Specialist Referral is the middle ground -- $600-800K funding, breakeven Month 17-19')
    pdf.bullet('Revenue/employee separates models: PA $2.9M vs Care Trans $375K at scale')

    # ==================== SECTION 7: INTERVIEW SCRIPTS ====================
    pdf.add_page()
    pdf.section_title_lg('Section 7: Customer Interview Scripts')

    pdf.body_text(
        'Three 20-30 minute interview scripts for customer validation. Each follows a 6-section structure: '
        'Opening, Current State, Pain & Impact, Solution Validation, Willingness to Pay, Closing.'
    )

    # Script 1: Prior Auth
    pdf.section_title('Script 1: Prior Authorization Automation')
    pdf.body_text('Target: Practice managers at specialty clinics (5-20 physicians)')
    pdf.ln(2)

    pdf.sub_title('Opening')
    pdf.body_text(
        '"I\'m doing research into how specialty practices handle prior authorizations -- the good, '
        'the bad, and the ugly. I\'m not selling anything today."'
    )

    pdf.sub_title('Current State (8-10 min)')
    pdf.bullet('Walk me through what happens when a physician orders something that needs PA')
    pdf.bullet('How many PAs is your team processing per week?')
    pdf.bullet('What\'s the mix between phone, fax, and payer portals?')
    pdf.bullet('Which payers give you the most trouble?')
    pdf.bullet('Walk me through your appeals process')
    pdf.bullet('What tools are you using today? EHR, spreadsheet, whiteboard?')
    pdf.bullet('Have you tried CoverMyMeds, Rhyme, Infinitus?')

    pdf.sub_title('Pain & Impact (5-7 min)')
    pdf.bullet('How many hours/week does your team spend on PAs total?')
    pdf.bullet('What does that staffing cost you?')
    pdf.bullet('When PA gets delayed/denied, what\'s the downstream impact?')
    pdf.bullet('On a scale of 1-10, how big of a headache is PA?')
    pdf.bullet('Magic wand: fix one thing about the PA process?')

    pdf.sub_title('Willingness to Pay (3-4 min)')
    pdf.bullet('How would you want to pay -- per PA or flat monthly?')
    pdf.bullet('$5-15 per PA ($500-2K/mo) -- right ballpark? Too high?')
    pdf.bullet('60-day free pilot in exchange for feedback -- interested?')

    # Script 2: Care Transitions
    pdf.add_page()
    pdf.section_title('Script 2: Care Transitions / Hospital Discharge')
    pdf.body_text('Target: Case management directors at community hospitals (150-400 beds)')
    pdf.ln(2)

    pdf.sub_title('Current State (8-10 min)')
    pdf.bullet('Walk me through discharge process: physician order to patient leaving')
    pdf.bullet('What does post-discharge follow-up look like?')
    pdf.bullet('How are you tracking patients after discharge? CarePort, EHR, manual?')
    pdf.bullet('When patient readmits within 30 days, what\'s your review process?')
    pdf.bullet('Are you billing TCM codes (99495/99496)? What\'s capture rate?')
    pdf.bullet('How do you communicate with SNFs, home health, rehab?')

    pdf.sub_title('Pain & Impact (5-7 min)')
    pdf.bullet('Is your hospital paying HRRP penalties? Ballpark dollar impact?')
    pdf.bullet('How many FTEs focused on discharge planning?')
    pdf.bullet('What\'s the biggest gap in your care transitions process?')
    pdf.bullet('Have you piloted any readmission reduction technology?')

    pdf.sub_title('Willingness to Pay')
    pdf.bullet('$3-8/discharge ($5-15K/mo) -- in the right range?')
    pdf.bullet('Would TCM revenue capture offsetting cost change the conversation?')
    pdf.bullet('90-day pilot on one unit (heart failure, pneumonia) -- interested?')

    # Script 3: Specialist Referral
    pdf.section_title('Script 3: Specialist Referral & Access')
    pdf.body_text('Target: Care coordination leads at health systems')
    pdf.ln(2)

    pdf.sub_title('Current State (8-10 min)')
    pdf.bullet('Walk me through: PCP decides patient needs specialist -- what happens?')
    pdf.bullet('How are referrals transmitted? EHR, fax, phone?')
    pdf.bullet('What\'s your referral completion rate? How do you track it?')
    pdf.bullet('Does "referral leakage" resonate? Revenue impact?')
    pdf.bullet('How does PCP find out what happened? Consult note back, or black hole?')
    pdf.bullet('Have you explored eConsults?')

    pdf.sub_title('Pain & Impact (5-7 min)')
    pdf.bullet('How many referrals/week? How many FTEs managing the flow?')
    pdf.bullet('Biggest pain: scheduling, tracking, getting notes back, no-shows?')
    pdf.bullet('Any sentinel events or near-misses from lost referrals?')

    pdf.sub_title('Willingness to Pay')
    pdf.bullet('$3-7/referral ($8-25K/mo) -- reasonable vs leakage revenue?')
    pdf.bullet('90-day pilot on highest-leakage specialties -- worth exploring?')

    # General Tips
    pdf.add_page()
    pdf.section_title('Interview Best Practices')

    pdf.sub_title('During the Call')
    pdf.bullet('Listen 70% / talk 30%')
    pdf.bullet('When they say something interesting: "Tell me more about that"')
    pdf.bullet('Take notes on exact phrases -- their language is your marketing copy')
    pdf.bullet('If they mention a number, repeat it back to confirm')
    pdf.bullet('If they get excited about a feature: "Would you have paid for that last quarter?"')

    pdf.sub_title('After the Call')
    pdf.bullet('Send thank-you email within 2 hours')
    pdf.bullet('Log: pain severity (1-10), willingness to pay, decision maker, referrals')
    pdf.bullet('Highlight vivid quotes for pitch decks')
    pdf.bullet('Flag anyone who said "I\'d pilot that" -- they are your design partners')

    pdf.sub_title('Pattern Recognition (after 5+ calls)')
    pdf.bullet('Same 2-3 payers coming up as worst for PA?')
    pdf.bullet('Leakage number clustering in same range?')
    pdf.bullet('Same feature getting people excited, or different every time?')
    pdf.bullet('Willingness to pay clustering around a specific range?')

    # ==================== SECTION 8: GO-TO-MARKET ====================
    pdf.add_page()
    pdf.section_title_lg('Section 8: Go-to-Market Strategy')

    pdf.section_title('Parallel Track Plan')

    pdf.sub_title('Track 1: Customer Validation (Weeks 1-2)')
    pdf.body_text('Talk to real buyers before writing a line of code.')

    pdf.add_table(
        ['Opportunity', 'Who to Talk To', 'What to Ask'],
        [
            ['Prior Auth', 'Practice managers at specialty clinics', 'Walk me through your last PA'],
            ['Care Transitions', 'Case mgmt directors at hospitals', 'How do you track post-discharge?'],
            ['Specialist Referral', 'Care coordination leads', 'How do referrals flow?'],
        ],
        col_widths=[40, 70, 80],
    )

    pdf.body_text(
        'Goal: 5 conversations per track (15 total). '
        'The one where people say "when can I buy this?" wins.'
    )

    pdf.sub_title('Track 2: Shared Technical Foundation')
    pdf.body_text('All 3 need the same base. Build once:')

    pdf.add_table(
        ['Component', 'Applies To'],
        [
            ['HIPAA-compliant infra (AWS)', 'All 3'],
            ['FHIR R4 client library', 'All 3'],
            ['HL7v2 ADT feed parser', 'Care Transitions, Referral'],
            ['AI document processing (fax/PDF)', 'All 3'],
            ['Payer integration layer', 'Prior Auth, Referral'],
            ['Patient SMS/comms (Twilio)', 'All 3'],
            ['Auth + RBAC + audit logging', 'All 3'],
        ],
        col_widths=[80, 110],
    )

    pdf.body_text(
        'Build the shared platform now and pivot the application layer based on '
        'what customer validation reveals.'
    )

    pdf.sub_title('Track 3: Go/No-Go Criteria (by Day 30)')

    pdf.add_table(
        ['Signal', 'Prior Auth', 'Care Trans.', 'Referral'],
        [
            ['"Shut up and take my money"', 'Go', 'Go', 'Go'],
            ['"We already have something"', 'No-go', 'No-go', 'No-go'],
            ['Paid pilot within 60 days', 'Yes', 'Unlikely', 'Maybe'],
            ['Regulatory urgency', 'Yes (2027)', 'Yes (TEAM)', 'No'],
            ['Solo/small team buildable', 'Yes', 'Stretch', 'Yes'],
        ],
        col_widths=[55, 45, 45, 45],
    )

    # Save
    output = 'Healthcare_Digital_Health_Full_Research.pdf'
    pdf.output(output)
    print(f'Saved: {output}')
    return output


if __name__ == '__main__':
    generate_pdf()
