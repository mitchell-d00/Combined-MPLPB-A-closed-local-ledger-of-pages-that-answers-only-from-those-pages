"""Render the adjacent paper with ReportLab. No network or model calls."""
import html
import re
import os
from datetime import datetime, timezone
from pathlib import Path
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, PageBreak, KeepTogether

os.environ.setdefault('SOURCE_DATE_EPOCH', str(int(datetime(2026,12,9,tzinfo=timezone.utc).timestamp())))
rl_config.invariant=1
base=Path(__file__).resolve().parent
font=Path('/usr/share/fonts/truetype/dejavu')
for name,file in [('Body','DejaVuSerif.ttf'),('BodyBold','DejaVuSerif-Bold.ttf'),('BodyItalic','DejaVuSerif-Italic.ttf'),('Sans','DejaVuSans.ttf'),('SansBold','DejaVuSans-Bold.ttf'),('Mono','DejaVuSansMono.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(font/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBold')
blue=colors.HexColor('#203c58');gray=colors.HexColor('#53616c')
styles={
 'body':ParagraphStyle('body',fontName='Body',fontSize=10.1,leading=14.8,spaceAfter=9,splitLongWords=True),
 'title':ParagraphStyle('title',fontName='SansBold',fontSize=23,leading=29,textColor=blue,spaceAfter=13),
 'subtitle':ParagraphStyle('subtitle',fontName='Sans',fontSize=12.3,leading=17,textColor=gray,spaceAfter=16),
 'h2':ParagraphStyle('h2',fontName='SansBold',fontSize=13.2,leading=18,textColor=blue,spaceBefore=16,spaceAfter=9,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='SansBold',fontSize=10.8,leading=15,textColor=blue,spaceBefore=10,spaceAfter=7,keepWithNext=True),
 'table':ParagraphStyle('table',fontName='Sans',fontSize=8.6,leading=12,spaceAfter=1,splitLongWords=True),
 'prompt':ParagraphStyle('prompt',fontName='Body',fontSize=9.1,leading=13.3,spaceAfter=8,leftIndent=11,borderPadding=4),
 'ref':ParagraphStyle('ref',fontName='Body',fontSize=9.1,leading=12.5,spaceAfter=7,splitLongWords=True),
}
def inline(text):
 pieces=[];last=0
 for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)]+)\)',text):
  pieces.append(html.escape(text[last:m.start()]));pieces.append('<link href="'+html.escape(m[2],quote=True)+'" color="#204f78"><u>'+html.escape(m[1])+'</u></link>');last=m.end()
 pieces.append(html.escape(text[last:]));out=''.join(pieces)
 out=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',out)
 out=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',out)
 out=re.sub(r'`([^`]+)`',r'<font face="Mono" size="8.2">\1</font>',out)
 return out.replace('  \n','<br/>').replace('\n',' ')
source=(base/'Nabu_Is_a_Map_Not_a_Courtroom.md').read_text()
assert '{{EXACT_PROMPT}}' not in source and '{{SHIP_RECEIPT}}' not in source
lines=source.splitlines();story=[];i=0;in_prompt=False;in_refs=False
while i<len(lines):
 line=lines[i]
 if not line.strip():i+=1;continue
 if line == '## Conclusion':
  block=[Paragraph('Conclusion',styles['h2'])];i+=1
  while i<len(lines) and not lines[i].startswith('## '):
   if not lines[i].strip():i+=1;continue
   para=[]
   while i<len(lines) and lines[i].strip() and not lines[i].startswith('## '):para.append(lines[i]);i+=1
   block.append(Paragraph(inline('\n'.join(para)),styles['body']))
  story.append(KeepTogether(block));continue
 if line.startswith('# '):story.append(Paragraph(inline(line[2:]),styles['title']));i+=1;continue
 if line.startswith('## ') or line.startswith('### '):
  level=3 if line.startswith('### ') else 2;text=line[level+1:]
  if text.startswith('Appendix A.') or text.startswith('Appendix B.'):story.append(PageBreak())
  in_prompt=text.startswith('Appendix A.') or (in_prompt and not text.startswith('Appendix B.'))
  if text.startswith('Appendix B.'):in_refs=True
  style='subtitle' if i<4 else ('h3' if level==3 else 'h2')
  story.append(Paragraph(inline(text),styles[style]));i+=1;continue
 if line.startswith('|'):
  rows=[]
  while i<len(lines) and lines[i].startswith('|'):
   cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
   if not all(re.fullmatch(r'[-: ]+',c) for c in cells):rows.append([Paragraph(inline(c),styles['table']) for c in cells])
   i+=1
  widths=[108,190,197] if len(rows[0])==3 else [495/len(rows[0])]*len(rows[0])
  table=LongTable(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
  table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eef3')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),0.7,blue),('LINEBELOW',(0,1),(-1,-1),0.3,colors.HexColor('#d5dde4')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
  story.extend([table,Spacer(1,10)]);continue
 para=[]
 while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|')):
  para.append(lines[i]);i+=1
 rendered='<br/>'.join(inline(s) for s in para) if in_prompt else inline('\n'.join(para))
 story.append(Paragraph(rendered,styles['prompt' if in_prompt else 'ref' if in_refs else 'body']))
def page(canvas,doc):
 canvas.saveState();w,h=A4
 canvas.setFont('Sans',8);canvas.setFillColor(gray)
 canvas.drawString(50,h-29,'Nabu Is a Map, Not a Courtroom · Empirical revision 1.1')
 canvas.drawRightString(w-50,27,str(doc.page));canvas.restoreState()
doc=SimpleDocTemplate(str(base/'Nabu_Is_a_Map_Not_a_Courtroom_v1.1.pdf'),pagesize=A4,rightMargin=50,leftMargin=50,topMargin=50,bottomMargin=47,title='Nabu Is a Map, Not a Courtroom',author='Mitchell D. McPhetridge',subject='Public evidence recovery, retained failures, and a separately tested sandbox diagnosis')
doc.build(story,onFirstPage=page,onLaterPages=page)
print(base/'Nabu_Is_a_Map_Not_a_Courtroom_v1.1.pdf')
