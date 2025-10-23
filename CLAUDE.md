# Gestão de Projetos - NEXUS Solutions (Carlos Silveira)

## Repository Purpose

This is a **project management and financial tracking system** for Carlos Silveira at NEXUS Solutions. It serves as a centralized hub for:

1. **Project Portfolio Management**: Tracks the status, timeline, and deliverables of active software/infrastructure projects
2. **Financial Control**: Maintains detailed records of project budgets, payments received, and amounts pending
3. **Client Engagement**: Manages project approvals, QAS deployments, and client communication status
4. **Documentation**: Stores project specifications, technical stacks, risks, and lessons learned

The repository is designed to provide visibility into project delivery status and revenue recognition across the organization.

---

## Repository Structure

```
gestao-projetos/
├── projetos/                          # Individual project files
│   ├── 01-portal-onboarding.md       # Completed: Client onboarding portal (R$ 3,000 - PAID)
│   ├── 02-integracao-multi-crm.md    # Awaiting client approval for QAS deployment
│   ├── 03-dashboard-analytics.md     # Completed: Real-time analytics (R$ 3,000 - PAID)
│   ├── 04-migracao-cloud-aws.md      # In progress: AWS cloud migration (3 services pending)
│   └── 05-sistema-notificacoes.md    # Waiting for client: Code ready, pending validation
│
├── templates/                         # Templates for creating new projects
│   └── projeto-template.md           # Standardized project documentation template
│
├── .claude/                           # Claude AI skill definitions and documentation
│   └── skills/                        # Specialized capabilities for document/data processing
│       ├── xlsx/                      # Excel/spreadsheet manipulation skills
│       ├── docx/                      # Word document creation and editing skills
│       ├── pdf-anthropic/             # PDF processing and form filling skills
│       ├── pptx/                      # PowerPoint creation and editing skills
│       └── excel-analysis/            # Advanced data analysis in Excel
│
├── README.md                          # Main repository documentation
├── RELATORIO-CONSOLIDADO.md          # Comprehensive consolidated status report
├── RESUMO-WHATSAPP.md                # Executive summary (WhatsApp-friendly format)
├── financeiro.md                      # Detailed financial tracking and payment history
├── .gitignore                         # Git exclusion rules
└── CLAUDE.md                          # This file - codebase architecture overview

```

---

## Project Portfolio Overview

### Active Projects (5 Total)

| Project | Status | Value | Progress |
|---------|--------|-------|----------|
| Portal de Onboarding de Clientes | ✅ Complete | R$ 3,000 | Paid in full |
| Dashboard Analytics em Tempo Real | ✅ Complete | R$ 3,000 | Paid in full |
| Integração Multi-CRM | 🟡 Awaiting Client | R$ 3,000 | Dev complete, waiting QAS approval |
| Sistema de Notificações Push | 🟡 Awaiting Client | R$ 3,000 | Code ready, awaiting validation |
| Migração para Cloud AWS | 🟢 In Progress | R$ 3,000 | 3 services pending migration |

**Financial Summary:**
- Received: R$ 6,000.00 (2 projects complete)
- Pending: R$ 9,000.00 (3 projects awaiting delivery)
- Total Value: R$ 15,000.00

---

## Key Concepts & Conventions

### Project Status Indicators

- 🟢 **Em Andamento** - Active project with ongoing work
- 🟡 **Aguardando Cliente** - Development complete, waiting for client action (approval, feedback, validation)
- ✅ **Concluído** - Project completed and delivered
- 🔴 **Bloqueado** - Project blocked with impediments
- 🔵 **Planejamento** - Project in planning phase

### Project File Structure

Each project file (`NN-project-name.md`) follows this standard template:

