"""Render the local milestone supplement; original images are never edited."""
from pathlib import Path
import json,html
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Image
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4

ROOT=Path(__file__).resolve().parent
font=Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('MDejaVu',str(font/'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('MDejaVuBold',str(font/'DejaVuSans-Bold.ttf')))
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='MTitle',fontName='MDejaVuBold',fontSize=24,leading=30,spaceAfter=18))
styles.add(ParagraphStyle(name='MHead',fontName='MDejaVuBold',fontSize=14,leading=20,spaceAfter=10,spaceBefore=12,keepWithNext=True))
styles.add(ParagraphStyle(name='MBody',fontName='MDejaVu',fontSize=10,leading=15,spaceAfter=10,splitLongWords=True))
styles.add(ParagraphStyle(name='MSmall',fontName='MDejaVu',fontSize=8,leading=12,spaceAfter=8,splitLongWords=True))
def p(text,kind='MBody'):
    # Citation-chip glyphs are display placeholders. The source transcript is unchanged.
    text=text.replace('\ufffc','[citation chip]').replace('\u2060','')
    return Paragraph(html.escape(text).replace('\n','<br/>'),styles[kind])
def foot(canvas,doc):
    canvas.saveState();canvas.setFont('MDejaVu',8)
    canvas.drawString(42,23,'Maiden, Mother, and Crone · Human onboarding supplement · December 3, 2026')
    canvas.drawRightString(A4[0]-42,23,str(doc.page));canvas.restoreState()

def build():
    story=[p('Maiden, Mother,\nand Crone','MTitle'),p('Human onboarding and initiation\nwith a small prompt','MHead'),p('December 3, 2026 · Exploratory milestone supplement'),p('Mitchell D. McPhetridge — project author and human operator\nOutside — AI-assisted observer and compiler'),p('Two human participants besides Mitchell. Four distinct observed entry cases. Eleven original images. This local supplement preserves the original v0.1 report and its first results.','MSmall'),PageBreak()]
    for title,text in json.loads((ROOT/'sections.json').read_text()):
        story += [p(title,'MHead'),p(text)]
    story += [PageBreak(),p('Pinned sources','MTitle'),p('These are the observer’s corroborating source links. The original assistant citation-chip destinations were not exported in the supplied text.')]
    for name,v in json.loads((ROOT/'pins.json').read_text()).items():
        story += [p(name.replace('_',' '),'MHead')]
        for key,value in v.items():
            if key!='url':story.append(p(key+': '+str(value),'MSmall'))
        url=html.escape(v['url'],quote=True)
        story.append(Paragraph('<link href="'+url+'" color="#733750">Open source</link>',styles['MSmall']))
    for case,name,files in [('anna','Anna: starting prompt and returned answer',['preflight/prompt.txt','first-return.txt']),('neighbor','Neighbor: prompt forms and state report',['state-report.txt'])]:
        story += [PageBreak(),p(name,'MTitle')]
        if case=='neighbor':story += [p('Initial form: Hi Al + repository attachment.\nRevised form: Hi Al report state + repository attachment.\nWhether this was an edit or a separate chat is not established.')]
        for filename in files:
            story.append(p(filename,'MHead'))
            for block in (ROOT/'cases'/case/filename).read_text().split('\n\n'):
                if block.strip():story.append(p(block))
    story += [PageBreak(),p('Evidence atlas','MTitle'),p('Original image bytes are preserved in the local packet. The Messenger captures contain personal conversation and unrelated sidebar content; no originals in this supplement have been published to GitHub or Nabu. Clock times and UI durations retain their separate meanings.')]
    for image in json.loads((ROOT/'atlas.json').read_text()):
        story += [PageBreak(),p(image['id']+' · '+image['title'],'MHead')]
        clock=image.get('visible_local_clock') or image.get('visible_local_clock')
        if clock:story.append(p('Visible local clock: '+clock,'MSmall'))
        w,h=image['dimensions'];height=min(450,510*h/w);width=height*w/h
        story += [Image(str(ROOT/image['packet_file']),width=width,height=height),Spacer(1,10),p(image['caption']),p('SHA-256: '+image['sha256'],'MSmall')]
    story += [PageBreak(),p('The next small observation','MHead'),p('The proposed shared-iPad test is not yet run. Keep one unchanged prompt, a new chat per participant, the first return and any coaching. Record that the device/account is shared. Pressing Send demonstrates launch; an optional human explanation of what the helper can do adds a separate comprehension observation.'),p('The direct-repository Google repeat is scheduled for December 4 at 1:28 PM Eastern. Preserve the exact original prompt and first result. Record account/Incognito conditions and compare the claimed revision with then-live main. Keep the website-address variant separate.'),p('Minimal human initiation is the milestone here. Retrieval, live-state correctness, authorized effects and recovery remain separately inspectable responsibilities.')]
    SimpleDocTemplate(str(ROOT/'Maiden-Mother-Crone-Onboarding-Milestone.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=42,title='Maiden, Mother, and Crone: Human onboarding with a small prompt',author='Mitchell D. McPhetridge; Outside assisted compilation').build(story,onFirstPage=foot,onLaterPages=foot)
if __name__=='__main__':build()
