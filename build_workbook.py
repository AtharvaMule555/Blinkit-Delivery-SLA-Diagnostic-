"""Build the Part C workbook from the committed Part B CSV exports."""
import csv
from collections import defaultdict
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

ROOT=Path(__file__).resolve().parent
def read_csv(name):
    with (ROOT/name).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))

focus=read_csv('focus_delivery_minutes.csv')
cells=read_csv('cluster_band_cells.csv')
wb=Workbook()
ws=wb.active; ws.title='Focus Minutes'; ws.append(list(focus[0].keys()))
for r in focus: ws.append([int(r['order_id']),r['city'],r['cluster'],r['band'],int(r['delivery_minutes'])])
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions

ws=wb.create_sheet('Cells'); ws.append(list(cells[0].keys()))
for r in cells:
    ws.append([r['city'],r['cluster'],r['band'],r['cell_label'],int(r['delivered_orders']),int(r['within_sla_orders']),float(r['compliance_pct']),float(r['avg_minutes']),int(r['rank_overall'])])
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions

blocks=defaultdict(list)
for idx,r in enumerate(focus,start=2): blocks[r['cluster']+' - '+r['band']].append(idx)
labels=['Andheri - Evening','Whitefield - Lunch','Thane - Morning']
ws=wb.create_sheet('Cell Stats')
ws.append(['cell_label','n','mean','median','min','max','sd','standard_error','margin_of_error','ci_low','ci_high','mean_minus_median','p_within_10','p_over_10','p_strictly_under_10','boundary_gap_pts','Part B compliance_pct','Matches Part B?'])
for rr,label in enumerate(labels,start=2):
    rows=blocks[label]; lo,hi=min(rows),max(rows)
    rng="'Focus Minutes'!$E$"+str(lo)+":$E$"+str(hi)
    formulas=[
      '=COUNT('+rng+')','=AVERAGE('+rng+')','=MEDIAN('+rng+')','=MIN('+rng+')','=MAX('+rng+')','=STDEV('+rng+')',
      '=G'+str(rr)+'/SQRT(B'+str(rr)+')','=1.96*H'+str(rr),'=C'+str(rr)+'-I'+str(rr),'=C'+str(rr)+'+I'+str(rr),'=C'+str(rr)+'-D'+str(rr),
      '=COUNTIF('+rng+',"<=10")/COUNT('+rng+')','=1-M'+str(rr),'=COUNTIF('+rng+',"<10")/COUNT('+rng+')','=(M'+str(rr)+'-O'+str(rr)+')*100',
      '=XLOOKUP(A'+str(rr)+',Cells!$D$2:$D$25,Cells!$G$2:$G$25,"Not found")','=IF(ROUND(M'+str(rr)+'*100,2)=Q'+str(rr)+',"Yes","No")'
    ]
    ws.append([label]+formulas)
ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions

heat=wb.create_sheet('Heat Table')
bands=['Morning','Lunch','Afternoon','Evening']; clusters=sorted({r['cluster'] for r in cells})
heat.append(['Cluster']+bands)
lookup={(r['cluster'],r['band']):float(r['compliance_pct']) for r in cells}
for cluster in clusters: heat.append([cluster]+[lookup.get((cluster,b)) for b in bands])
lastrow=1+len(clusters); heat.append([])
heat.append(['Cells below 60','=COUNTIF(B2:E'+str(lastrow)+',"<60")'])
heat.append(['Cells below 80','=COUNTIF(B2:E'+str(lastrow)+',"<80")'])
heat.freeze_panes='B2'
heat.conditional_formatting.add('B2:E'+str(lastrow),CellIsRule(operator='lessThan',formula=['60'],fill=PatternFill('solid',fgColor='F4CCCC')))
heat.conditional_formatting.add('B2:E'+str(lastrow),CellIsRule(operator='between',formula=['60','79.999999'],fill=PatternFill('solid',fgColor='FCE5CD')))

header_fill=PatternFill('solid',fgColor='17365D'); header_font=Font(color='FFFFFF',bold=True); thin=Side(style='thin',color='D9E2F3')
for sheet in wb.worksheets:
    sheet.sheet_view.showGridLines=False
    for cell in sheet[1]:
        cell.fill=header_fill; cell.font=header_font; cell.alignment=Alignment(wrap_text=True,vertical='center'); cell.border=Border(bottom=thin)
    sheet.row_dimensions[1].height=30
    for col in range(1,sheet.max_column+1):
        lengths=[len(str(sheet.cell(row,col).value or '')) for row in range(1,min(sheet.max_row,100)+1)]
        sheet.column_dimensions[get_column_letter(col)].width=min(max(max(lengths+[12])+2,13),30)
for r in range(2,5):
    for c in range(3,17): ws.cell(r,c).number_format='0.00'
    for c in [13,14,15]: ws.cell(r,c).number_format='0.00%'
    ws.cell(r,17).number_format='0.00'
for row in range(2,lastrow+1):
    for col in range(2,6): heat.cell(row,col).number_format='0.00'
wb.calculation.fullCalcOnLoad=True; wb.calculation.forceFullCalc=True; wb.calculation.calcMode='auto'
wb.save(ROOT/'blinkit_sla_analysis.xlsx')
print('Created blinkit_sla_analysis.xlsx')
