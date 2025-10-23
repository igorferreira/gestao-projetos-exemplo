#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime

def add_page_break(doc):
    """Adiciona quebra de página"""
    doc.add_page_break()

def set_cell_background(cell, color):
    """Define cor de fundo de célula"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    cell._element.get_or_add_tcPr().append(shading_elm)

# Criar documento
doc = Document()

# Configurar margens
sections = doc.sections
for section in sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# ===== CAPA =====
title = doc.add_heading('GESTÃO DE PROJETOS', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.runs[0]
title_run.font.size = Pt(28)
title_run.font.color.rgb = RGBColor(54, 96, 146)

subtitle = doc.add_heading('NEXUS Solutions - Carlos Silveira', 1)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_run = subtitle.runs[0]
subtitle_run.font.size = Pt(18)
subtitle_run.font.color.rgb = RGBColor(89, 89, 89)

doc.add_paragraph()
doc.add_paragraph()

# Resumo executivo na capa
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run(f'Relatório Consolidado\n{datetime.now().strftime("%d/%m/%Y")}')
run.font.size = Pt(14)
run.font.italic = True

doc.add_page_break()

# ===== RESUMO EXECUTIVO =====
doc.add_heading('1. RESUMO EXECUTIVO', 1)

# Tabela de métricas
table = doc.add_table(rows=8, cols=2)
table.style = 'Light Grid Accent 1'

# Cabeçalho
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Métrica'
hdr_cells[1].text = 'Valor'
set_cell_background(hdr_cells[0], '366092')
set_cell_background(hdr_cells[1], '366092')
for cell in hdr_cells:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(11)

# Dados
metrics_data = [
    ('Total de Projetos', '5'),
    ('Projetos Concluídos', '2'),
    ('Projetos em Andamento', '1'),
    ('Projetos Aguardando Cliente', '2'),
    ('Total Recebido', 'R$ 6.000,00'),
    ('Total a Receber', 'R$ 9.000,00'),
    ('Valor Total dos Projetos', 'R$ 15.000,00'),
]

for i, (metric, value) in enumerate(metrics_data, 1):
    row = table.rows[i]
    row.cells[0].text = metric
    row.cells[1].text = value

    # Destacar linhas financeiras
    if 'R$' in value:
        for paragraph in row.cells[1].paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 128, 0)

doc.add_paragraph()

# Análise
doc.add_heading('Análise', 2)
doc.add_paragraph(
    '✅ Dois projetos foram concluídos e pagos, totalizando R$ 6.000,00 em receita confirmada.'
)
doc.add_paragraph(
    '🟡 Dois projetos estão tecnicamente prontos mas aguardam aprovação do cliente para prosseguir, '
    'representando R$ 6.000,00 em receita pendente de aprovação.'
)
doc.add_paragraph(
    '🟢 Um projeto está em andamento (Migração para Cloud AWS) com R$ 3.000,00 de valor estimado.'
)

doc.add_page_break()

# ===== DETALHAMENTO DOS PROJETOS =====
doc.add_heading('2. DETALHAMENTO DOS PROJETOS', 1)

# 2.1 Projetos Concluídos
doc.add_heading('2.1 Projetos Concluídos ✅', 2)

projetos_concluidos = [
    {
        'numero': '1',
        'nome': 'Portal de Onboarding de Clientes',
        'status': 'Concluído',
        'valor': 'R$ 3.000,00',
        'recebido': 'R$ 3.000,00',
        'obs': 'Desenvolvimento de portal web para cadastro e onboarding de novos clientes. Projeto finalizado e pagamento recebido integralmente em outubro/2025.'
    },
    {
        'numero': '3',
        'nome': 'Dashboard Analytics em Tempo Real',
        'status': 'Concluído',
        'valor': 'R$ 3.000,00',
        'recebido': 'R$ 3.000,00',
        'obs': 'Desenvolvimento de dashboard com integração ao Google Analytics para visualização de dados em tempo real. Projeto finalizado e pagamento recebido em outubro/2025.'
    },
]

for proj in projetos_concluidos:
    doc.add_heading(f"Projeto {proj['numero']}: {proj['nome']}", 3)

    table = doc.add_table(rows=4, cols=2)
    table.style = 'Light List Accent 1'

    table.rows[0].cells[0].text = 'Status'
    table.rows[0].cells[1].text = proj['status']
    table.rows[1].cells[0].text = 'Valor Total'
    table.rows[1].cells[1].text = proj['valor']
    table.rows[2].cells[0].text = 'Valor Recebido'
    table.rows[2].cells[1].text = proj['recebido']
    table.rows[3].cells[0].text = 'Observações'
    table.rows[3].cells[1].text = proj['obs']

    # Destacar célula de status
    set_cell_background(table.rows[0].cells[1], 'C6EFCE')

    doc.add_paragraph()

# 2.2 Projetos Aguardando Cliente
doc.add_heading('2.2 Projetos Aguardando Cliente 🟡', 2)

projetos_aguardando = [
    {
        'numero': '2',
        'nome': 'Integração Multi-CRM',
        'status': 'Aguardando aprovação para QAS',
        'valor': 'R$ 3.000,00',
        'a_receber': 'R$ 3.000,00',
        'obs': 'Projeto de integração entre Salesforce e HubSpot. Desenvolvimento concluído, aguardando aprovação do cliente para subida no ambiente QAS.',
        'acao': 'Solicitar aprovação do cliente para deploy em QAS'
    },
    {
        'numero': '5',
        'nome': 'Sistema de Notificações Push',
        'status': 'Aguardando resposta do cliente',
        'valor': 'R$ 3.000,00',
        'a_receber': 'R$ 3.000,00',
        'obs': 'Sistema de notificações em tempo real usando WebSockets e Redis. Código ajustado conforme solicitado e está pronto para uso.',
        'acao': 'Follow-up com cliente para obter validação/feedback'
    },
]

for proj in projetos_aguardando:
    doc.add_heading(f"Projeto {proj['numero']}: {proj['nome']}", 3)

    table = doc.add_table(rows=5, cols=2)
    table.style = 'Light List Accent 1'

    table.rows[0].cells[0].text = 'Status'
    table.rows[0].cells[1].text = proj['status']
    table.rows[1].cells[0].text = 'Valor Total'
    table.rows[1].cells[1].text = proj['valor']
    table.rows[2].cells[0].text = 'Valor a Receber'
    table.rows[2].cells[1].text = proj['a_receber']
    table.rows[3].cells[0].text = 'Observações'
    table.rows[3].cells[1].text = proj['obs']
    table.rows[4].cells[0].text = 'Ação Necessária'
    table.rows[4].cells[1].text = proj['acao']

    # Destacar célula de status
    set_cell_background(table.rows[0].cells[1], 'FFEB9C')

    # Destacar ação necessária
    for paragraph in table.rows[4].cells[1].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

    doc.add_paragraph()

# 2.3 Projetos em Andamento
doc.add_heading('2.3 Projetos em Andamento 🟢', 2)

doc.add_heading('Projeto 4: Migração para Cloud AWS', 3)

table = doc.add_table(rows=5, cols=2)
table.style = 'Light List Accent 1'

table.rows[0].cells[0].text = 'Status'
table.rows[0].cells[1].text = 'Em Andamento'
table.rows[1].cells[0].text = 'Valor Total'
table.rows[1].cells[1].text = 'R$ 3.000,00'
table.rows[2].cells[0].text = 'Valor a Receber'
table.rows[2].cells[1].text = 'R$ 3.000,00'
table.rows[3].cells[0].text = 'Observações'
table.rows[3].cells[1].text = 'Projeto de migração de infraestrutura para AWS. Pendente a migração de 3 serviços principais.'
table.rows[4].cells[0].text = 'Próximos Passos'
table.rows[4].cells[1].text = 'Planejar migração gradual e executar transferência dos 3 serviços para AWS'

# Destacar célula de status
set_cell_background(table.rows[0].cells[1], '9DC3E6')

doc.add_page_break()

# ===== SITUAÇÃO FINANCEIRA =====
doc.add_heading('3. SITUAÇÃO FINANCEIRA', 1)

doc.add_heading('3.1 Recebimentos Confirmados', 2)

p = doc.add_paragraph()
run = p.add_run('Total Recebido: R$ 6.000,00')
run.font.size = Pt(14)
run.font.bold = True
run.font.color.rgb = RGBColor(0, 128, 0)

table = doc.add_table(rows=3, cols=4)
table.style = 'Medium Grid 1 Accent 1'

# Cabeçalho
hdr_cells = table.rows[0].cells
headers = ['Projeto', 'Valor', 'Data Pagamento', 'Status']
for i, header in enumerate(headers):
    hdr_cells[i].text = header
    for paragraph in hdr_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

# Dados
recebimentos = [
    ('Liberação Cauda', 'R$ 3.000,00', 'Out/2025', '✅ Pago'),
    ('Auto Engaged Report', 'R$ 3.000,00', 'Out/2025', '✅ Pago'),
]

for i, (projeto, valor, data, status) in enumerate(recebimentos, 1):
    cells = table.rows[i].cells
    cells[0].text = projeto
    cells[1].text = valor
    cells[2].text = data
    cells[3].text = status

doc.add_paragraph()

doc.add_heading('3.2 Valores a Receber', 2)

p = doc.add_paragraph()
run = p.add_run('Total a Receber: R$ 9.000,00')
run.font.size = Pt(14)
run.font.bold = True
run.font.color.rgb = RGBColor(255, 140, 0)

table = doc.add_table(rows=4, cols=4)
table.style = 'Medium Grid 1 Accent 1'

# Cabeçalho
hdr_cells = table.rows[0].cells
headers = ['Projeto', 'Valor', 'Status do Projeto', 'Observação']
for i, header in enumerate(headers):
    hdr_cells[i].text = header
    for paragraph in hdr_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

# Dados
a_receber = [
    ('Jira-Redmine', 'R$ 3.000,00', '🟡 Aguardando', 'Aprovação QAS'),
    ('PTC Mongo Streaming', 'R$ 3.000,00', '🟡 Aguardando', 'Validação cliente'),
    ('Atualização Servidores', 'R$ 3.000,00', '🟢 Em andamento', '3 servidores'),
]

for i, (projeto, valor, status, obs) in enumerate(a_receber, 1):
    cells = table.rows[i].cells
    cells[0].text = projeto
    cells[1].text = valor
    cells[2].text = status
    cells[3].text = obs

doc.add_page_break()

# ===== PRÓXIMAS AÇÕES =====
doc.add_heading('4. PRÓXIMAS AÇÕES RECOMENDADAS', 1)

doc.add_heading('4.1 Ações Urgentes', 2)

p1 = doc.add_paragraph('Follow-up Jira-Redmine', style='List Bullet')
run = p1.add_run('\nSolicitar aprovação do cliente para subida em QAS. Projeto está tecnicamente pronto.')
run.font.size = Pt(10)

p2 = doc.add_paragraph('Follow-up PTC Mongo Streaming', style='List Bullet')
run = p2.add_run('\nEntrar em contato com cliente para obter resposta/validação. Código já foi ajustado e está pronto.')
run.font.size = Pt(10)

doc.add_heading('4.2 Ações Importantes', 2)

p3 = doc.add_paragraph('Atualização de Servidores', style='List Bullet')
run = p3.add_run('\nPlanejar janela de manutenção para atualização dos 3 servidores.')
run.font.size = Pt(10)

p4 = doc.add_paragraph('Preparar Cobrança', style='List Bullet')
run = p4.add_run('\nPreparar processo de cobrança para projetos que forem concluídos.')
run.font.size = Pt(10)

doc.add_heading('4.3 Gestão', 2)

doc.add_paragraph('Revisar prazos dos projetos em andamento', style='List Bullet')
doc.add_paragraph('Documentar lições aprendidas dos projetos concluídos', style='List Bullet')
doc.add_paragraph('Atualizar status dos projetos semanalmente', style='List Bullet')

doc.add_paragraph()
doc.add_paragraph()

# Rodapé
footer = doc.add_paragraph()
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer.add_run(f'\n_____\n\nDocumento gerado em {datetime.now().strftime("%d/%m/%Y às %H:%M")}\n')
run.font.size = Pt(9)
run.font.italic = True
run.font.color.rgb = RGBColor(128, 128, 128)

run2 = footer.add_run('Gestão de Projetos - NEXUS Solutions (Carlos Silveira)')
run2.font.size = Pt(9)
run2.font.italic = True
run2.font.color.rgb = RGBColor(128, 128, 128)

# Salvar documento
doc.save('Gestao-Projetos-NEXUS.docx')
print("✅ Documento DOCX criado com sucesso: Gestao-Projetos-NEXUS.docx")
