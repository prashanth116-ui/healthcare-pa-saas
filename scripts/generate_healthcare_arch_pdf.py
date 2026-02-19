"""Generate Healthcare SaaS Platform - Technical Architecture PDF."""
from fpdf import FPDF


class ArchPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, 'Healthcare SaaS Platform - Technical Architecture', align='R')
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

    def add_table(self, headers, data, col_widths=None, highlight_rows=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)

        self.set_font('Helvetica', 'B', 9)
        self.set_fill_color(21, 101, 192)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 7, h, border=1, fill=True, align='C')
        self.ln()

        self.set_font('Helvetica', '', 8)
        for row_idx, row in enumerate(data):
            if highlight_rows and row_idx in highlight_rows:
                self.set_font('Helvetica', 'B', 8)
                self.set_fill_color(200, 230, 201)
            else:
                self.set_font('Helvetica', '', 8)
                self.set_fill_color(255, 255, 255) if row_idx % 2 == 0 else self.set_fill_color(245, 245, 245)
            self.set_text_color(30, 30, 30)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6, str(cell), border=1, fill=True, align='C')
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


def generate_pdf():
    pdf = ArchPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # ==================== PAGE 1: Title ====================
    pdf.add_page()

    pdf.set_font('Helvetica', 'B', 26)
    pdf.set_text_color(21, 101, 192)
    pdf.ln(20)
    pdf.cell(0, 15, 'Healthcare SaaS Platform', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font('Helvetica', '', 16)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, 'Shared Technical Architecture', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)
    pdf.set_font('Helvetica', 'I', 11)
    pdf.cell(0, 8, 'February 2026', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)

    pdf.set_draw_color(21, 101, 192)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(10)

    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(50, 50, 50)
    pdf.body_text(
        'A shared platform architecture supporting three healthcare digital health products:\n'
        '1. Prior Authorization Automation\n'
        '2. Specialist Referral Management\n'
        '3. Care Transitions / Hospital Discharge Planning'
    )
    pdf.ln(5)

    pdf.sub_title('Target Market')
    pdf.bullet('Specialty clinics (5-20 physicians)', 'Prior Auth: ')
    pdf.bullet('Multi-specialty groups and health systems', 'Referral Mgmt: ')
    pdf.bullet('Hospitals and post-acute care facilities', 'Care Transitions: ')

    # ==================== TECH STACK ====================
    pdf.add_page()
    pdf.section_title('1. Tech Stack')

    pdf.add_table(
        ['Layer', 'Choice', 'Why'],
        [
            ['Backend', 'Python / FastAPI', 'Async-first, FHIR/HL7 libs'],
            ['Frontend', 'React + TypeScript', 'Component ecosystem, hiring pool'],
            ['Database', 'PostgreSQL 16', 'JSONB for FHIR, RLS multi-tenant'],
            ['Cache/Queue', 'Redis + Celery', 'Background jobs, status polling'],
            ['Auth', 'Auth0 / Clerk', 'HIPAA BAA, SSO built-in'],
            ['Infra', 'AWS (ECS Fargate)', 'HIPAA-eligible, serverless'],
            ['IaC', 'Terraform', 'Repeatable, auditable infra'],
            ['CI/CD', 'GitHub Actions', 'Free for private repos'],
        ],
        col_widths=[30, 50, 110],
    )

    pdf.body_text(
        'All three products share the same backend framework, database, auth layer, and '
        'infrastructure. Product-specific logic lives in separate app directories while '
        'shared modules (FHIR, HL7, audit logging, tenancy) are in a core package.'
    )

    # ==================== MONOREPO STRUCTURE ====================
    pdf.section_title('2. Monorepo Structure')

    pdf.code_block(
        'healthsaas/\n'
        '  apps/\n'
        '    prior-auth/           # PA automation app\n'
        '      api/                # FastAPI routes\n'
        '      workers/            # Celery tasks (payer submission, polling)\n'
        '      frontend/           # React SPA\n'
        '    specialist-referral/  # Referral management app\n'
        '      api/\n'
        '      workers/\n'
        '      frontend/\n'
        '    care-transitions/     # Discharge planning app\n'
        '      api/\n'
        '      workers/\n'
        '      frontend/\n'
        '  packages/\n'
        '    core/                 # Shared Python library\n'
        '      auth/              # JWT validation, RBAC\n'
        '      fhir/              # FHIR R4 resource builders\n'
        '      hl7/               # HL7v2 message parser/builder\n'
        '      edi/               # X12 278/275 transaction builder\n'
        '      notifications/     # Email, SMS, in-app alerts\n'
        '      audit/             # HIPAA audit logging\n'
        '      tenancy/           # Multi-tenant middleware\n'
        '      integrations/      # EHR adapter interface\n'
        '    ui/                   # Shared React component library\n'
        '      components/        # Buttons, forms, tables, modals\n'
        '      layouts/           # Dashboard, settings, sidebar\n'
        '      hooks/             # useAuth, useTenant, useFHIR\n'
        '  infra/\n'
        '    terraform/            # AWS infrastructure\n'
        '      modules/           # vpc, ecs, rds, s3\n'
        '      environments/      # dev, staging, prod\n'
        '    docker/\n'
        '      Dockerfile.api\n'
        '      Dockerfile.worker\n'
        '  tests/\n'
        '    integration/\n'
        '    e2e/\n'
        '  .github/workflows/     # CI/CD pipelines'
    )

    # ==================== SHARED CORE MODULES ====================
    pdf.add_page()
    pdf.section_title('3. Shared Core Modules')

    pdf.sub_title('3.1 Multi-Tenant Middleware')
    pdf.body_text(
        'Every request is scoped to a tenant. The middleware extracts tenant_id from the '
        'JWT or X-Tenant-ID header, then sets a PostgreSQL session variable for Row-Level '
        'Security (RLS). This ensures tenants can never see each other\'s data.'
    )
    pdf.code_block(
        'class TenantMiddleware:\n'
        '    async def __call__(self, request, call_next):\n'
        '        tenant_id = request.headers.get("X-Tenant-ID")\n'
        '        if not tenant_id:\n'
        '            tenant_id = extract_tenant_from_jwt(request)\n'
        '        request.state.tenant_id = tenant_id\n'
        '        # Set PostgreSQL RLS variable\n'
        '        await session.execute(\n'
        '            f"SET app.tenant_id = \'{tenant_id}\'"\n'
        '        )\n'
        '        return await call_next(request)'
    )

    pdf.sub_title('3.2 HIPAA Audit Logger')
    pdf.body_text(
        'Every access to PHI is logged with actor, timestamp, IP address, and what changed. '
        'Logs are immutable (append-only table) and retained for 7 years per HIPAA requirements.'
    )
    pdf.code_block(
        'class AuditLogger:\n'
        '    async def log(self, event_type, resource_type,\n'
        '                  resource_id, actor_id, details):\n'
        '        entry = AuditLog(\n'
        '            event_type=event_type,       # "access","modify","export"\n'
        '            resource_type=resource_type,  # "patient","auth_request"\n'
        '            resource_id=resource_id,\n'
        '            actor_id=actor_id,\n'
        '            ip_address=self.request.client.host,\n'
        '            details=details,              # JSONB: what changed\n'
        '            timestamp=datetime.utcnow()\n'
        '        )'
    )

    pdf.sub_title('3.3 FHIR Resource Builder')
    pdf.body_text(
        'Standardized FHIR R4 resource construction for interoperability with EHR systems. '
        'Used by all three products for patient records, service requests, and care plans.'
    )
    pdf.code_block(
        'def build_referral_request(patient, referral):\n'
        '    return ServiceRequest(\n'
        '        status="active",\n'
        '        intent="order",\n'
        '        subject={"reference": f"Patient/{patient[\'id\']}"},\n'
        '        requester={"reference":\n'
        '            f"Practitioner/{referral[\'referring_provider\']}"},\n'
        '        performer=[{"reference":\n'
        '            f"Practitioner/{referral[\'specialist_id\']}"}],\n'
        '        reasonCode=[{"coding": [{\n'
        '            "system": "http://snomed.info/sct",\n'
        '            "code": referral["diagnosis_code"]\n'
        '        }]}],\n'
        '    )'
    )

    pdf.sub_title('3.4 X12 278 Prior Auth Transaction')
    pdf.body_text(
        'Generates X12 278 EDI transactions for electronic prior authorization submission. '
        'Handles ISA/GS envelope, patient/provider segments, and service line details.'
    )

    pdf.sub_title('3.5 EHR Integration Adapter')
    pdf.body_text(
        'Abstract adapter interface with concrete implementations for each EHR vendor '
        '(Epic, Cerner, Athena). Provides patient lookup, order creation, and schedule access.'
    )
    pdf.code_block(
        'class EHRAdapter(ABC):\n'
        '    async def get_patient(self, patient_id) -> dict\n'
        '    async def search_patients(self, query) -> list\n'
        '    async def create_order(self, order) -> str\n'
        '    async def get_schedule(self, provider_id, date) -> list\n'
        '\n'
        '# Concrete implementations:\n'
        '# EpicAdapter    - Epic FHIR R4 API\n'
        '# CernerAdapter  - Cerner Millennium FHIR\n'
        '# AthenaAdapter  - Athenahealth REST API'
    )

    # ==================== DATA MODEL ====================
    pdf.add_page()
    pdf.section_title('4. Data Model')

    pdf.sub_title('Core Tables (Shared)')
    pdf.add_table(
        ['Table', 'Key Fields', 'Purpose'],
        [
            ['tenants', 'id, name, subscription_tier, settings', 'Organization/clinic'],
            ['users', 'id, tenant_id, email, role, auth0_sub', 'Staff accounts'],
            ['patients', 'id, tenant_id, mrn, fhir_resource', 'Patient records (FHIR)'],
            ['audit_logs', 'event_type, resource, actor, ip, timestamp', 'HIPAA audit trail'],
        ],
        col_widths=[30, 90, 70],
    )

    pdf.sub_title('Prior Auth Tables')
    pdf.add_table(
        ['Table', 'Key Fields', 'Purpose'],
        [
            ['auth_requests', 'patient_id, payer_id, service_code, status', 'PA submissions'],
            ['payer_rules', 'payer_id, service_code, requirements', 'Payer-specific rules'],
            ['auth_documents', 'auth_request_id, doc_type, file_path', 'Clinical attachments'],
        ],
        col_widths=[35, 90, 65],
    )

    pdf.sub_title('Specialist Referral Tables')
    pdf.add_table(
        ['Table', 'Key Fields', 'Purpose'],
        [
            ['referrals', 'patient_id, referring_provider, specialist, status', 'Referral tracking'],
            ['specialists', 'name, specialty, npi, fax, accepts_new', 'Specialist directory'],
            ['referral_docs', 'referral_id, doc_type, fhir_resource', 'Clinical notes/results'],
        ],
        col_widths=[35, 90, 65],
    )

    pdf.sub_title('Care Transitions Tables')
    pdf.add_table(
        ['Table', 'Key Fields', 'Purpose'],
        [
            ['discharge_tasks', 'patient_id, task_type, status, assigned_to', 'Checklist items'],
            ['care_plans', 'patient_id, medications, follow_ups, education', 'Discharge plan'],
            ['handoff_events', 'patient_id, from_facility, to_provider, status', 'Care handoff log'],
        ],
        col_widths=[35, 90, 65],
    )

    # ==================== INFRASTRUCTURE ====================
    pdf.section_title('5. Infrastructure Blueprint')

    pdf.body_text('All services run on AWS in a HIPAA-eligible configuration:')

    pdf.code_block(
        '                    AWS (us-east-1)\n'
        '  +--------------------------------------------------+\n'
        '  |  CloudFront       ALB              Route 53       |\n'
        '  |  (React SPA)      (API routing)    (DNS)          |\n'
        '  |       |                |                           |\n'
        '  |  S3 (static)     ECS Fargate                      |\n'
        '  |                   +----------+    +-----------+   |\n'
        '  |                   | API pods |    | RDS PG 16 |   |\n'
        '  |                   +----------+    | (Multi-AZ)|   |\n'
        '  |                   +----------+    +-----------+   |\n'
        '  |                   | Workers  |                    |\n'
        '  |                   +----------+    +-----------+   |\n'
        '  |                                   | ElastiCache|  |\n'
        '  |  KMS (encrypt)   CloudWatch       | (Redis)    |  |\n'
        '  |                  (logs/alerts)     +-----------+   |\n'
        '  |                                   SES (email)     |\n'
        '  +--------------------------------------------------+'
    )

    pdf.add_table(
        ['Component', 'Service', 'Config'],
        [
            ['Compute', 'ECS Fargate', '2 vCPU / 4GB per task, auto-scale 2-10'],
            ['Database', 'RDS PostgreSQL 16', 'db.r6g.large, Multi-AZ, encrypted'],
            ['Cache', 'ElastiCache Redis', 'cache.r6g.large, cluster mode'],
            ['CDN', 'CloudFront', 'React SPA + static assets'],
            ['Storage', 'S3', 'Clinical docs, SSE-KMS encrypted'],
            ['DNS', 'Route 53', 'Custom domains per product'],
            ['Email', 'SES', 'Transactional emails + notifications'],
            ['Monitoring', 'CloudWatch', 'Logs, metrics, alarms, dashboards'],
            ['Encryption', 'KMS', 'Customer-managed keys, auto-rotate'],
        ],
        col_widths=[30, 50, 110],
    )

    # ==================== SECURITY ====================
    pdf.add_page()
    pdf.section_title('6. Security & HIPAA Compliance')

    pdf.add_table(
        ['Requirement', 'Implementation'],
        [
            ['Encryption at rest', 'AWS KMS for RDS, S3 SSE-KMS'],
            ['Encryption in transit', 'TLS 1.2+ everywhere, HTTPS only'],
            ['Access control', 'RBAC via Auth0, PostgreSQL RLS per tenant'],
            ['Audit logging', 'Every PHI access logged: actor, timestamp, IP'],
            ['BAA coverage', 'AWS BAA, Auth0 BAA, all 3rd-party BAAs'],
            ['Backup', 'RDS automated backups, 35-day retention'],
            ['Session mgmt', 'JWT: 15-min access token, 7-day refresh'],
            ['Vuln scanning', 'Dependabot + Snyk in CI pipeline'],
            ['Pen testing', 'Annual 3rd-party penetration test'],
            ['Breach response', 'CloudWatch alarm -> PagerDuty -> 60-min SLA'],
            ['Data retention', 'Audit logs: 7 years, PHI: configurable per tenant'],
            ['Access review', 'Quarterly access reviews, automated deprovisioning'],
        ],
        col_widths=[45, 145],
    )

    pdf.sub_title('Authentication Flow')
    pdf.code_block(
        '1. User logs in via Auth0 (SSO / email+password)\n'
        '2. Auth0 returns JWT with tenant_id + role claims\n'
        '3. API validates JWT, extracts tenant context\n'
        '4. PostgreSQL RLS enforces tenant isolation at DB level\n'
        '5. All PHI access logged to audit_logs table\n'
        '6. Access token expires in 15 min, refresh in 7 days'
    )

    pdf.sub_title('Role-Based Access Control')
    pdf.add_table(
        ['Role', 'Permissions', 'Example User'],
        [
            ['admin', 'Full access, user management, settings', 'Practice manager'],
            ['provider', 'Patient records, create orders, view reports', 'Physician, NP'],
            ['staff', 'Patient lookup, submit PAs, schedule referrals', 'Medical assistant'],
            ['readonly', 'View dashboards and reports only', 'Billing analyst'],
        ],
        col_widths=[30, 95, 65],
    )

    # ==================== PHASE 1 BUILD PLAN ====================
    pdf.section_title('7. Phase 1 Build Plan (4 Weeks)')

    pdf.add_table(
        ['Week', 'Focus', 'Deliverables'],
        [
            ['1', 'Foundation', 'Monorepo, Docker, Terraform dev, DB schema, auth flow'],
            ['2', 'Core APIs', 'Patient CRUD, tenant mgmt, FHIR builder, audit logger'],
            ['3', 'First Product', 'PA form, submission workflow, rules engine, dashboard'],
            ['4', 'Integration', 'Epic sandbox, E2E tests, staging deploy, demo-ready'],
        ],
        col_widths=[15, 35, 140],
    )

    pdf.sub_title('Week 1 Detail: Foundation')
    pdf.bullet('Initialize monorepo (pnpm + uv workspaces)')
    pdf.bullet('Set up Docker Compose for local dev (API + PG + Redis)')
    pdf.bullet('Create Terraform modules for VPC, ECS, RDS, S3')
    pdf.bullet('Design and migrate core DB schema (tenants, users, patients, audit_logs)')
    pdf.bullet('Integrate Auth0: login flow, JWT validation, tenant extraction')
    pdf.bullet('Set up GitHub Actions CI: lint, type-check, test')

    pdf.sub_title('Week 2 Detail: Core APIs')
    pdf.bullet('Patient CRUD with FHIR R4 resource storage')
    pdf.bullet('Tenant management (create, settings, subscription tier)')
    pdf.bullet('HIPAA audit logger middleware (auto-log all PHI access)')
    pdf.bullet('Notification service (email via SES, in-app via WebSocket)')
    pdf.bullet('Shared React UI components (forms, tables, modals, sidebar)')

    pdf.sub_title('Week 3 Detail: Prior Auth MVP')
    pdf.bullet('PA request form with payer-specific field requirements')
    pdf.bullet('Document upload (clinical notes, labs, imaging)')
    pdf.bullet('X12 278 EDI submission to payer clearinghouse')
    pdf.bullet('Status polling worker (check payer response every 15 min)')
    pdf.bullet('Dashboard: pending, approved, denied, expiring PAs')

    pdf.sub_title('Week 4 Detail: Integration & Testing')
    pdf.bullet('Epic FHIR R4 sandbox integration (patient lookup, order sync)')
    pdf.bullet('End-to-end test suite (Playwright)')
    pdf.bullet('Deploy to AWS staging environment')
    pdf.bullet('Demo walkthrough: create PA -> submit -> auto-approve in sandbox')
    pdf.bullet('Security review: penetration test against staging')

    # ==================== COST ESTIMATE ====================
    pdf.add_page()
    pdf.section_title('8. Monthly Infrastructure Cost')

    pdf.add_table(
        ['Service', 'Config', 'Est. Monthly'],
        [
            ['ECS Fargate', '2 tasks x 2vCPU/4GB', '$140'],
            ['RDS PostgreSQL', 'db.r6g.large, Multi-AZ', '$350'],
            ['ElastiCache', 'cache.r6g.large', '$190'],
            ['S3 + CloudFront', '50GB storage + CDN', '$15'],
            ['Route 53', '3 hosted zones', '$3'],
            ['SES', '10k emails/mo', '$1'],
            ['CloudWatch', 'Logs + metrics', '$30'],
            ['KMS', '3 keys + requests', '$5'],
            ['Auth0', 'Essentials plan', '$240'],
            ['Total', '', '$974/mo'],
        ],
        col_widths=[45, 80, 65],
        highlight_rows=[9],
    )

    pdf.body_text(
        'Estimated cost for a production environment supporting up to ~50 clinics. '
        'Scales linearly with Fargate task count as user load grows. Dev/staging '
        'environments run at ~$200/mo with smaller instances.'
    )

    # ==================== NEXT STEPS ====================
    pdf.section_title('9. Next Steps')

    pdf.bullet('Validate with 3-5 target customers (use interview scripts)')
    pdf.bullet('Set up monorepo and local dev environment (Week 1)')
    pdf.bullet('Build Prior Auth MVP first (highest revenue per customer)')
    pdf.bullet('Apply for Epic App Orchard developer program')
    pdf.bullet('Engage HIPAA compliance consultant for BAA review')
    pdf.bullet('Target first paying pilot customer by Week 8')

    # Save
    output = 'Healthcare_SaaS_Technical_Architecture.pdf'
    pdf.output(output)
    print(f'Saved: {output}')
    return output


if __name__ == '__main__':
    generate_pdf()
