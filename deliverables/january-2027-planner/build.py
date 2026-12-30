import datetime as dt, sys
sys.path.insert(0, '.')
from tasks import T, PM, DEV, SEO, RPT, WD, WS, WM
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import PieChart, BarChart, Reference
from openpyxl.utils import get_column_letter as L

NAVY, BLUE, LBLUE, GRAY = '0F172A', '1D4ED8', '3B82F6', 'F8FAFC'
WSFILL = {WD: 'DBEAFE', WS: 'EDE9FE', WM: 'E2E8F0'}
STATUSES = ['Not Started', 'In Progress', 'Pending Review', 'Waiting for Approval', 'Blocked', 'Completed', 'Overdue', 'Cancelled']
PRIORITIES = ['Critical', 'High', 'Medium', 'Low']
APPROVALS = ['Not Required', 'Pending Approval', 'Approved', 'Rejected', 'Changes Requested']
DEVSTAGES = ['Planned', 'In Development', 'Testing', 'Pending Approval', 'Approved', 'Deployed', 'Verified', 'Completed']
SEOSTAGES = ['Planned', 'Audited', 'Recommended', 'Approved', 'Implemented', 'Verified', 'Monitoring', 'Completed']
TT = "'Task Tracker'"
N = 300  # formula range end row

def F(**k): return Font(name='Arial', size=k.pop('size', 10), **k)
def fill(c): return PatternFill('solid', start_color=c, end_color=c)
wrap = Alignment(wrap_text=True, vertical='top')
thin = Border(bottom=Side(style='thin', color='E2E8F0'))

# ---------- time helpers ----------
def tpe_dt(t):
    h, m = map(int, t['t'].split(':'))
    return dt.datetime(2027, 1, t['d'], h, m)
def fmt_t(x): return x.strftime('%-I:%M %p')
def fmt_d(x): return x.strftime('%a, %b %-d, %Y')
def span(s, e, tz):
    if s.date() == e.date():
        return f"{fmt_d(s)} · {fmt_t(s)} – {fmt_t(e)} {tz}"
    return f"{fmt_d(s)} {fmt_t(s)} – {fmt_d(e)} {fmt_t(e)} {tz}"
def dur(h): return f"{int(h*60)} min" if h < 1 else (f"{h:g} h")

for t in T:
    s = tpe_dt(t); e = s + dt.timedelta(hours=t['h'])
    t['start'], t['end'] = s, e
    t['tpe'] = span(s, e, '(Taipei, UTC+8)')
    t['tx'] = span(s - dt.timedelta(hours=14), e - dt.timedelta(hours=14), 'CST (Texas, UTC−6)')
    t.setdefault('kw', ''); t.setdefault('intent', '')
T.sort(key=lambda t: (t['start'], t['id']))

RULES = ('- No prices or price ranges anywhere (pages, posts, images, meta).\n'
         '- Never use the word "route".\n'
         '- Only use business facts in CLIENT-RULES.md (MOD-Media repository) or confirmed by Jamie. Confirmed facts: 1920×1080 screens on both sides and 1200×1080 on the rear; 8-hour campaign day; driver always included; Mobilytics impressions reports on request; sound available; no minimum campaign length; travel fees can apply outside DFW; quote replies within the day; political campaigns OK. Law firm ads NOT yet confirmed.\n'
         '- No MOD web address or phone number inside images/media.\n'
         '- Standard Elementor widgets only; check for Elementor edits made by others before overwriting; do not enable Elementor experiments.\n'
         '- Back up anything before changing it. Never publish, deploy, send emails to the client or delete content without Jayce\'s approval. The 34 approval-gated January tasks were pre-approved on Dec 30, 2026 (see each task\'s APPROVAL section); anything outside them still needs approval.\n'
         '- Never ask for passwords or API keys in chat. Never create temporary public posts or pages on the live site.\n'
         '- Do not invent data, rankings, traffic or results; mark anything unavailable "To Be Confirmed".')

def prompt(t):
    steps = '\n'.join(f'{i}. {s}' for i, s in enumerate(t['steps'], 1))
    kw = f"\n- Target keyword(s): {t['kw']} (volumes: Keywords Everywhere, US searches/month, Dec 2026). Search intent: {t['intent']}." if t['kw'] else ''
    appr = ('PRE-APPROVED by Jayce on Dec 30, 2026: you may implement, publish or deploy this task without waiting, once the work meets every quality requirement and restriction above. '
            'Still stop and report to the Parent session if: (1) the work needs a business fact Jamie has not confirmed; (2) a test fails (roll back first); (3) the change would go beyond this task\'s scope; '
            '(4) you are about to send an email to Jamie or any third party: show Jayce the final text first. Record what was done in the report so Jayce can review it afterwards.'
            if t['appr'] else 'No approval is needed for this task, but do not make any production change that is not described above.')
    return (f"Act as a {t['role']} for MOD Media.\n\n"
            f"TASK: {t['id']} – {t['name']}\n"
            f"SCHEDULE: {t['tpe']} = {t['tx']}. Estimated time: {dur(t['h'])}.\n\n"
            f"OBJECTIVE\n{t['desc']}\n\n"
            f"CONTEXT\n- Client: MOD Media, mobile LED billboard truck advertising, based in Rockwall, TX, serving Dallas–Fort Worth, Texas and nationwide. Owner: Jamie Kempf. SEO/web lead: Jayce.\n"
            f"- Website: https://modmediadfw.com (WordPress, Elementor + PRO Elements, theme mod-media-dfw, Rank Math with its own schema module off, schema from wordpress-build/schema.py, LiteSpeed Cache, Redirection, GA4 G-M28ND3E1W8 via Elementor Custom Code snippet 160).\n"
            f"- Page(s): {t['page']}.{kw}\n"
            f"- Dependencies: {t['deps']}. Check they are complete in the Task Tracker before starting; if not, stop and report BLOCKED.\n\n"
            f"INSTRUCTIONS\n{steps}\n\n"
            f"EXPECTED OUTPUT\n{t['deliv']}\n\n"
            f"QUALITY REQUIREMENTS\n- {t['test']}\n- Completion criteria: {t['crit']}\n- Show evidence (URLs, screenshots, numbers with source and date range).\n\n"
            f"RESTRICTIONS\n{RULES}\n\n"
            f"APPROVAL\n{appr}\n\n"
            f"REPORT BACK to the Parent Session in this format:\nDATE:\nSESSION:\nWORKSTREAM:\nTASK:\nSTATUS:\nWORK COMPLETED:\nDELIVERABLE:\nRESULTS:\nBLOCKERS:\nNEXT ACTION:\nREQUIRES APPROVAL:\nRELEVANT LINKS:")
for t in T: t['prompt'] = prompt(t)

wb = Workbook()

def title(ws, text, sub, ncols):
    ws['A1'] = text; ws['A1'].font = F(size=16, bold=True, color='FFFFFF')
    ws['A2'] = sub; ws['A2'].font = F(size=10, color='CBD5E1')
    for r in (1, 2):
        for c in range(1, ncols + 1): ws.cell(r, c).fill = fill(NAVY)
    ws.row_dimensions[1].height = 30; ws.row_dimensions[2].height = 20
