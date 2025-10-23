#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime

# Criar workbook
wb = Workbook()

# Aba 1: Resumo Executivo
ws_resumo = wb.active
ws_resumo.title = "Resumo Executivo"

# Configurar estilos
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
currency_format = 'R$ #,##0.00'
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Título
ws_resumo['A1'] = "GESTÃO DE PROJETOS - NEXUS SOLUTIONS (CARLOS SILVEIRA)"
ws_resumo['A1'].font = Font(bold=True, size=16, color="366092")
ws_resumo.merge_cells('A1:F1')

# Data de atualização
ws_resumo['A2'] = f"Atualizado em: {datetime.now().strftime('%d/%m/%Y')}"
ws_resumo['A2'].font = Font(italic=True, size=10)
ws_resumo.merge_cells('A2:F2')

# Resumo geral
ws_resumo['A4'] = "RESUMO GERAL"
ws_resumo['A4'].font = Font(bold=True, size=14)

ws_resumo['A5'] = "Métrica"
ws_resumo['B5'] = "Valor"
ws_resumo['A5'].fill = header_fill
ws_resumo['B5'].fill = header_fill
ws_resumo['A5'].font = header_font
ws_resumo['B5'].font = header_font

metrics = [
    ("Total de Projetos", 5),
    ("Projetos Concluídos", 2),
    ("Projetos em Andamento", 1),
    ("Projetos Aguardando Cliente", 2),
    ("Total Recebido", "R$ 6.000,00"),
    ("Total a Receber", "R$ 9.000,00"),
    ("Valor Total dos Projetos", "R$ 15.000,00"),
]

row = 6
for metric, value in metrics:
    ws_resumo[f'A{row}'] = metric
    ws_resumo[f'B{row}'] = value
    ws_resumo[f'A{row}'].border = border
    ws_resumo[f'B{row}'].border = border
    if isinstance(value, str) and value.startswith("R$"):
        ws_resumo[f'B{row}'].font = Font(bold=True)
    row += 1

# Ajustar largura das colunas
ws_resumo.column_dimensions['A'].width = 35
ws_resumo.column_dimensions['B'].width = 20

# Aba 2: Projetos Detalhados
ws_projetos = wb.create_sheet("Projetos Detalhados")

# Cabeçalhos
headers = ["#", "Projeto", "Status", "Categoria", "Valor Total", "Recebido", "A Receber", "Observações"]
for col, header in enumerate(headers, 1):
    cell = ws_projetos.cell(row=1, column=col)
    cell.value = header
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = border

# Dados dos projetos
projetos_data = [
    (1, "Portal de Onboarding de Clientes", "✅ Concluído", "Concluído", 3000.00, 3000.00, 0.00, "Portal web concluído e pago"),
    (2, "Integração Multi-CRM", "🟡 Aguardando Cliente", "Aguardando", 3000.00, 0.00, 3000.00, "Aguardando aprovação para QAS"),
    (3, "Dashboard Analytics em Tempo Real", "✅ Concluído", "Concluído", 3000.00, 3000.00, 0.00, "Integração Google Analytics concluída"),
    (4, "Migração para Cloud AWS", "🟢 Em Andamento", "Em Andamento", 3000.00, 0.00, 3000.00, "3 serviços pendentes de migração"),
    (5, "Sistema de Notificações Push", "🟡 Aguardando Cliente", "Aguardando", 3000.00, 0.00, 3000.00, "Código WebSocket pronto, aguardando"),
]

# Cores por status
status_colors = {
    "Concluído": "C6EFCE",      # Verde claro
    "Aguardando": "FFEB9C",     # Amarelo claro
    "Em Andamento": "9DC3E6",   # Azul claro
}

row = 2
for projeto in projetos_data:
    for col, value in enumerate(projeto, 1):
        cell = ws_projetos.cell(row=row, column=col)
        cell.value = value
        cell.border = border
        cell.alignment = Alignment(vertical='center', wrap_text=True)

        # Formatar valores monetários
        if col in [5, 6, 7]:  # Colunas de valores
            cell.number_format = currency_format
            cell.alignment = Alignment(horizontal='right', vertical='center')

        # Colorir baseado na categoria
        categoria = projeto[3]
        if categoria in status_colors:
            cell.fill = PatternFill(start_color=status_colors[categoria],
                                   end_color=status_colors[categoria],
                                   fill_type="solid")
    row += 1