```markdown
# [Project Name]

**Status:** [Status indicator]
**Data de Início:** [Start date]
**Data de Conclusão:** [Completion date]
**Cliente/Área:** NEXUS Solutions

## Descrição
Brief project description

## Objetivos
- [x] Completed objective
- [ ] Pending objective

## Stack Técnica
Languages, frameworks, tools, infrastructure

## Cronograma
Phase-based timeline with status

## Tarefas
Checklist of work items

## Riscos e Impedimentos
Risk assessment with mitigation strategies

## Financeiro
| Descrição | Valor |
|-----------|-------|
| Valor Total do Projeto | R$ ... |
| Valor Recebido | R$ ... |
| Valor a Receber | R$ ... |

### Histórico de Pagamentos
Payment record with dates and amounts

## Recursos
Links to documentation and repositories

## Notas e Observações
Dated project notes and updates
```

### Financial Tracking Convention

- Base project value: **R$ 3,000.00**
- All payment records tracked by date with observations
- Three states for each project: Pagamento Integral, Pendente, Aguardando
- Values must align between individual project files, financeiro.md, and RELATORIO-CONSOLIDADO.md

---

## Document Purposes

### Core Documentation Files

1. **README.md** - Main entry point
   - Quick overview of active projects
   - Links to individual project documents
   - Instructions for creating new projects

2. **RELATORIO-CONSOLIDADO.md** - Executive-level reporting
   - Comprehensive financial summary
   - Project status breakdown
   - Critical issues and blockers
   - Recommended next actions with priority levels
   - Full project details with links

3. **RESUMO-WHATSAPP.md** - Communications summary
   - Compact WhatsApp-friendly format
   - Emoji-rich for quick scanning
   - Executive summary of all projects
   - Financial totals
   - Action items

4. **financeiro.md** - Financial detailed tracking
   - Payment history by project
   - Monthly breakdown
   - Consolidated financial metrics
   - Payment status for all projects

5. **CLAUDE.md** - This file
   - Architecture and structure documentation
   - Conventions and patterns
   - Skills and capabilities overview

---

## Claude AI Skills

The `.claude/skills/` directory contains specialized toolkits that extend Claude's capabilities for document and data processing:

### Available Skills

#### 1. **XLSX Skill** - Spreadsheet Operations
- Create new Excel workbooks with formulas and formatting
- Read and analyze spreadsheet data using pandas
- Modify existing spreadsheets while preserving formulas
- Data analysis and visualization
- Financial model creation with proper color coding and conventions
- Formula validation and error checking

**Key Requirements:**
- Zero formula errors in all deliverables
- Financial color coding: Blue (inputs), Black (formulas), Green (cross-sheet links), Red (external links), Yellow (critical assumptions)
- All calculations via formulas, not hardcoded values

#### 2. **DOCX Skill** - Word Document Operations
- Create professional Word documents from scratch (docx-js library)
- Edit existing documents while preserving formatting
- Track changes and add comments (redlining workflow)
- Text extraction and analysis
- Document structure preservation
- Handling of comments and metadata

**Key Workflows:**
- **Creating new:** Use docx-js with Document/Paragraph/TextRun components
- **Editing existing:** Use Document library for OOXML manipulation
- **Redlining:** Use markdown planning + tracked changes in XML

#### 3. **PDF Skill** - PDF Processing
- Extract text and tables from PDFs (pdfplumber)
- Create new PDFs from scratch (reportlab)
- Merge, split, and rotate PDF pages (pypdf)
- PDF form filling
- OCR for scanned documents (pytesseract)
- Watermarking and password protection

#### 4. **PPTX Skill** - PowerPoint Operations
- Create presentations with multiple slides
- Styling, formatting, and layouts
- HTML to PowerPoint conversion
- OOXML structure understanding for advanced features

#### 5. **Excel Analysis Skill** - Advanced Analytics
- Pandas-based data analysis
- Complex data transformations
- Statistical analysis and reporting

---

## Common Workflows & Commands

### Project Management

**Creating a New Project:**
1. Copy `templates/projeto-template.md` to `projetos/` directory
2. Rename file to `NN-project-name.md` (follow existing naming: 01, 02, 03...)
3. Fill in all sections using the template structure
4. Add link to README.md in "Projetos Ativos" section
5. Commit with git