def header(ws, row, cols, widths=None):
    for i, h in enumerate(cols, 1):
        c = ws.cell(row, i, h); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(BLUE)
        c.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[row].height = 34
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
def body_style(ws, r0, r1, ncols, height=None):
    for r in range(r0, r1 + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(r, c); cell.alignment = wrap; cell.border = thin
            if cell.font is None or not cell.font.b: cell.font = F()
            if (r - r0) % 2 == 1 and cell.fill.fgColor.rgb in (None, '00000000'): cell.fill = fill(GRAY)
        if height: ws.row_dimensions[r].height = height
def dv_list(ws, items, rng):
    v = DataValidation(type='list', formula1='"' + ','.join(items) + '"', allow_blank=True); ws.add_data_validation(v); v.add(rng)
def status_cf(ws, col, r0, r1, extra_cols=None):
    rng = f'{col}{r0}:{col}{r1}' if not extra_cols else f'A{r0}:{extra_cols}{r1}'
    for txt, color in [('Completed', 'DCFCE7'), ('In Progress', 'FEF9C3'), ('Overdue', 'FEE2E2'), ('Blocked', 'FEE2E2'),
                       ('Pending Review', 'FFEDD5'), ('Waiting for Approval', 'FFEDD5'), ('Cancelled', 'E5E7EB')]:
        ws.conditional_formatting.add(f'{col}{r0}:{col}{r1}', FormulaRule(formula=[f'${col}{r0}="{txt}"'], fill=fill(color), font=Font(bold=True)))
def lookup(col_letter, r):
    return f'=IFERROR(INDEX({TT}!${col_letter}$2:${col_letter}${N},MATCH($A{r},{TT}!$A$2:$A${N},0)),"")'

# ====================== TAB 1: MASTER DASHBOARD ======================
db = wb.active; db.title = 'Master Dashboard'
title(db, 'MOD Media – January 2027 Website Development & SEO Command Center',
      'Website: https://modmediadfw.com  ·  Planning period: Jan 1–31, 2027  ·  Times: Taipei (UTC+8) first, Texas (CST, UTC−6) second  ·  Update task statuses in the Task Tracker tab only', 10)
for i, w in enumerate([30, 14, 4, 30, 14, 4, 12, 40, 16, 16], 1): db.column_dimensions[L(i)].width = w
db['A4'] = 'January overview'; db['A4'].font = F(size=12, bold=True, color=BLUE)
db['A5'] = ('Two workstreams: Website Development (maintenance, speed, UX, QA, new pages) and SEO (technical, on-page, content, local, off-page, monitoring). '
            'Goal: more Google page-1 positions for the searches buyers use ([city] billboards, billboard truck, mobile billboard) and more tracked quote requests, '
            'with every change backed up, tested and approved.')
db.merge_cells('A5:J5'); db['A5'].alignment = wrap; db['A5'].font = F(); db.row_dimensions[5].height = 44
db['A7'] = 'Task status'; db['A7'].font = F(size=12, bold=True, color=BLUE)
rng = lambda c: f"{TT}!{c}2:{c}{N}"
stats = [('Total tasks', f'=COUNTA({rng("A")})'),
         ('Completed', f'=COUNTIF({rng("H")},"Completed")'),
         ('In progress', f'=COUNTIF({rng("H")},"In Progress")'),
         ('Not started (pending)', f'=COUNTIF({rng("H")},"Not Started")'),
         ('Pending review', f'=COUNTIF({rng("H")},"Pending Review")'),
         ('Waiting for your approval', f'=COUNTIF({rng("H")},"Waiting for Approval")'),
         ('Blocked', f'=COUNTIF({rng("H")},"Blocked")'),
         ('Overdue (deadline passed, not done)', f'=COUNTIFS({rng("G")},"<"&TODAY(),{rng("H")},"<>Completed",{rng("H")},"<>Cancelled",{rng("A")},"<>")'),
         ('Cancelled', f'=COUNTIF({rng("H")},"Cancelled")'),
         ('Approval-gated tasks (all pre-approved Dec 30)', f'=COUNTIF({rng("P")},"Yes")')]
for i, (k, f) in enumerate(stats, 8):
    db.cell(i, 1, k).font = F(); db.cell(i, 2, f).font = F(bold=True, size=11)
    db.cell(i, 1).fill = fill(GRAY if i % 2 else 'FFFFFF'); db.cell(i, 2).fill = fill(GRAY if i % 2 else 'FFFFFF')
db['A18'] = 'Progress'; db['A18'].font = F(size=12, bold=True, color=BLUE)
prog = [('Overall completion', f'=IFERROR(B9/(B8-B16),0)'),
        ('Website Development', f'=IFERROR(COUNTIFS({rng("C")},"{WD}",{rng("H")},"Completed")/COUNTIF({rng("C")},"{WD}"),0)'),
        ('SEO', f'=IFERROR(COUNTIFS({rng("C")},"{WS}",{rng("H")},"Completed")/COUNTIF({rng("C")},"{WS}"),0)'),
        ('Management & Reporting', f'=IFERROR(COUNTIFS({rng("C")},"{WM}",{rng("H")},"Completed")/COUNTIF({rng("C")},"{WM}"),0)')]
for i, (k, f) in enumerate(prog, 19):
    db.cell(i, 1, k).font = F(); c = db.cell(i, 2, f); c.number_format = '0%'; c.font = F(bold=True, size=11)
db.conditional_formatting.add('B19:B22', FormulaRule(formula=['B19>=0.8'], fill=fill('DCFCE7')))
db.conditional_formatting.add('B15', FormulaRule(formula=['B15>0'], fill=fill('FEE2E2'), font=Font(bold=True, color='B91C1C')))
db.conditional_formatting.add('B14', FormulaRule(formula=['B14>0'], fill=fill('FEE2E2'), font=Font(bold=True, color='B91C1C')))
db.conditional_formatting.add('B13', FormulaRule(formula=['B13>0'], fill=fill('FFEDD5'), font=Font(bold=True)))
# chart data (workstream done vs open)
db['D7'] = 'Workstream'; db['E7'] = 'Completed'; db['F7'] = 'Open'
for c in ('D7', 'E7', 'F7'): db[c].font = F(bold=True, color='FFFFFF'); db[c].fill = fill(BLUE)
for i, w in enumerate([WD, WS, WM], 8):
    db.cell(i, 4, w).font = F()
    db.cell(i, 5, f'=COUNTIFS({rng("C")},"{w}",{rng("H")},"Completed")')
    db.cell(i, 6, f'=COUNTIF({rng("C")},"{w}")-E{i}-COUNTIFS({rng("C")},"{w}",{rng("H")},"Cancelled")')
bar = BarChart(); bar.type = 'bar'; bar.grouping = 'stacked'; bar.overlap = 100; bar.title = 'Progress by workstream'
bar.add_data(Reference(db, min_col=5, min_row=7, max_col=6, max_row=10), titles_from_data=True)
bar.set_categories(Reference(db, min_col=4, min_row=8, max_row=10)); bar.height = 7; bar.width = 15
db.add_chart(bar, 'H4')
pie = PieChart(); pie.title = 'Tasks by status'
pie.add_data(Reference(db, min_col=2, min_row=9, max_row=16)); pie.set_categories(Reference(db, min_col=1, min_row=9, max_row=16))
pie.height = 7; pie.width = 15; db.add_chart(pie, 'H19')
db['A24'] = 'Upcoming deadlines (next 7 days, excluding daily checks)'; db['A24'].font = F(size=12, bold=True, color=BLUE)
hd = ['Task ID', 'Task', 'Workstream', 'Session', 'Priority', 'Start date', 'Deadline', 'Status']
for i, h in enumerate(hd, 1):
    c = db.cell(25, i if i < 3 else i, h)
cols_db = ['A', 'B', 'D', 'E', 'G', 'H', 'I', 'J']  # place the 8 output columns? simpler: output starts at A26 across A:H
for i, h in enumerate(hd, 1):
    c = db.cell(25, i, h); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(BLUE)
db['A26'] = (f'=IFERROR(SORT(FILTER({TT}!A2:H{N},{TT}!G2:G{N}>=TODAY(),{TT}!G2:G{N}<=TODAY()+7,{TT}!H2:H{N}<>"Completed",{TT}!H2:H{N}<>"Cancelled",LEFT({TT}!A2:A{N},2)<>"D-"),7,TRUE),"No deadlines in the next 7 days")')
db['A45'] = 'Important alerts: overdue or blocked (excluding daily checks)'; db['A45'].font = F(size=12, bold=True, color='B91C1C')
for i, h in enumerate(hd, 1):
    c = db.cell(46, i, h); c.font = F(bold=True, color='FFFFFF'); c.fill = fill('B91C1C')
db['A47'] = (f'=IFERROR(FILTER({TT}!A2:H{N},{TT}!A2:A{N}<>"",LEFT({TT}!A2:A{N},2)<>"D-",(({TT}!G2:G{N}<TODAY())*({TT}!H2:H{N}<>"Completed")*({TT}!H2:H{N}<>"Cancelled")+({TT}!H2:H{N}="Blocked"))>0),"No alerts")')
for r in list(range(26, 44)) + list(range(47, 62)):
    db.cell(r, 6).number_format = 'ddd, mmm d'; db.cell(r, 7).number_format = 'ddd, mmm d'
db['A64'] = 'Weekly priorities'; db['A64'].font = F(size=12, bold=True, color=BLUE)
WEEKP = [('Week 1 (Jan 1–10)', 'Jan 1–3 New Year holiday, no work scheduled. Jan 4–8: access + baselines, Jamie email, technical audit, speed baseline, LiteSpeed fix, llms.txt, city page drafts, Article 1.'),
         ('Week 2 (Jan 11–17)', 'Publish city pages and Articles 1–4, old site removal check (Jan 13), Google Business Profile and citations, backlink research.'),
         ('Week 3 (Jan 18–24)', 'Plugin/core updates + QA, conversion review, case study page, outreach drafts, mid-month rankings (Jan 22), Articles 5–7.'),
         ('Week 4 (Jan 25–31)', 'Speed re-test, CTR review, accessibility pass, verification re-crawl, AI visibility, Articles 8–10, month-end report.')]
for i, (k, v) in enumerate(WEEKP, 65):
    db.cell(i, 1, k).font = F(bold=True); db.cell(i, 2, v).font = F(); db.merge_cells(start_row=i, start_column=2, end_row=i, end_column=10)
    db.cell(i, 2).alignment = wrap; db.row_dimensions[i].height = 32
db['A70'] = 'Note: before first use, set File → Settings → Time zone to "(GMT+08:00) Taipei" so TODAY() follows your Taipei date.'
db['A70'].font = F(italic=True, color='B91C1C')
db.freeze_panes = 'A3'

# ====================== TAB 2: MASTER EXECUTION CALENDAR ======================
cal = wb.create_sheet('Master Execution Calendar')
cols = ['Task ID', 'Execution Date (Taipei)', 'Day of the Week', 'Workstream', 'Task Category', 'Task Name', 'Task Description', 'Website/Page',
        'Assigned Claude Session', 'Priority', 'Estimated Duration', 'Start Time (Taipei)', 'Deadline (Taipei date)', 'Taipei Date and Time', 'Texas Date and Time',
        'Expected Deliverable', 'Dependencies', 'Task Status (auto from Task Tracker)', 'Approval Status (auto)', 'CLAUDE EXECUTION PROMPT', 'Notes']
title(cal, 'Master Execution Calendar – January 1–31, 2027', 'Chronological. Jan 1–3: New Year holiday, no scheduled work. Weekends kept free. Change statuses in the Task Tracker; this tab updates automatically.', len(cols))
header(cal, 3, cols, [9, 14, 11, 16, 18, 34, 46, 22, 20, 10, 10, 11, 14, 30, 30, 34, 18, 16, 16, 70, 24])
r = 4
for t in T:
    vals = [t['id'], t['start'].date(), t['start'].strftime('%A'), t['ws'], t['cat'], t['name'], t['desc'], t['page'], t['ses'], t['pri'], dur(t['h']),
            fmt_t(t['start']), t['start'].date(), t['tpe'], t['tx'], t['deliv'], t['deps'], None, None, t['prompt'], 'Weekend: none' if False else '']
    for c, v in enumerate(vals, 1): cal.cell(r, c, v)
    cal.cell(r, 18, lookup('H', r)); cal.cell(r, 19, lookup('K', r))
    cal.cell(r, 2).number_format = 'ddd, mmm d, yyyy'; cal.cell(r, 13).number_format = 'ddd, mmm d, yyyy'
    r += 1
cal_end = r - 1
body_style(cal, 4, cal_end, len(cols), height=90)
for rr in range(4, cal_end + 1):
    cal.cell(rr, 4).fill = fill(WSFILL[cal.cell(rr, 4).value]); cal.cell(rr, 1).font = F(bold=True); cal.cell(rr, 6).font = F(bold=True)
status_cf(cal, 'R', 4, cal_end)
cal.freeze_panes = 'C4'; cal.auto_filter.ref = f'A3:{L(len(cols))}{cal_end}'

# ====================== TAB 3: WEBSITE DEVELOPMENT ======================
dev = wb.create_sheet('Website Development')
dcols = ['Task ID', 'Task', 'Website/Page', 'Development category', 'Description / Objective', 'Implementation steps', 'Priority', 'Start date', 'Deadline',
         'Estimated hours', 'Dependencies', 'Status (auto)', 'Development stage', 'Deliverable', 'Testing requirements', 'Completion criteria', 'Approval',
         'Assigned Claude session', 'CLAUDE EXECUTION PROMPT', 'Notes']
title(dev, 'Website Development Roadmap – January 2027', 'Categories: A Maintenance · B Development · C Speed · D User Experience · E Quality Assurance · F Deployment & Documentation. Stages: Planned → In Development → Testing → Pending Approval → Approved → Deployed → Verified → Completed.', len(dcols))
header(dev, 3, dcols, [9, 32, 22, 20, 40, 48, 10, 13, 13, 9, 18, 14, 15, 32, 32, 28, 16, 20, 70, 22])
r = 4
for t in [x for x in T if x['ws'] == WD]:
    vals = [t['id'], t['name'], t['page'], t['cat'], t['desc'], '\n'.join(f'{i}. {s}' for i, s in enumerate(t['steps'], 1)), t['pri'], t['start'].date(), t['start'].date(),
            t['h'], t['deps'], None, 'Planned', t['deliv'], t['test'], t['crit'], 'Pre-approved – Jayce (Dec 30)' if t['appr'] else 'Not required', t['ses'], t['prompt'], '']
    for c, v in enumerate(vals, 1): dev.cell(r, c, v)
    dev.cell(r, 12, lookup('H', r)); dev.cell(r, 8).number_format = dev.cell(r, 9).number_format = 'ddd, mmm d'
    r += 1
dev_end = r - 1
body_style(dev, 4, dev_end, len(dcols), height=110)
dv_list(dev, DEVSTAGES, f'M4:M{dev_end}'); dv_list(dev, PRIORITIES, f'G4:G{dev_end}')
status_cf(dev, 'L', 4, dev_end)
for rr in range(4, dev_end + 1): dev.cell(rr, 1).fill = fill(WSFILL[WD]); dev.cell(rr, 2).font = F(bold=True)
dev.freeze_panes = 'C4'; dev.auto_filter.ref = f'A3:{L(len(dcols))}{dev_end}'

# ====================== TAB 4: SEO ROADMAP ======================
seo = wb.create_sheet('SEO Roadmap')
scols = ['Task ID', 'SEO category', 'Task', 'Target page', 'Target keyword', 'Search intent', 'Priority', 'Start date', 'Deadline', 'Status (auto)', 'SEO stage',
         'Expected outcome', 'Deliverable', 'Approval', 'Assigned Claude session', 'Dependencies', 'CLAUDE EXECUTION PROMPT', 'Notes']
title(seo, 'SEO Roadmap – January 2027', 'Categories: A Technical · B On-Page · C Off-Page · D Content · E Local · F Monitoring. Stages: Planned → Audited → Recommended → Approved → Implemented → Verified → Monitoring → Completed.', len(scols))
header(seo, 3, scols, [9, 16, 34, 24, 26, 16, 10, 13, 13, 14, 14, 30, 32, 16, 16, 20, 70, 22])
r = 4
for t in [x for x in T if x['ws'] == WS]:
    vals = [t['id'], t['cat'], t['name'], t['page'], t['kw'] or '—', t['intent'] or '—', t['pri'], t['start'].date(), t['start'].date(), None, 'Planned',
            t['crit'], t['deliv'], 'Pre-approved – Jayce (Dec 30)' if t['appr'] else 'Not required', t['ses'], t['deps'], t['prompt'], '']
    for c, v in enumerate(vals, 1): seo.cell(r, c, v)
    seo.cell(r, 10, lookup('H', r)); seo.cell(r, 8).number_format = seo.cell(r, 9).number_format = 'ddd, mmm d'
    r += 1
seo_end = r - 1
body_style(seo, 4, seo_end, len(scols), height=100)
dv_list(seo, SEOSTAGES, f'K4:K{seo_end}'); dv_list(seo, PRIORITIES, f'G4:G{seo_end}')
status_cf(seo, 'J', 4, seo_end)
for rr in range(4, seo_end + 1): seo.cell(rr, 1).fill = fill(WSFILL[WS]); seo.cell(rr, 3).font = F(bold=True)
seo.freeze_panes = 'D4'; seo.auto_filter.ref = f'A3:{L(len(scols))}{seo_end}'

# ====================== TAB 5: SEO KEYWORD TRACKER ======================
kt = wb.create_sheet('SEO Keyword Tracker')
kcols = ['Keyword', 'Target page', 'Search intent', 'Keyword category', 'Baseline ranking', 'January ranking (Jan 22)', 'Search volume (US/mo)',
         'Current position', 'Ranking movement (+ = up)', 'Tracking date', 'Notes / source']
title(kt, 'SEO Keyword Tracker', 'Volumes: Keywords Everywhere (US, Dec 2026). Baselines: Google Search Console average position Dec 14–21 unless noted. "Not shown" = no impressions yet. Never estimate a position.', len(kcols))
header(kt, 3, kcols, [32, 24, 18, 18, 14, 14, 13, 13, 14, 13, 46])
GSC = 'Baseline: Search Console avg. position, Dec 14–21 (impressions in brackets).'
KW = [('houston billboards', 'Houston city page', 'Commercial (local)', 'City page', 'Not shown', 320, ''),
      ('billboard advertising houston', 'Houston city page', 'Commercial (local)', 'City page', 30.7, 320, '(26 impressions)'),
      ('billboard rental houston', 'Houston city page', 'Transactional (local)', 'City page', 32, 70, '(24 impressions)'),
      ('austin billboards', 'Austin city page', 'Commercial (local)', 'City page', 'Not shown', 210, ''),
      ('billboard advertising austin', 'Austin city page', 'Commercial (local)', 'City page', 23.4, 210, '(21 impressions)'),
      ('san antonio billboards', 'San Antonio city page', 'Commercial (local)', 'City page', 24.9, 170, '(102 impressions)'),
      ('billboard advertising san antonio', 'San Antonio city page', 'Commercial (local)', 'City page', 28.6, 170, '(32 impressions)'),
      ('dallas billboards', 'Dallas city page', 'Commercial (local)', 'City page', 'Not shown', 170, ''),
      ('fort worth billboards', 'Fort Worth city page', 'Commercial (local)', 'City page', 17.4, 90, '(97 impressions)'),
      ('frisco billboards', 'Frisco & Plano page', 'Commercial (local)', 'City page', 11.8, 30, '(180 impressions) – closest to page 1'),
      ('plano billboards', 'Frisco & Plano page', 'Commercial (local)', 'City page', 15.6, 'Under 10', '(73 impressions)'),
      ('billboard truck', 'Home', 'Commercial', 'Core service', 'Not shown', 720, 'Baseline: Keywords Everywhere SERP check, Dec 22.'),
      ('mobile billboard', 'Home', 'Commercial', 'Core service', 'Not shown', 720, 'Baseline: Keywords Everywhere SERP check, Dec 22.'),
      ('truck billboard advertising', 'Home', 'Commercial', 'Core service', 'Not shown', 720, 'Old site was #81 (Nov 30).'),
      ('advertising truck', 'Home', 'Commercial', 'Core service', 'To Be Confirmed', 720, 'Volume: KE check Dec 30. Position to be confirmed in RP-01.'),
      ('truck billboard', 'Home', 'Commercial', 'Core service', 'To Be Confirmed', 720, 'Added Dec 30 (KE). Position to be confirmed in RP-01.'),
      ('billboard trucks', 'Home', 'Commercial', 'Core service', 'To Be Confirmed', 720, 'Added Dec 30 (KE). Position to be confirmed in RP-01.'),
      ('mobile billboard trucks', 'Home', 'Commercial', 'Core service', 'To Be Confirmed', 480, 'Added Dec 30 (KE). Position to be confirmed in RP-01.'),
      ('mobile advertising truck', 'Home / Campaigns', 'Commercial', 'Core service', 'To Be Confirmed', 140, 'Added Dec 30 (KE). Position to be confirmed in RP-01.'),
      ('mobile billboard truck', 'Home', 'Commercial', 'Core service', 'Not shown', 480, 'Baseline: KE SERP check, Dec 22.'),
      ('truck advertising', 'Home', 'Commercial', 'Core service', 'Not shown', 480, 'Baseline: KE SERP check, Dec 22.'),
      ('led billboard truck', 'Home', 'Commercial', 'Core service', 'Not shown', 390, 'Baseline: KE SERP check, Dec 22.'),
      ('digital billboard truck', 'Home', 'Commercial', 'Core service', 24, 390, 'Baseline: KE SERP check, Dec 22.'),
      ('mobile billboard advertising', 'Home / Campaigns', 'Commercial', 'Core service', 60, 320, 'Baseline: KE SERP check, Dec 22.'),
      ('rent a billboard', 'Article 1 (Jan)', 'Commercial / transactional', 'Blog', 'Not shown', 1600, 'New page in January.'),
      ('small business advertising ideas', 'Article 2 (Jan)', 'Informational', 'Blog', 'Not shown', 260, 'New page in January.'),
      ('billboard advertising companies', 'Article 3 (Jan)', 'Commercial investigation', 'Blog', 'Not shown', 3600, 'New page in January.'),
      ('advertising agencies dallas', 'Article 3 (Jan)', 'Commercial (local)', 'Blog', 'Not shown', 1000, 'New page in January.'),
      ('transit advertising', 'Article 4 (Jan)', 'Informational', 'Blog', 'Not shown', 720, 'New page in January.'),
      ('apartment marketing ideas', 'Article 5 (Jan)', 'Informational', 'Blog', 'Not shown', 210, 'New page in January.'),
      ('do billboards work', 'Article 6 (Jan)', 'Informational', 'Blog', 'Not shown', 210, 'New page in January.'),
      ('how effective are billboards', 'Article 6 (Jan)', 'Informational', 'Blog', 'Not shown', 170, 'New page in January.'),
      ('real estate billboard', 'Article 7 (Jan)', 'Informational', 'Blog', 'Not shown', 260, 'New page in January.'),
      ('dental marketing ideas', 'Article 8 (Jan)', 'Informational', 'Blog', 'Not shown', 140, 'New page in January.'),
      ('brand activation', 'Article 9 (Jan)', 'Informational', 'Blog', 'Not shown', 1900, 'New page in January.'),
      ('restaurant advertising', 'Article 10 (Jan)', 'Informational', 'Blog', 'Not shown', 1300, 'New page in January.'),
      ('lawyer billboard', '/lawyer-billboards/', 'Informational', 'Blog', 'Not shown', 880, 'Published Dec 26.'),
      ('dallas trade shows', '/dallas-trade-shows/', 'Informational', 'Blog', 'Not shown', 260, 'Published Dec 26.')]
r = 4
for k, p, it, cat, b, v, note in KW:
    vals = [k, p, it, cat, b, None, v, None, f'=IF(AND(ISNUMBER(E{r}),ISNUMBER(H{r})),E{r}-H{r},IF(AND(NOT(ISNUMBER(E{r})),ISNUMBER(H{r})),"New",""))', None,
            (GSC + ' ' + note).strip() if cat == 'City page' else note]
    for c, val in enumerate(vals, 1): kt.cell(r, c, val)
    kt.cell(r, 10).number_format = 'mmm d, yyyy'
    r += 1
kt_end = r - 1
body_style(kt, 4, kt_end, len(kcols))
for rr in range(4, kt_end + 1): kt.cell(rr, 1).font = F(bold=True)
kt.conditional_formatting.add(f'I4:I{kt_end}', FormulaRule(formula=['AND(ISNUMBER(I4),I4>0)'], fill=fill('DCFCE7')))
kt.conditional_formatting.add(f'I4:I{kt_end}', FormulaRule(formula=['AND(ISNUMBER(I4),I4<0)'], fill=fill('FEE2E2')))
kt.conditional_formatting.add(f'H4:H{kt_end}', FormulaRule(formula=['AND(ISNUMBER(H4),H4<=10)'], fill=fill('DCFCE7'), font=Font(bold=True)))
kt.freeze_panes = 'B4'; kt.auto_filter.ref = f'A3:K{kt_end}'

# ====================== TAB 6: TECHNICAL SEO AUDIT ======================
au = wb.create_sheet('Technical SEO Audit')
acols = ['Issue ID', 'Issue', 'Affected URL', 'Issue category', 'Severity', 'Description', 'Recommended fix', 'Assigned session', 'Status',
         'Implementation date', 'Verification date', 'Notes']
title(au, 'Technical SEO Audit – January 2027', 'Rows TS-01 to TS-08 were found and verified on Dec 28, 2026 (Lighthouse, live checks). SEO-01 (Jan 5) adds the full crawl findings below them.', len(acols))
header(au, 3, acols, [9, 34, 30, 18, 11, 44, 44, 20, 16, 14, 14, 28])
ISS = [('Static llms.txt blocks Rank Math\'s generated file', '/llms.txt', 'AI / crawling', 'Medium',
        'The live file was created by the Hostinger Tools plugin on Dec 14 and lists only "Hello world!". Rank Math\'s llms.txt module is on (served at /?llms_txt=1) but the static file wins.',
        'Delete the static llms.txt in the site root (Hostinger File Manager), purge cache, verify.', SEO, 'SEO-02'),
       ('Render-blocking CSS (about 19 files) and jQuery on every page', 'All pages', 'Core Web Vitals', 'High',
        'Lighthouse mobile (lab, Dec 28): Home 74, Dallas 76–78, Daily 80, Cost guide 81, Lawyer post 83; first paint 3.2 s on every run. Estimated savings 1.7 s.',
        'LiteSpeed Cache: CSS Combine ON, JS Defer ON with jQuery excluded; re-test; full QA.', DEV, 'DEV-03'),
       ('Large inline page CSS', '/mobile-billboards-dallas/ (and others)', 'Page speed', 'Medium',
        'About 240 KB of Elementor page CSS printed inline; HTML 543 KB uncompressed (105 KB transferred).',
        'Measure after DEV-03; consider reducing per-widget custom styles or the CSS print method (tested, approved).', DEV, 'DEV-11'),
       ('"Read more" link labels don\'t start with visible text', 'Blog posts (related posts widget)', 'Accessibility', 'Low',
        'Lighthouse label-content-name-mismatch on /lawyer-billboards/ and /mobile-billboard-truck-cost/.', 'Adjust the Posts widget read-more label or accessibility snippet 155.', DEV, 'DEV-05'),
       ('Agentic Browsing score 67 on posts', 'Blog posts', 'Accessibility / AI agents', 'Low',
        'Lighthouse agent-accessibility-tree warning on posts (pages score 100).', 'Investigate and fix with DEV-05.', DEV, 'DEV-05'),
       ('Old site removal could break redirects', 'Old site URLs', 'Redirects', 'High',
        'The old site is due to be removed around Jan 13. Redirection plugin rules must keep sending old addresses to the right pages.', 'Test every rule live after removal; review the 404 log.', DEV, 'DEV-06'),
       ('Test form submission #16 in Elementor submissions', 'Elementor → Submissions', 'Housekeeping', 'Low',
        'A test submission from launch testing is still stored.', 'Delete after Jayce confirms.', DEV, 'DEV-01'),
       ('New and updated pages not yet requested for indexing', '/lawyer-billboards/, /dallas-trade-shows/, Home, 3 refreshed posts', 'Indexing', 'Medium',
        'Submitted to IndexNow (Bing) on Dec 28; Google indexing request not done yet.', 'Request indexing in Search Console URL Inspection.', SEO, 'SEO-02')]
r = 4
for i, (iss, url, cat, sev, desc, fix, ses, task) in enumerate(ISS, 1):
    for c, v in enumerate([f'TS-{i:02d}', iss, url, cat, sev, desc, fix, ses, 'Not Started', None, None, f'Planned in {task}'], 1): au.cell(r, c, v)
    r += 1
for i in range(len(ISS) + 1, len(ISS) + 31):
    au.cell(r, 1, f'TS-{i:02d}'); au.cell(r, 12, 'Add from SEO-01 crawl'); r += 1
au_end = r - 1
body_style(au, 4, au_end, len(acols))
dv_list(au, ['Critical', 'High', 'Medium', 'Low'], f'E4:E{au_end}'); dv_list(au, STATUSES, f'I4:I{au_end}')
dv_list(au, [DEV, SEO], f'H4:H{au_end}')
for txt, colr in [('Critical', 'FECACA'), ('High', 'FEE2E2'), ('Medium', 'FFEDD5'), ('Low', 'F1F5F9')]:
    au.conditional_formatting.add(f'E4:E{au_end}', FormulaRule(formula=[f'$E4="{txt}"'], fill=fill(colr), font=Font(bold=True)))
status_cf(au, 'I', 4, au_end)
for rr in range(4, au_end + 1):
    au.cell(rr, 10).number_format = au.cell(rr, 11).number_format = 'mmm d, yyyy'
au.freeze_panes = 'C4'; au.auto_filter.ref = f'A3:L{au_end}'

# ====================== TAB 7: CLAUDE SESSION PROMPTS ======================
sp = wb.create_sheet('Claude Session Prompts')
pcols = ['Session name', 'Session role', 'Main responsibility', 'Master instruction prompt (copy into a new Claude session)', 'Assigned tasks', 'Reporting format', 'Notes']
title(sp, 'Claude Session Structure – Parent and Child Sessions', 'Start each child session with its master prompt, then paste the task prompt from the calendar for each scheduled task. Child sessions report every result to the Parent session.', len(pcols))
header(sp, 3, pcols, [24, 26, 34, 100, 30, 34, 26])
REPORT = 'DATE:\nSESSION:\nWORKSTREAM:\nTASK:\nSTATUS:\nWORK COMPLETED:\nDELIVERABLE:\nRESULTS:\nBLOCKERS:\nNEXT ACTION:\nREQUIRES APPROVAL:\nRELEVANT LINKS:'
def master(name, role, obj, scope, goals, daily, weekly, deliv, kpis, deps):
    return (f"SESSION: {name}\nROLE: Act as my {role} for MOD Media.\n\n"
            f"MAIN OBJECTIVE\n{obj}\n\n"
            f"PROJECT CONTEXT\n- MOD Media: mobile LED billboard truck advertising, Rockwall TX, serving Dallas–Fort Worth, Texas and nationwide. Owner Jamie Kempf; web/SEO lead Jayce (works from Taipei, UTC+8; client is in Texas, CST UTC−6, 14 hours behind).\n"
            f"- Website: https://modmediadfw.com – WordPress + Elementor/PRO Elements, Rank Math (schema module off; schema from wordpress-build/schema.py), LiteSpeed Cache, Redirection, GA4 via Elementor Custom Code. Live since Dec 14, 2026.\n"
            f"- Planner: Google Sheet \"MOD Media – January 2027 Website Development & SEO Planner\". The Parent session owns the schedule; the Task Tracker tab is the single place for statuses.\n\n"
            f"SCOPE OF WORK\n{scope}\nOut of scope: social media, ads, email marketing and any non-website marketing.\n\n"
            f"JANUARY GOALS\n{goals}\n\n"
            f"DAILY RESPONSIBILITIES\n{daily}\n\nWEEKLY RESPONSIBILITIES\n{weekly}\n\n"
            f"EXPECTED DELIVERABLES\n{deliv}\n\nKPIs\n{kpis}\n\nDEPENDENCIES\n{deps}\n\n"
            f"WORKING RULES\n{RULES}\n- Follow the Parent session's January schedule; if a task can't start (dependency, access, missing approval) report it as BLOCKED instead of improvising.\n"
            f"- Never mark a task Completed because a draft or recommendation exists: completed means implemented, tested and verified (or delivered and approved, for reports).\n"
            f"- Show all times as Taipei first and Texas (CST) second, 12-hour with AM/PM.\n\n"
            f"COMMUNICATION WITH THE PARENT SESSION\nAfter every task (and whenever blocked) send an update in exactly this format:\n{REPORT}")
SESS = [
 (PM, 'Senior Website Development Project Manager, Technical SEO lead and Project Reporting Manager', 'Planning, coordination, schedule, approvals, weekly reviews, monthly reporting oversight',
  master(PM, 'Senior Website Development & SEO Project Manager (Parent / command center)', 'Run the January 2027 plan: keep the schedule, assign tasks, track dependencies, manage approvals and keep the planner accurate.',
         '- Maintain the Master Execution Calendar and Task Tracker.\n- Assign tasks to S2/S3/S4 and give them the task prompts.\n- Manage approvals (Jayce) and client coordination (Jamie) in Texas business hours.\n- Re-plan when tasks slip and explain the impact.',
         '- Every January task scheduled, tracked and closed with evidence.\n- No unapproved production changes.\n- 4 weekly reviews and a February plan.',
         '- Read child-session updates; update the Task Tracker (status, approval, completion date, notes).\n- Check the Daily Command Center for overdue, blocked and waiting-for-approval items.',
         '- Friday weekly review (PM-03, PM-04, PM-05) with schedule changes.\n- Confirm next week\'s workload (no day over ~6 hours).',
         '- Accurate planner; approval log; rescheduling notes; February priorities (PM-06).', '- Task tracking accuracy; on-time completion rate; approvals turned around within 1 working day.', '- Jamie\'s answers (PM-02); Jayce\'s approvals; tool access (PM-01).'),
  'PM-01 to PM-06, all approvals', 'Weekly review note in Weekly Reports; schedule changes in Task Tracker Notes', 'This session = the command center. Keep it as the long-running session.'),
 (DEV, 'Senior WordPress / Elementor Developer, Performance Specialist and QA Manager', 'Maintenance, development, speed, UX, QA, deployment',
  master(DEV, 'Senior WordPress Developer, Website Performance Optimization Specialist and Website QA Manager', 'Keep modmediadfw.com healthy, fast and working on every device, and build approved improvements safely.',
         '- A Maintenance: backups, updates, security, errors, uptime.\n- B Development: new pages (case study), page improvements in standard Elementor.\n- C Speed: Lighthouse baselines, LiteSpeed optimisation, Core Web Vitals.\n- D UX: CTAs, forms, accessibility, mobile usability.\n- E QA: desktop/tablet/phone, 3 browser engines, forms, links, images.\n- F Deployment & documentation: backups before change, post-deploy tests, change logs.',
         '- Mobile Lighthouse performance ≥ 90 on Home, Dallas and Daily without breaking features.\n- All approved updates applied safely.\n- Zero broken old-site redirects after the old site is removed.\n- Accessibility 100 on all templates.',
         '- Run assigned tasks at their scheduled Taipei time.\n- Back up before any change; test after any change.',
         '- Log changes in the change log; confirm QA results with the Parent session.',
         '- Maintenance report, speed tables (before/after), QA checklists, change logs, case study page draft.', '- Development tasks completed; issues resolved; performance scores; QA pass rate; zero failed deployments.',
         '- Jayce in WP/Hostinger admin for settings the API can\'t reach (LiteSpeed, File Manager, backups).\n- Approvals from Jayce; case study facts from Jamie.'),
  ', '.join(t['id'] for t in T if t['ses'] == DEV), REPORT, 'Changes that need wp-admin are done by Jayce with the session guiding.'),
 (SEO, 'Technical, On-Page, Content, Local and Off-Page SEO Specialist', 'Audits, on-page, content, local, off-page, implementation, monitoring',
  master(SEO, 'Senior Technical SEO, On-Page SEO, Content SEO, Local SEO and Off-Page SEO Specialist', 'Grow MOD Media\'s Google visibility for the searches buyers use, with technically clean pages and useful content.',
         '- A Technical: crawl, indexability, sitemaps, canonicals, redirects, schema, Core Web Vitals (with S2).\n- B On-page: city pages for "[city] billboards", titles/descriptions, internal links.\n- C Off-page: backlink baseline, competitor research, quality outreach (no paid/spam links).\n- D Content: 10 January articles (drafts → approval → publish), refreshes.\n- E Local: Google Business Profile, citations.\n- F Monitoring: rankings, AI visibility.',
         '- 6 city pages improved; 10 articles published and indexed; at least 3 "[city] billboards" searches on page 1 (target, not a guarantee).\n- Technical audit complete with Critical/High issues fixed and verified.\n- GBP optimised if access is given; citations consistent.',
         '- Work the scheduled task; save drafts as WordPress drafts only; never publish without approval.',
         '- Publish the approved batch (Fridays/Mondays), add internal links, request indexing.',
         '- Audit tab rows, page drafts, article drafts, published URLs, citation table, outreach drafts, AI visibility log.', '- Issues identified/resolved; pages optimized; articles published; keywords in top 10; impressions and clicks vs baseline.',
         '- S2 for technical fixes; S4 for data; Jamie for GBP access, client facts, law firm and price-range permissions.'),
  ', '.join(t['id'] for t in T if t['ses'] == SEO), REPORT, 'Client article format: takeaways box, H2 sections, FAQ (H3/P), CTA to /get-pricing/ ("we\'ll reply within the day").'),
 (RPT, 'SEO Reporting & Analytics Manager', 'Daily checks, baselines, rankings, weekly and monthly reports, KPIs',
  master(RPT, 'Website Performance and SEO Reporting & Analytics Manager', 'Give Jayce and Jamie accurate, sourced numbers: daily health, weekly progress and the January month-end report.',
         '- Daily checks (uptime, leads, errors).\n- Baselines (RP-01), rankings (RP-04), weekly reports (RP-02, RP-03, RP-05, RP-06), monthly report (RP-07).\n- KPI Tracker and Keyword Tracker upkeep.',
         '- 20 daily checks, 4 weekly reports, 1 monthly report, KPI Tracker complete with sources.',
         '- 8:30 AM Taipei daily check; escalate problems immediately.', '- Friday weekly report from the Task Tracker and real data.',
         '- KPI Tracker baselines and actuals, Keyword Tracker positions, Weekly Reports rows, month-end report.', '- Reports on time; KPI completeness; zero unsourced numbers.',
         '- Search Console and GA4 access (PM-01); task statuses kept current by the Parent session.'),
  ', '.join(sorted({t['id'] for t in T if t['ses'] == RPT and not t['id'].startswith('D-')})) + ', daily checks D-xx', REPORT, 'Search Console data lags 2–3 days; final January numbers are refreshed on Feb 2.')]
r = 4
for row in SESS:
    for c, v in enumerate(row, 1): sp.cell(r, c, v)
    r += 1
body_style(sp, 4, r - 1, len(pcols), height=300)
for rr in range(4, r): sp.cell(rr, 1).font = F(bold=True)
sp.freeze_panes = 'B4'

# ====================== TAB 8: KPI TRACKER ======================
kp = wb.create_sheet('KPI Tracker')
kc = ['Workstream', 'KPI', 'Baseline', 'January target', 'Actual result', 'Variance (actual − target)', 'Progress', 'Data source', 'Reporting date', 'Notes']
title(kp, 'KPI Tracker – January 2027', 'Baselines are real values with their source, or "To Be Confirmed". Targets are goals, not guarantees. Actuals are filled by the Reporting session (RP-07) or calculated from the Task Tracker.', len(kc))
header(kp, 3, kc, [20, 40, 22, 22, 16, 16, 11, 34, 14, 40])
AUD = "'Technical SEO Audit'"
def tcount(ws, extra=''): return f'=COUNTIFS({TT}!C2:C{N},"{ws}",{TT}!H2:H{N},"Completed"{extra})'
K = [(WD, 'Development tasks completed', 0, sum(1 for t in T if t['ws'] == WD), tcount(WD), 'Task Tracker', ''),
     (WD, 'Website issues resolved (audit rows assigned to S2, Completed)', 0, 'All Critical/High', f'=COUNTIFS({AUD}!H4:H200,"{DEV}",{AUD}!I4:I200,"Completed")', 'Technical SEO Audit tab', '6 dev issues open at Dec 28.'),
     (WD, 'Website updates completed (core/theme/plugins)', 'To Be Confirmed (DEV-01)', 'All approved updates', None, 'DEV-01 / DEV-07 update log', ''),
     (WD, 'Mobile performance – Home (Lighthouse lab)', 74, 90, None, 'Lighthouse mobile, median of 3 (DEV-02 / DEV-11)', 'Dec 28 lab result; DEV-02 re-measures on Jan 6.'),
     (WD, 'Mobile performance – Dallas page', 77, 90, None, 'Lighthouse mobile, median of 3', 'Dec 28: 76–78 over 3 runs.'),
     (WD, 'Mobile performance – Daily Campaigns page', 80, 90, None, 'Lighthouse mobile', 'Dec 28 lab result.'),
     (WD, 'Mobile LCP – Home (seconds)', 3.8, 2.5, None, 'Lighthouse mobile', 'Lower is better (variance negative = good).'),
     (WD, 'Core Web Vitals status (Search Console)', 'To Be Confirmed', 'Good (if enough field data)', None, 'Search Console → Core Web Vitals', 'New site may not have field data yet.'),
     (WD, 'Accessibility score – blog posts', 97, 100, None, 'Lighthouse (DEV-05, DEV-12)', 'Pages already 100 (Dec 28).'),
     (WD, 'QA rounds completed', 0, 2, f'=COUNTIFS({TT}!A2:A{N},"DEV-04",{TT}!H2:H{N},"Completed")+COUNTIFS({TT}!A2:A{N},"DEV-08",{TT}!H2:H{N},"Completed")', 'Task Tracker', ''),
     (WD, 'Deployments rolled back', 0, 0, None, 'Change log', 'Target is zero.'),
     (WS, 'SEO tasks completed', 0, sum(1 for t in T if t['ws'] == WS), tcount(WS), 'Task Tracker', ''),
     (WS, 'Technical SEO issues identified', 8, 'Full crawl done', f'=COUNTA({AUD}!B4:B200)', 'Technical SEO Audit tab', '8 known at Dec 28; SEO-01 adds more.'),
     (WS, 'Technical SEO issues resolved', 0, 'All Critical/High', f'=COUNTIF({AUD}!I4:I200,"Completed")', 'Technical SEO Audit tab', ''),
     (WS, 'Pages optimized (city pages + CTR pages)', 0, 6, None, 'SEO-06, SEO-22', ''),
     (WS, 'Keywords researched (Keywords Everywhere)', 1154, 'As needed', None, 'KE data files', 'Keywords checked through Dec 30, 2026 (KE credits left: 81,637).'),
     (WS, 'Keywords mapped to pages and tracked', f"=COUNTA('SEO Keyword Tracker'!A4:A200)", 'All mapped', None, 'SEO Keyword Tracker', ''),
     (WS, 'Blog posts published (total)', 10, 20, None, 'WordPress', '10 live on Dec 28.'),
     (WS, 'Tracked keywords in Google top 10', 0, 3, f"=COUNTIFS('SEO Keyword Tracker'!H4:H200,\"<=10\",'SEO Keyword Tracker'!H4:H200,\">0\")", 'SEO Keyword Tracker', 'Best at baseline: frisco billboards #11.8.'),
     (WS, 'Organic clicks (last 28 days)', 'To Be Confirmed (RP-01)', 'Above baseline', None, 'Search Console', ''),
     (WS, 'Organic impressions', '3,309 in the first 8 days (Dec 14–21)', 'Above baseline pace', None, 'Search Console', '28-day baseline added by RP-01.'),
     (WS, 'Average CTR', 'To Be Confirmed (RP-01)', 'Above baseline', None, 'Search Console', ''),
     (WS, 'Average position', 'To Be Confirmed (RP-01)', 'Improve', None, 'Search Console', ''),
     (WS, 'Indexed pages', 'To Be Confirmed (RP-01)', 'All public pages and posts', None, 'Search Console → Pages', ''),
     (WS, 'Referring domains (backlinks)', 'To Be Confirmed (SEO-14)', 'Baseline + quality opportunities listed', None, 'Search Console → Links', ''),
     (WS, 'Quote requests (GA4 generate_lead)', 'To Be Confirmed (RP-01)', 'Tracked monthly', None, 'GA4', ''),
     (WS, 'Get Pricing clicks (GA4 quote_click)', 'To Be Confirmed (tracking since Dec 28)', 'Tracked monthly', None, 'GA4', ''),
     (WM, 'Weekly reports completed', 0, 4, "=COUNTA('Weekly Reports'!H5:H8)", 'Weekly Reports tab', 'Counts weeks with achievements filled in.'),
     (WM, 'Monthly report completed', 0, 1, f'=COUNTIFS({TT}!A2:A{N},"RP-07",{TT}!H2:H{N},"Completed")', 'Task Tracker', ''),
     (WM, 'Daily checks completed', 0, sum(1 for t in T if t['id'].startswith('D-')), f'=COUNTIFS({TT}!A2:A{N},"D-*",{TT}!H2:H{N},"Completed")', 'Task Tracker', ''),
     (WM, 'KPI reporting completeness (actuals filled)', 0, '100%', None, 'This tab', 'Share of KPI rows with a sourced actual, counted by RP-07.'),
     (WM, 'Recommendations documented (weekly)', 0, 4, "=COUNTA('Weekly Reports'!J5:J8)", 'Weekly Reports tab', '')]
r = 4
for ws_, k, b, tg, act, src, note in K:
    for c, v in enumerate([ws_, k, b, tg, act, None, None, src, None, note], 1): kp.cell(r, c, v)
    kp.cell(r, 6, f'=IF(AND(ISNUMBER(E{r}),ISNUMBER(D{r})),E{r}-D{r},"")')
    kp.cell(r, 7, f'=IF(AND(ISNUMBER(E{r}),ISNUMBER(D{r}),D{r}<>0),E{r}/D{r},"")'); kp.cell(r, 7).number_format = '0%'
    kp.cell(r, 9).number_format = 'mmm d, yyyy'
    r += 1
kp_end = r - 1
body_style(kp, 4, kp_end, len(kc))
for rr in range(4, kp_end + 1): kp.cell(rr, 1).fill = fill(WSFILL[kp.cell(rr, 1).value]); kp.cell(rr, 2).font = F(bold=True)
kp.conditional_formatting.add(f'G4:G{kp_end}', FormulaRule(formula=['AND(ISNUMBER(G4),G4>=1)'], fill=fill('DCFCE7')))
kp.freeze_panes = 'C4'; kp.auto_filter.ref = f'A3:J{kp_end}'

# ====================== TAB 9: TASK TRACKER ======================
tt = wb.create_sheet('Task Tracker')
tcols = ['Task ID', 'Task name', 'Workstream', 'Assigned session', 'Priority', 'Start date (Taipei)', 'Deadline (Taipei)', 'Status', 'Dependencies', 'Deliverable',
         'Approval status', 'Completion date', 'Notes', 'Taipei time', 'Texas time', 'Approval required?', 'Overdue?']
header(tt, 1, tcols, [9, 40, 18, 22, 10, 14, 14, 18, 20, 36, 16, 14, 30, 30, 30, 11, 10])
r = 2
for t in T:
    vals = [t['id'], t['name'], t['ws'], t['ses'], t['pri'], t['start'].date(), t['start'].date(), 'Not Started', t['deps'], t['deliv'],
            'Approved' if t['appr'] else 'Not Required', None, 'Pre-approved by Jayce, Dec 30' if t['appr'] else '', t['tpe'], t['tx'], 'Yes' if t['appr'] else 'No',
            f'=IF(AND(G{r}<TODAY(),H{r}<>"Completed",H{r}<>"Cancelled"),"OVERDUE","")']
    for c, v in enumerate(vals, 1): tt.cell(r, c, v)
    for c in (6, 7, 12): tt.cell(r, c).number_format = 'ddd, mmm d, yyyy'
    r += 1
tt_end = r - 1
body_style(tt, 2, tt_end, len(tcols), height=45)
for rr in range(2, tt_end + 1): tt.cell(rr, 3).fill = fill(WSFILL[tt.cell(rr, 3).value]); tt.cell(rr, 1).font = F(bold=True)
dv_list(tt, STATUSES, f'H2:H{N}'); dv_list(tt, PRIORITIES, f'E2:E{N}'); dv_list(tt, APPROVALS, f'K2:K{N}')
status_cf(tt, 'H', 2, N)
tt.conditional_formatting.add(f'Q2:Q{N}', FormulaRule(formula=['$Q2="OVERDUE"'], fill=fill('FEE2E2'), font=Font(bold=True, color='B91C1C')))
for txt, colr in [('Pending Approval', 'FFEDD5'), ('Approved', 'DCFCE7'), ('Rejected', 'FEE2E2'), ('Changes Requested', 'FEF9C3')]:
    tt.conditional_formatting.add(f'K2:K{N}', FormulaRule(formula=[f'$K2="{txt}"'], fill=fill(colr)))
tt.freeze_panes = 'C2'; tt.auto_filter.ref = f'A1:Q{tt_end}'

# ====================== TAB 10: WEEKLY REPORTS ======================
wr = wb.create_sheet('Weekly Reports')
wcols = ['Reporting week', 'Tasks planned', 'Tasks completed', 'Pending tasks', 'Overdue tasks', 'Website development progress', 'SEO progress',
         'Key achievements', 'Blockers', 'Recommendations', "Next week's priorities", 'Report date / session']
title(wr, 'Weekly Reports', 'Counts are automatic from the Task Tracker. Text columns are written by the Reporting session (S4) every Friday, then reviewed by the Parent session.', len(wcols))
header(wr, 4, wcols, [22, 11, 11, 11, 11, 14, 12, 40, 32, 36, 36, 18])
WEEKS = [('Week 1: Jan 1–10', 1, 10, 'Fri, Jan 8 · 4:00 PM Taipei (RP-02)'), ('Week 2: Jan 11–17', 11, 17, 'Fri, Jan 15 · 4:00 PM Taipei (RP-03)'),
         ('Week 3: Jan 18–24', 18, 24, 'Fri, Jan 22 · 4:00 PM Taipei (RP-05)'), ('Week 4: Jan 25–31', 25, 31, 'Fri, Jan 29 · 11:30 AM Taipei (RP-06)')]
r = 5
for name, a, b, when in WEEKS:
    s, e = f'DATE(2027,1,{a})', f'DATE(2027,1,{b})'
    inw = f'{TT}!F2:F{N},">="&{s},{TT}!F2:F{N},"<="&{e}'
    vals = [name, f'=COUNTIFS({inw})', f'=COUNTIFS({inw},{TT}!H2:H{N},"Completed")', f'=COUNTIFS({inw},{TT}!H2:H{N},"<>Completed",{TT}!H2:H{N},"<>Cancelled")',
            f'=COUNTIFS({inw},{TT}!G2:G{N},"<"&TODAY(),{TT}!H2:H{N},"<>Completed",{TT}!H2:H{N},"<>Cancelled")',
            f'=IFERROR(COUNTIFS({inw},{TT}!C2:C{N},"{WD}",{TT}!H2:H{N},"Completed")/COUNTIFS({inw},{TT}!C2:C{N},"{WD}"),"—")',
            f'=IFERROR(COUNTIFS({inw},{TT}!C2:C{N},"{WS}",{TT}!H2:H{N},"Completed")/COUNTIFS({inw},{TT}!C2:C{N},"{WS}"),"—")',
            None, None, None, None, when]
    for c, v in enumerate(vals, 1): wr.cell(r, c, v)
    wr.cell(r, 6).number_format = wr.cell(r, 7).number_format = '0%'
    r += 1
body_style(wr, 5, 8, len(wcols), height=110)
for rr in range(5, 9): wr.cell(rr, 1).font = F(bold=True)
wr['A11'] = 'Each Friday report also covers: technical SEO issues identified and resolved (Technical SEO Audit tab), website improvements implemented, and ranking movement (from Jan 22).'
wr['A11'].font = F(italic=True, color='475569')
wr.freeze_panes = 'B5'

# ====================== TAB 11: DAILY COMMAND CENTER ======================
cc = wb.create_sheet('Daily Command Center')
for i, w in enumerate([9, 44, 18, 24, 10, 14, 14, 18, 38], 1): cc.column_dimensions[L(i)].width = w
title(cc, 'Daily Command Center', 'Open this every morning. It lists today\'s work, what\'s coming, what needs attention and what\'s done. Change the date in B4 to look at another day.', 9)
cc['A4'] = 'Date'; cc['A4'].font = F(bold=True); cc['B4'] = '=TODAY()'; cc['B4'].number_format = 'dddd, mmmm d, yyyy'; cc['B4'].font = F(bold=True, size=12, color=BLUE)
cc['C4'] = 'Formula =TODAY(). Set the file time zone to Taipei (File → Settings) so "today" matches your day.'; cc['C4'].font = F(italic=True, color='64748B')
H8 = ['Task ID', 'Task', 'Workstream', 'Session', 'Priority', 'Start date', 'Deadline', 'Status', 'Taipei time']
def section(row, label, color, formula, time_formula=None, empty='Nothing here', nrows=12):
    cc.cell(row, 1, label).font = F(size=12, bold=True, color=color)
    for i, h in enumerate(H8, 1):
        c = cc.cell(row + 1, i, h); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(color)
    cc.cell(row + 2, 1, f'=IFERROR(FILTER({TT}!A2:H{N},{formula}),"{empty}")')
    if time_formula is not False:
        cc.cell(row + 2, 9, f'=IFERROR(FILTER({TT}!N2:N{N},{formula}),"")')
    for rr in range(row + 2, row + 2 + nrows):
        cc.cell(rr, 6).number_format = cc.cell(rr, 7).number_format = 'ddd, mmm d'
        for c in range(1, 10): cc.cell(rr, c).alignment = wrap; cc.cell(rr, c).font = F()
    return row + 3 + nrows
ND = f'LEFT({TT}!A2:A{N},2)<>"D-"'
OPEN = f'{TT}!H2:H{N}<>"Completed",{TT}!H2:H{N}<>"Cancelled"'
row = 6
cc.cell(row, 1, 'TODAY').font = F(size=14, bold=True, color=NAVY); row += 1
row = section(row, 'Tasks scheduled today (website development, SEO, reporting – with session and time)', BLUE, f'{TT}!F2:F{N}=$B$4', empty='No tasks scheduled today', nrows=8)
row = section(row, 'Deadlines today (not completed)', BLUE, f'{TT}!G2:G{N}=$B$4,{OPEN}', empty='No open deadlines today', nrows=8)
cc.cell(row, 1, 'UPCOMING').font = F(size=14, bold=True, color=NAVY); row += 1
row = section(row, 'Tomorrow', LBLUE, f'{TT}!F2:F{N}=$B$4+1', empty='Nothing scheduled tomorrow', nrows=8)
row = section(row, 'Due within 7 days (excluding daily checks)', LBLUE, f'{TT}!G2:G{N}>$B$4,{TT}!G2:G{N}<=$B$4+7,{OPEN},{ND}', empty='Nothing due in the next 7 days', nrows=18)
cc.cell(row, 1, 'ATTENTION REQUIRED').font = F(size=14, bold=True, color='B91C1C'); row += 1
row = section(row, 'Overdue (deadline passed, not completed; daily checks not listed)', 'B91C1C', f'{TT}!A2:A{N}<>"",{TT}!G2:G{N}<$B$4,{OPEN},{ND}', empty='Nothing overdue', nrows=30)
row = section(row, 'Blocked', 'B91C1C', f'{TT}!H2:H{N}="Blocked"', empty='Nothing blocked', nrows=8)
row = section(row, 'Waiting for your approval / pending review', 'C2410C', f'({TT}!H2:H{N}="Waiting for Approval")+({TT}!H2:H{N}="Pending Review")', empty='Nothing waiting for approval', nrows=10)
cc.cell(row, 1, 'COMPLETED').font = F(size=14, bold=True, color='15803D'); row += 1
row = section(row, 'Completed today (deployed changes, SEO tasks, issues resolved, reports)', '15803D', f'{TT}!L2:L{N}=$B$4', empty='Nothing marked completed today (fill the Completion date in Task Tracker)', nrows=10)
cc.freeze_panes = 'A6'

# ====================== TAB 12: WEEKLY PLAN ======================
wp = wb.create_sheet('Weekly Plan')
wpc = ['Week', 'Main objectives', 'Website development priorities', 'SEO priorities', 'Important deliverables', 'Development deadlines', 'SEO implementation deadlines',
       'Testing and review', 'Reporting', 'Weekly performance review']
title(wp, 'Weekly Execution Plan – January 2027', 'Development and SEO are coordinated: page content changes happen after speed/QA work on the same page, and every change is measured before and after.', len(wpc))
header(wp, 3, wpc, [18, 36, 36, 36, 32, 24, 24, 30, 22, 24])
WPL = [('Week 1a: Jan 1–3', 'New Year holiday (Fri Jan 1) and weekend. No scheduled work.', '—', '—', '—', '—', '—', '—', '—', '—'),
       ('Week 1: Jan 4–10', 'Verified access and real baselines; Jamie\'s inputs requested; know every technical issue; fix the speed regression safely.',
        'Health/update review (DEV-01, Jan 5); speed baseline (DEV-02, Jan 6); LiteSpeed fix (DEV-03, Jan 6); full QA (DEV-04, Jan 7).',
        'Technical audit (SEO-01, Jan 5); llms.txt + indexing (SEO-02, Jan 6); city page drafts (SEO-03 Jan 7, SEO-04 Jan 8); Article 1 draft (SEO-05, Jan 4).',
        'Access checklist, KPI baselines, audit tab, speed table, 6 city drafts, Article 1 draft.', 'DEV-03 Jan 6 · DEV-04 Jan 7', 'SEO-02 Jan 6',
        'QA after LiteSpeed change; Jayce reviews city drafts and Article 1.', 'Daily checks; RP-02 Fri Jan 8, 4:00 PM Taipei', 'PM-03 Fri Jan 8, 5:30 PM Taipei'),
       ('Week 2: Jan 11–17', 'Turn approved drafts into live pages; protect redirects when the old site goes; start local and off-page SEO.',
        'Blog accessibility fixes (DEV-05, Jan 12); old site removal check (DEV-06, Jan 13, Texas morning); CDN evaluation (DEV-13, Jan 14).',
        'City pages live (SEO-06, Jan 11); Articles 1–4 (SEO-07/08/09/10/13); GBP (SEO-11) and citations (SEO-12) Jan 14; backlink research (SEO-14, Jan 15).',
        '6 updated city pages, 4 live articles, redirect test results, GBP change list, citation table, backlink baseline.', 'DEV-05 Jan 12 · DEV-06 Jan 13', 'SEO-06 Jan 11 · SEO-08 Jan 12 · SEO-13 Jan 15',
        'Live checks on every published page; redirect tests.', 'Daily checks; RP-03 Fri Jan 15', 'PM-04 Fri Jan 15'),
       ('Week 3: Jan 18–24', 'Safe updates, better conversions, first proof (case study), mid-month rankings.',
        'Updates at Texas midnight (DEV-07, Jan 18); full QA (DEV-08, Jan 19); conversion review (DEV-09, Jan 20); case study page (DEV-10, Jan 21).',
        'Articles 5–7 (SEO-15/16/17, publish SEO-19 Jan 22); outreach drafts (SEO-18, Jan 21).',
        'Update log, QA checklist, CRO recommendations, case study draft, 3 live articles, outreach drafts, rankings.', 'DEV-07 Jan 18 · DEV-08 Jan 19', 'SEO-19 Jan 22',
        'Post-update QA; Jayce reviews CRO mockups and case study.', 'Daily checks; RP-04 rankings + RP-05 Fri Jan 22', 'PM-05 Fri Jan 22'),
       ('Week 4: Jan 25–31', 'Measure the results, verify fixes, finish content, report the month and plan February.',
        'Speed re-test (DEV-11, Jan 25); accessibility pass (DEV-12, Jan 27).',
        'Articles 8–10 (SEO-20/21/23, publish SEO-26 Jan 29); CTR review (SEO-22, Jan 26); verification re-crawl + schema (SEO-24, Jan 28); AI visibility (SEO-25, Jan 28).',
        'Before/after speed table, verified audit tab, 3 live articles, month-end report, February priorities.', 'DEV-11 Jan 25 · DEV-12 Jan 27', 'SEO-22 Jan 26 · SEO-26 Jan 29',
        'Re-crawl verifies every fix; Jayce approves the monthly report.', 'RP-06 + RP-07 Fri Jan 29 (final numbers Feb 2)', 'PM-06 Feb priorities Jan 28')]
r = 4
for row_ in WPL:
    for c, v in enumerate(row_, 1): wp.cell(r, c, v)
    r += 1
body_style(wp, 4, r - 1, len(wpc), height=120)
for rr in range(4, r): wp.cell(rr, 1).font = F(bold=True)
wp.freeze_panes = 'B4'

# ====================== TAB 13: GUIDE & APPROVALS ======================
g = wb.create_sheet('Guide & Approvals')
g.column_dimensions['A'].width = 34; g.column_dimensions['B'].width = 110
title(g, 'How to use this planner, approvals, statuses and time zones', 'Separate MOD Media file for January 2027. Not linked to December or other projects.', 2)
G = [('HOW TO USE IT EVERY DAY', None),
     ('1. Morning', 'Open Daily Command Center: see today\'s tasks, session, Taipei/Texas time and anything overdue, blocked or waiting for you.'),
     ('2. Run a task', 'Open the Master Execution Calendar, copy the CLAUDE EXECUTION PROMPT for the task, paste it into the assigned session (S2, S3 or S4).'),
     ('3. Record progress', 'In Task Tracker only: Status, Approval status, Completion date, Notes. All other tabs update from it.'),
     ('4. Approvals', 'When a session delivers something that needs approval, its status becomes "Waiting for Approval". Approve or request changes in the Approval status column.'),
     ('5. Friday', 'Reporting session fills Weekly Reports; Parent session reviews and reschedules.'),
     ('One-time setting', 'File → Settings → Time zone → "(GMT+08:00) Taipei". Without it, "today" may follow US time and the Command Center shows the wrong day.'),
     ('APPROVAL WORKFLOW', None),
     ('Needs approval', 'Redesigns, major layout changes, production deployments, plugin changes or updates, functionality changes, technical SEO implementations, URL and redirect changes, major content changes, publishing, schema changes, emails to Jamie or outreach.'),
     ('Steps', '1 Task created → 2 Research/development done → 3 Deliverable submitted (status: Waiting for Approval) → 4 Reviewed by Jayce → 5 Approved or Changes Requested → 6 Implemented/deployed → 7 Tested and verified → 8 Completed.'),
     ('Pre-approval (Dec 30, 2026)', 'Jayce pre-approved all 34 approval-gated tasks. Sessions go ahead without waiting, except: a fact Jamie has not confirmed, a failed test (roll back), work beyond the task\'s scope, or an email to Jamie or a third party (Jayce sees the final text first). Every change is still backed up, tested and reported.'),
     ('Rule', 'A draft or recommendation is never "Completed". Completed = implemented, tested and verified (or, for reports, delivered and approved).'),
     ('STATUS DEFINITIONS', None),
     ('Task status', 'Not Started · In Progress · Pending Review · Waiting for Approval · Blocked · Completed · Overdue · Cancelled. (The Overdue? column flags late tasks automatically.)'),
     ('Priority', 'Critical (blocks other work or risks the site) · High · Medium · Low.'),
     ('Approval status', 'Not Required · Pending Approval (approval will be needed) · Approved · Rejected · Changes Requested.'),
     ('Development stages', 'Planned → In Development → Testing → Pending Approval → Approved → Deployed → Verified → Completed (Website Development tab).'),
     ('SEO stages', 'Planned → Audited → Recommended → Approved → Implemented → Verified → Monitoring → Completed (SEO Roadmap tab).'),
     ('Colors', 'Blue = Website Development · Purple = SEO · Slate = Management & Reporting · Green = Completed · Yellow = In Progress · Red = Overdue/Blocked/Critical · Orange = Waiting for review/approval.'),
     ('TIME ZONES (JANUARY 2027)', None),
     ('Rule', 'Taipei = UTC+8. Texas = Central Standard Time (CST, UTC−6). Taipei is 14 hours ahead. No daylight saving change in January (US DST starts Mar 14, 2027).'),
     ('Taipei 8:30 AM', 'Texas 6:30 PM the previous day (daily check)'),
     ('Taipei 9:00 AM', 'Texas 7:00 PM the previous day (main work block starts)'),
     ('Taipei 2:00 PM', 'Texas 12:00 AM (midnight) – used for plugin updates (low traffic)'),
     ('Taipei 5:00 PM', 'Texas 3:00 AM'),
     ('Taipei 10:00 PM', 'Texas 8:00 AM same day – used for anything with Jamie (Texas business hours start)'),
     ('Taipei 11:00 PM–7:00 AM', 'Texas 9:00 AM–5:00 PM business hours'),
     ('US holidays', 'Jan 1 New Year\'s Day; Jan 18 Martin Luther King Jr. Day (Jamie may reply slower).'),
     ('PARENT SESSION REPORT FORMAT', None),
     ('Every child session uses', REPORT),
     ('ACCESS CHECKLIST (filled in PM-01)', None),
     ('WordPress REST API', 'To Be Confirmed on Jan 4'), ('Search Console', 'To Be Confirmed on Jan 4'), ('GA4', 'To Be Confirmed on Jan 4'),
     ('Keywords Everywhere', 'To Be Confirmed on Jan 4'), ('PageSpeed Insights API', 'Free daily quota was used up on Dec 28; Lighthouse runs locally instead'),
     ('Google Business Profile', 'Waiting on Jamie (PM-02)'), ('Hostinger panel / WP admin', 'Jayce only (LiteSpeed settings, File Manager, backups)'),
     ('DATA SOURCES', None),
     ('Keyword volumes', 'Keywords Everywhere, US searches per month, December 2026.'),
     ('Baseline positions', 'Google Search Console average position, Dec 14–21, 2026 (city pages); Keywords Everywhere SERP check Dec 22 (Home keywords).'),
     ('Speed', 'Lighthouse 13 mobile lab tests, Dec 28, 2026.'),
     ('Not included', 'Social media, ads, email marketing and other non-website marketing (out of scope).')]
r = 4
for k, v in G:
    if v is None:
        c = g.cell(r, 1, k); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(BLUE); g.cell(r, 2).fill = fill(BLUE)
    else:
        g.cell(r, 1, k).font = F(bold=True); g.cell(r, 2, v).font = F(); g.cell(r, 2).alignment = wrap
        g.cell(r, 1).alignment = wrap
        if '\n' in v: g.row_dimensions[r].height = 190
    r += 1

wb.save('./MOD-Media-January-2027-Website-Development-SEO-Planner.xlsx')
print('tasks', len(T), 'dev', sum(1 for t in T if t['ws'] == WD), 'seo', sum(1 for t in T if t['ws'] == WS), 'mgmt', sum(1 for t in T if t['ws'] == WM))
