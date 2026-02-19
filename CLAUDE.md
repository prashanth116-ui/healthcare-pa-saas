# Healthcare PA SaaS - Project Instructions

## Project Overview
Research and development project for a **Prior Authorization (PA) automation SaaS** targeting **medical/surgical PA for small-to-mid specialty practices** (5-50 physicians). This is the identified gap in the PA software market.

## Current Phase: Research & Validation (Feb 2026)

### What's Been Done
1. **Pain Point Analysis** - Identified 3 healthcare digital health opportunities: Prior Auth Automation, Care Transitions, Specialist Referral Management. Prior Auth scored highest.
2. **Competitive Landscape** - Profiled 17 companies across the PA automation ecosystem (see `research/pdfs/PA_Competitive_Scan_Feb2026.pdf`)
3. **Medical/Surgical PA Gap Analysis** - Documented why medical PA is fundamentally harder than medication PA, quantified the gap (35% electronic adoption, $10.97/manual txn, 83% appeal success but 10% appeal rate)
4. **User Complaints Research** - Compiled real user reviews from Capterra, PissedConsumer, AMA surveys, MGMA data, FixPriorAuth.org
5. **Financial Models** - Built projections for all 3 opportunities (Prior Auth Y3 ARR $62.2M)
6. **Interview Scripts** - 21 questions each for 3 opportunity areas
7. **Technical Architecture** - High-level system design for a healthcare SaaS platform

### The Opportunity (Key Finding)
**No AI-native, self-service software product exists for small-to-mid specialty practices that automates medical/surgical prior authorization.**

Target specialties: Orthopedics, Cardiology, Pain Management, Gastroenterology, Neurology, Urology

Key numbers:
- PA software market: $2.5-2.8B today, $5.8-8.2B by 2033
- Only 35% of medical PAs are electronic (vs 80% pharmacy)
- $10.97/manual txn vs $0.05 electronic (200x gap)
- 39 PAs/physician/week, 13 hours/week (AMA 2024)
- 83% appeal success rate, only 10% appealed ($148K-$370K lost/practice/year)
- CMS-0057-F mandates FHIR PA APIs by Jan 2027

### Competitor Reference (Quick Look)
| Company | Focus | Funding | Why Not a Threat |
|---------|-------|---------|-----------------|
| Tandem | Medication PA only | $137M, $1B val | No medical/surgical PA |
| CoverMyMeds | Medication ePA | McKesson | No medical PA, degrading quality |
| Cohere Health | Full UM (payer-side) | $200M | Payers buy it, not providers |
| Rhyme | Full PA network | $57M | Enterprise only (91 large systems) |
| Humata Health | Medical PA | $25M | Enterprise only (225+ hospitals) |
| Silna Health | PA + eligibility | $27M | Therapy/behavioral focus, not surgical |
| Infinitus | PA phone calls | $103M | Follow-up calls only, not submission |
| Waystar | Full RCM + PA | $1.1B rev | Enterprise pricing, PA is one module |
| Infinx | Medical PA | Private | Hybrid human+AI (BPO, not software) |

### Next Steps (Validation Phase)
- [ ] Customer discovery interviews (use scripts in `research/healthcare_interview_scripts.md`)
- [ ] Validate with 5-10 specialty practice managers/billing staff
- [ ] Define MVP scope (which specialty first, which payers first)
- [ ] Prototype payer rules engine for top 5 payers
- [ ] Map CMS-0057-F FHIR API requirements for MVP
- [ ] Build landing page for demand testing

## Project Structure
```
healthcare-pa-saas/
  CLAUDE.md                    # This file - project context
  research/
    healthcare_research_complete.md   # Full research compilation (783 lines)
    healthcare_interview_scripts.md   # Interview questions for all 3 opportunities
    raw/                              # Raw text extracts from conversation transcripts
      healthcare_financial_full.txt   # Interview scripts (28K chars)
      healthcare_care_transitions.txt # Care transitions research (21K chars)
      healthcare_*.txt                # Various extracted blocks
    pdfs/
      PA_Competitive_Scan_Feb2026.pdf         # 16-page competitive scan (latest)
      Healthcare_Digital_Health_Full_Research.pdf  # 20-page full research
      Healthcare_SaaS_Technical_Architecture.pdf  # Technical architecture
      Jira_Healthcare_Payer_Setup_Guide.pdf       # Jira setup reference
  scripts/
    generate_competitive_scan_pdf.py    # Generates competitive scan PDF
    generate_healthcare_full_pdf.py     # Generates full research PDF
    generate_healthcare_arch_pdf.py     # Generates tech architecture PDF
```

## Key Commands
```bash
# Regenerate PDFs (requires fpdf: pip install fpdf2)
python scripts/generate_competitive_scan_pdf.py
python scripts/generate_healthcare_full_pdf.py
python scripts/generate_healthcare_arch_pdf.py
```

## Research Sources
- AMA 2024 Prior Authorization Physician Survey
- CAQH 2024 Index Report
- MGMA - Prior Authorization Landscape 2025
- KFF - Medicare Advantage PA Determinations
- CMS-0057-F Interoperability Rule
- Capterra, PissedConsumer, FixPriorAuth.org reviews
- Bloomberg, Fierce Healthcare, BusinessWire (funding data)