# Linha de totais
total_row = row
ws_projetos[f'A{total_row}'] = "TOTAL"
ws_projetos[f'A{total_row}'].font = Font(bold=True, size=12)
ws_projetos[f'A{total_row}'].fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
ws_projetos.merge_cells(f'A{total_row}:D{total_row}')

ws_projetos[f'E{total_row}'] = 15000.00
ws_projetos[f'F{total_row}'] = 6000.00
ws_projetos[f'G{total_row}'] = 9000.00

for col in ['E', 'F', 'G']:
    cell = ws_projetos[f'{col}{total_row}']
    cell.number_format = currency_format
    cell.font = Font(bold=True, size=12)
    cell.fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
    cell.border = border
    cell.alignment = Alignment(horizontal='right', vertical='center')

# Ajustar largura das colunas
ws_projetos.column_dimensions['A'].width = 5
ws_projetos.column_dimensions['B'].width = 35
ws_projetos.column_dimensions['C'].width = 25
ws_projetos.column_dimensions['D'].width = 15
ws_projetos.column_dimensions['E'].width = 15
ws_projetos.column_dimensions['F'].width = 15
ws_projetos.column_dimensions['G'].width = 15
ws_projetos.column_dimensions['H'].width = 40

# Ajustar altura das linhas
for row in range(2, total_row + 1):
    ws_projetos.row_dimensions[row].height = 30

# Aba 3: Financeiro por Mês
ws_financeiro = wb.create_sheet("Financeiro Outubro 2025")

# Cabeçalhos
headers_fin = ["Projeto", "Valor Total", "Status Pagamento", "Data Pagamento", "Observações"]
for col, header in enumerate(headers_fin, 1):
    cell = ws_financeiro.cell(row=1, column=col)
    cell.value = header
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = border

# Dados financeiros
financeiro_data = [
    ("Portal de Onboarding", 3000.00, "✅ Pago", "Out/2025", "Portal web concluído"),
    ("Dashboard Analytics", 3000.00, "✅ Pago", "Out/2025", "Integração Google Analytics"),
    ("Integração Multi-CRM", 3000.00, "⏳ Pendente", "-", "Aguardando aprovação QAS"),
    ("Sistema Notificações", 3000.00, "⏳ Pendente", "-", "WebSocket pronto"),
    ("Migração Cloud AWS", 3000.00, "⏳ Pendente", "-", "3 serviços"),
]

row = 2
for item in financeiro_data:
    for col, value in enumerate(item, 1):
        cell = ws_financeiro.cell(row=row, column=col)
        cell.value = value
        cell.border = border
        cell.alignment = Alignment(vertical='center', wrap_text=True)

        # Formatar valores monetários
        if col == 2:
            cell.number_format = currency_format
            cell.alignment = Alignment(horizontal='right', vertical='center')

        # Colorir por status de pagamento
        if "Pago" in str(item[2]):
            cell.fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
        elif "Pendente" in str(item[2]):
            cell.fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
    row += 1

# Totais
ws_financeiro[f'A{row}'] = "TOTAL RECEBIDO"
ws_financeiro[f'A{row}'].font = Font(bold=True)
ws_financeiro[f'B{row}'] = 6000.00
ws_financeiro[f'B{row}'].number_format = currency_format
ws_financeiro[f'B{row}'].font = Font(bold=True)
ws_financeiro[f'B{row}'].fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")

row += 1
ws_financeiro[f'A{row}'] = "TOTAL A RECEBER"
ws_financeiro[f'A{row}'].font = Font(bold=True)
ws_financeiro[f'B{row}'] = 9000.00
ws_financeiro[f'B{row}'].number_format = currency_format
ws_financeiro[f'B{row}'].font = Font(bold=True)
ws_financeiro[f'B{row}'].fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")

# Ajustar largura das colunas
ws_financeiro.column_dimensions['A'].width = 30
ws_financeiro.column_dimensions['B'].width = 15
ws_financeiro.column_dimensions['C'].width = 20
ws_financeiro.column_dimensions['D'].width = 18
ws_financeiro.column_dimensions['E'].width = 35

# Ajustar altura das linhas
for row in range(2, 8):
    ws_financeiro.row_dimensions[row].height = 25

# Salvar arquivo
wb.save('Gestao-Projetos-NEXUS.xlsx')
print("✅ Planilha criada com sucesso: Gestao-Projetos-NEXUS.xlsx")