**Updating Project Status:**
1. Edit the relevant project file in `projetos/`
2. Update status indicator (🟢, 🟡, ✅, etc.)
3. Update Cronograma table with latest phase status
4. Add dated note in "Notas e Observações" section
5. Update Tarefas checklist
6. Update financeiro.md if payment status changed
7. Commit changes

**Generating Reports:**
- RELATORIO-CONSOLIDADO.md: Manual consolidation of all project data
- RESUMO-WHATSAPP.md: Extract key metrics and format for quick communication
- financeiro.md: Update payment records and totals

### Git Workflow

Standard convention: Commit after each significant update with descriptive messages.

Example commits:
```
git commit -m "Update project 04 status: Server 1 completed"
git commit -m "Record payment received for Liberação Cauda project"
git commit -m "Update consolidated report with latest metrics"
```

---

## Data Consistency Requirements

**Critical:** Maintain consistency across all documents:

1. **Value Alignment**
   - Individual project files must match financeiro.md
   - financeiro.md must match RELATORIO-CONSOLIDADO.md
   - Sum of individual values = totals in reports

2. **Status Synchronization**
   - Project status in individual files must match README.md overview
   - Financial status must be consistent everywhere
   - Last update date should reflect latest change

3. **Payment Tracking**
   - "Valor Recebido" + "Valor a Receber" must equal "Valor Total"
   - Payment dates should appear in Histórico de Pagamentos with amounts
   - Payment status must be one of: ✅ Pago, 🟡 Aguardando, 🟢 Pendente

---

## Team & Contacts

**Organization:** Carlos Silveira (NEXUS Solutions)
**Repository Type:** Documentation-based project management
**Primary Use:** Project tracking, financial reporting, client communication

## Demonstration Purpose

This repository serves as a **demonstration project** showing how to effectively manage projects using **Claude Code CLI** with specialized AI skills. It showcases:

- Automated document generation (DOCX, XLSX, PDF, PPTX)
- Structured project tracking with Markdown
- Financial control and reporting
- Integration with AI-powered workflow automation

For installation instructions on the AI skills used in this project, see [SKILLS.md](./SKILLS.md).

---

## File Management Notes

**Important Files to Preserve:**
- All project files in `projetos/` directory
- Template file `projeto-template.md`
- Main reporting files: README.md, RELATORIO-CONSOLIDADO.md, financeiro.md

**Excluded from Git:**
- Temporary files (*.tmp, *.bak, *~)
- IDE configuration (.vscode/, .idea/)
- Sensitive files (credentials, .env, secrets)
- Logs (*.log)
- macOS system files (.DS_Store)

---

## Recent Activity

**Last Update:** 21/10/2025

- 2 projects completed and paid (R$ 6,000.00)
- 2 projects awaiting client decisions (R$ 6,000.00)
- 1 project in active development (R$ 3,000.00)
- Critical blockers: Multi-CRM QAS approval, Push Notifications validation

---

## Key Patterns & Best Practices

1. **Date Format**: Use Portuguese format DD/MM/AAAA (e.g., 21/10/2025)
2. **Currency Format**: Always use R$ prefix with comma decimals: R$ 3.000,00
3. **Status Updates**: Add dated notes to "Notas e Observações" section
4. **Tables**: Use Markdown table format for consistency
5. **Task Tracking**: Use `- [ ]` for incomplete and `- [x]` for complete items
6. **Links**: Use relative paths for internal links within repository
7. **Priority**: Document risks, impediments, and next actions clearly
8. **Escalation**: Include contact information for responsible parties and decision makers

---

## Integration Points

This project management system integrates with:

- **Salesforce/HubSpot**: Project #02 manages integration between these CRM systems
- **Google Analytics**: Project #03 handles real-time analytics dashboard
- **Redis/WebSockets**: Project #05 involves push notification system
- **AWS Cloud**: Project #04 manages cloud migration and infrastructure

---

**Repository Last Reviewed:** 21/10/2025
**Next Review Date:** As needed based on project updates
