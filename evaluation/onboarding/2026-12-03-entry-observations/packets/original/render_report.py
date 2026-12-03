"""Render the packet without changing original images. Requires ReportLab and Pillow."""
from pathlib import Path
import json, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4

ROOT=Path(__file__).resolve().parent
fontdir=Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('DejaVu',str(fontdir/'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('DejaVu-Bold',str(fontdir/'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('DejaVu',normal='DejaVu',bold='DejaVu-Bold',italic='DejaVu',boldItalic='DejaVu-Bold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Text',fontName='DejaVu',fontSize=10,leading=15,spaceAfter=10,wordWrap='LTR'))
styles.add(ParagraphStyle(name='TitleMMC',fontName='DejaVu-Bold',fontSize=26,leading=32,textColor=colors.HexColor('#332235'),spaceAfter=20))
styles.add(ParagraphStyle(name='HeadMMC',fontName='DejaVu-Bold',fontSize=15,leading=21,spaceBefore=12,spaceAfter=10,keepWithNext=True))
styles.add(ParagraphStyle(name='SmallMMC',fontName='DejaVu',fontSize=8,leading=12,spaceAfter=8,splitLongWords=True))
styles.add(ParagraphStyle(name='PromptMMC',fontName='DejaVu',fontSize=8.5,leading=13,spaceAfter=10,backColor=colors.HexColor('#f5eff3'),borderPadding=8,splitLongWords=True))

def para(text,style='Text'):
    return Paragraph(html.escape(text).replace('\n','<br/>'),styles[style])

def footer(canvas,doc):
    canvas.saveState();canvas.setFont('DejaVu',8);canvas.setFillColor(colors.HexColor('#645667'))
    canvas.drawString(40,23,'Maiden, Mother, and Crone · Exploratory record · Draft 0.1')
    canvas.drawRightString(A4[0]-40,23,str(doc.page));canvas.restoreState()

def build():
    story=[]
    story.extend([para('Maiden, Mother,\nand Crone','TitleMMC'),para('A human-directed observation of team recovery and role onboarding','HeadMMC'),para('Mitchell D. McPhetridge\nHuman operator and project author\n\nOutside\nAI-assisted observer and compiler'),para('December 3, 2026 · Draft 0.1'),para('Includes every supplied screenshot, exact source pins, public read-only role prompts, help indexes and a separately planned Google repeat. The original image bytes are retained in the accompanying packet.','SmallMMC'),PageBreak()])
    for section in json.loads((ROOT/'report-sections.json').read_text()):
        story += [para(section['heading'],'HeadMMC'),para(section['text'])]
    story += [PageBreak(),para('How to inspect the packet','HeadMMC'),para('Open index.html for a zoomable offline evidence atlas. images.json maps each image to its original supplied filename, visible clock, SHA-256 and caption. pins.json holds immutable Git source links. sources/ contains the fetched report text and separately labelled prior observer receipts. prompts/ and help/ are public read-only startup material. google-repeat/ is the future, unrun plan. Run python verify.py to check the frozen file inventory; that verifies packaging, not the truth of screenshot contents or onboarding success.')]
    pins=json.loads((ROOT/'pins.json').read_text())
    story += [para('Exact source pins','HeadMMC')]
    for key,p in pins.items():
        story += [para(key+' · '+p['meaning'],'HeadMMC'),para('Commit: '+p['commit'],'SmallMMC')]
        for field in ['path','freeze','archive_sha256','score_sha256','sha256']:
            if field in p: story.append(para(field+': '+p[field],'SmallMMC'))
        if 'url' in p:
            url=html.escape(p['url'],quote=True)
            story.append(Paragraph('<link href="'+url+'" color="#743753">Open immutable source</link>',styles['SmallMMC']))
    story += [PageBreak(),para('Evidence atlas','TitleMMC'),para('Capture-clock order is shown within the main sequence. The first three fresh-session images arrived in a different order: 12:28, 12:29, then 12:27. Prior context and observer screens are not counted as fresh-role trials. Local iPad clocks do not display a timezone. Message timestamps and displayed “Worked for” durations are separately described where material.')]
    for x in json.loads((ROOT/'images.json').read_text()):
        story += [PageBreak(),para(x['id']+' · '+x['title'],'HeadMMC'),para(x['visible_clock']+' · '+x['visible_day']+' · '+x['kind'],'SmallMMC')]
        w,h=x['dimensions']; width=510; height=width*h/w
        if height>460: height=460;width=height*w/h
        story.append(Image(str(ROOT/x['file']),width=width,height=height))
        story += [Spacer(1,10),para(x['observation']),para('Limit: '+x['limit'],'SmallMMC'),para('SHA-256: '+x['sha256'],'SmallMMC')]
        if x['pins']: story.append(para('Source-pin keys: '+', '.join(x['pins']),'SmallMMC'))
    story += [PageBreak(),para('Public read-only setup','TitleMMC'),para('These prompts are a prepared variant for outsiders without repository write access. They are not the original human’s exact prompts and have not been run as a new trial. Save first returns and record help. Each role can teach its use and draft the other two prompts for manual relay. The operator opens the new chats; role names do not create permissions.')]
    for name in ['betty','al','outside']:
        story += [PageBreak(),para(name.title()+' startup prompt','HeadMMC')]
        for block in (ROOT/f'prompts/{name}.txt').read_text().split('\n\n'):
            if block.strip(): story.append(para(block,'PromptMMC'))
        story += [para(name.title()+' help index','HeadMMC')]
        for block in (ROOT/f'help/{name}.md').read_text().split('\n\n')[1:]:
            if block.strip(): story.append(para(block))
    story += [PageBreak(),para('Google repeat · exact prompt','HeadMMC'),para((ROOT/'google-repeat/prompt.txt').read_text().strip(),'PromptMMC'),para('The prepared plan is for December 4 near the same time, with the requested reminder at 1:28 PM Eastern. Preserve G01 unchanged. Record the first reply, actual time, claimed full revision, then-live main and any changed conditions. Search/crawler lag remains an unverified hypothesis. A newer returned revision establishes advancement between samples, not a general update rate.')]
    SimpleDocTemplate(str(ROOT/'REPORT.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=42,title='Maiden, Mother, and Crone',author='Mitchell D. McPhetridge; Outside assisted compilation').build(story,onFirstPage=footer,onLaterPages=footer)

if __name__=='__main__': build()
