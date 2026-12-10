#!/usr/bin/env python3
"""Render the educational companion from its canonical structured manuscript.

Run via tools/research_publication.py after the papers have rendered.
The neighboring figures.py supplies precise vector diagrams. No network calls.
"""
from __future__ import annotations
import html, json, os, re, sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
    Spacer, PageBreak, CondPageBreak, KeepTogether, Table, TableStyle, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents
from urllib.parse import quote
from figures import attach_examples, draw_diagram, CAPTIONS

PW, PH = letter
INK = colors.HexColor('#17334A')
TEXT = colors.HexColor('#263A49')
MUTED = colors.HexColor('#536674')
TEAL = colors.HexColor('#087F8C')
PURPLE = colors.HexColor('#7051A3')
AMBER = colors.HexColor('#B16B20')
CORAL = colors.HexColor('#C9544D')
PALE = colors.HexColor('#EDF5F6')
GRAY = colors.HexColor('#F1F4F7')
PART_COLORS = {'I':TEAL, 'II':PURPLE, 'III':AMBER, 'IV':TEAL, 'A':INK}
W = 512
TOKENS={}

def register_fonts():
    root=Path(__file__).resolve().parent
    chosen=root/'fonts'
    for name,fn in [('GuideSans','NotoSans-Regular.ttf'),('GuideSans-Bold','NotoSans-Bold.ttf'),
                    ('GuideSans-Italic','NotoSans-Italic.ttf'),('GuideSans-BoldItalic','NotoSans-BoldItalic.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(chosen/fn)))
    pdfmetrics.registerFontFamily('GuideSans',normal='GuideSans',bold='GuideSans-Bold',italic='GuideSans-Italic',boldItalic='GuideSans-BoldItalic')

def norm(s):
    s=str(s)
    for key,value in TOKENS.items():s=s.replace(key,str(value))
    return s.replace('\u2011','-').replace('\u2013','-').replace('\u2014',' - ').replace('\u00a0',' ')

def rich(s):
    s=html.escape(norm(s),quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    return s

def styles():
    return {
      'body':ParagraphStyle('body',fontName='GuideSans',fontSize=10.6,leading=15.5,textColor=TEXT,spaceAfter=8,allowWidows=0,allowOrphans=0),
      'small':ParagraphStyle('small',fontName='GuideSans',fontSize=8.7,leading=12.3,textColor=MUTED,spaceAfter=6),
      'source':ParagraphStyle('source',fontName='GuideSans',fontSize=8.7,leading=12.2,textColor=MUTED,spaceAfter=13),
      'story':ParagraphStyle('story',fontName='GuideSans',fontSize=10.8,leading=16.1,textColor=INK,spaceAfter=0),
      'h1':ParagraphStyle('h1',fontName='GuideSans-Bold',fontSize=24,leading=29,textColor=INK,spaceBefore=3,spaceAfter=12,keepWithNext=True),
      'h2':ParagraphStyle('h2',fontName='GuideSans-Bold',fontSize=20.5,leading=25,textColor=INK,spaceBefore=5,spaceAfter=9,keepWithNext=True),
      'h3':ParagraphStyle('h3',fontName='GuideSans-Bold',fontSize=12.2,leading=16,textColor=INK,spaceBefore=10,spaceAfter=6,keepWithNext=True),
      'eyebrow':ParagraphStyle('eyebrow',fontName='GuideSans-Bold',fontSize=8.6,leading=12,textColor=TEAL,spaceAfter=6,keepWithNext=True),
      'caption':ParagraphStyle('caption',fontName='GuideSans',fontSize=8.5,leading=12,textColor=MUTED,spaceBefore=4,spaceAfter=13),
      'bridge':ParagraphStyle('bridge',fontName='GuideSans-Italic',fontSize=10,leading=14.5,textColor=MUTED,spaceBefore=3,spaceAfter=17),
      'box':ParagraphStyle('box',fontName='GuideSans',fontSize=10.3,leading=15,textColor=TEXT,spaceAfter=0),
      'boxhead':ParagraphStyle('boxhead',fontName='GuideSans-Bold',fontSize=9,leading=12,textColor=TEAL,spaceAfter=5),
      'table':ParagraphStyle('table',fontName='GuideSans',fontSize=9,leading=12.5,textColor=TEXT),
      'tablehead':ParagraphStyle('tablehead',fontName='GuideSans-Bold',fontSize=9,leading=12.5,textColor=colors.white),
      'toc0':ParagraphStyle('toc0',fontName='GuideSans-Bold',fontSize=10.4,leading=15.7,textColor=INK,spaceBefore=9,spaceAfter=0),
      'toc1':ParagraphStyle('toc1',fontName='GuideSans',fontSize=9.4,leading=14,leftIndent=12,firstLineIndent=0,textColor=TEXT,spaceBefore=2,spaceAfter=0),
    }

S={}
def p(text,style='body'):
    return Paragraph(rich(text).replace('\n','<br/>'),S[style])

def panel(title,text,color=TEAL,bg=PALE):
    hs=ParagraphStyle('panelhead',parent=S['boxhead'],textColor=color)
    content=[Paragraph(rich(title),hs),p(text,'box')]
    t=Table([[content]],colWidths=[W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),.3,colors.HexColor('#D9E5EA')),
        ('LINEBEFORE',(0,0),(0,-1),3,color),('LEFTPADDING',(0,0),(-1,-1),13),('RIGHTPADDING',(0,0),(-1,-1),13),
        ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),11)]))
    return [t,Spacer(1,10)]

def heading(text,key,level=0,part=None):
    obj=p(text,'h1' if level==0 else 'h2')
    obj._nav=(level,norm(text),key)
    obj._part=part
    return obj

class Diagram(Flowable):
    def __init__(self,kind,height=174):
        super().__init__(); self.kind=kind; self.width=W; self.height=height
    def draw(self):
        self.canv.saveState()
        draw_diagram(self.canv,self.kind,0,0,self.width,self.height)
        self.canv.restoreState()

class GuideDoc(BaseDocTemplate):
    def __init__(self,path,content):
        super().__init__(str(path),pagesize=letter,rightMargin=44,leftMargin=44,topMargin=45,bottomMargin=43,
                         title=content['editorial']['title'],author=content['editorial']['author'],
                         subject='Illustrated plain-language companion to mathematical research papers',
                         pageCompression=1,allowSplitting=1)
        self.content=content; self.part_label='START HERE'; self.part_id='A'; self.nav_pages={}
        frame=Frame(44,43,524,704,id='normal',leftPadding=6,rightPadding=6,topPadding=5,bottomPadding=5)
        self.addPageTemplates(PageTemplate(id='normal',frames=frame,onPage=self.page_start,onPageEnd=self.page_end))

    def page_start(self,c,doc):
        if doc.page==1: self.cover(c)

    def cover(self,c):
        ed=self.content['editorial']; c.saveState()
        c.setFillColor(INK);c.rect(0,0,PW,PH,stroke=0,fill=1)
        c.setFillColor(colors.HexColor('#7CD3D6'));c.setFont('GuideSans-Bold',10)
        c.drawString(49,739,'THE DIVINE BLUEPRINT  /  EXPLANATORY COMPANION')
        c.setFillColor(colors.white);c.setFont('GuideSans-Bold',49)
        c.drawString(46,661,'TLDR-ELI5')
        c.setFont('GuideSans',20);c.drawString(49,619,'The rules. The motion. The observer.')
        st=ParagraphStyle('cover',fontName='GuideSans',fontSize=13,leading=20,textColor=colors.HexColor('#DCE9EF'))
        pp=Paragraph(f'A visual guide to {len(self.content["sources"])} research drafts.<br/>Every original formula. Clear pictures. Consequences you can follow.',st)
        _,hh=pp.wrap(490,200);pp.drawOn(c,49,566-hh)
        palette=['#70CDD1','#BAA8E4','#EDC488']
        for i,part in enumerate(ed['parts']):
            n,title,desc=f'{i+1:02d}',part['subtitle'].upper(),part['title']
            col=colors.HexColor(palette[i%len(palette)])
            yy=455-i*245/max(1,len(ed['parts'])-1)
            c.setFillColor(col);c.setFont('GuideSans-Bold',23);c.drawString(49,yy,n)
            c.setFont('GuideSans-Bold',10);c.drawString(94,yy+4,title)
            c.setFillColor(colors.HexColor('#DCE9EF'));c.setFont('GuideSans',9.3);c.drawString(94,yy-15,desc)
        c.setStrokeColor(colors.HexColor('#527083'));c.setLineWidth(.6);c.line(49,183,563,183)
        c.setFillColor(colors.white);c.setFont('GuideSans',11);c.drawString(49,153,'Companion to the research of')
        c.setFont('GuideSans-Bold',16);c.drawString(49,128,'James Robert (Jamey) Austin')
        c.setFillColor(colors.HexColor('#BED1DD'));c.setFont('GuideSans',9)
        c.drawString(49,88,'  |  '.join(e['edition'] for e in self.content['sources']))
        c.drawString(49,68,ed['version']+'  |  '+ed['date'])
        c.drawString(49,48,'Prepared with AI assistance for author review. Research explanations, not new measurements.')
        c.restoreState()

    def page_end(self,c,doc):
        if doc.page==1:return
        c.saveState();col=PART_COLORS.get(self.part_id,INK)
        c.setFillColor(col);c.rect(0,PH-9,PW,9,fill=1,stroke=0)
        c.setFont('GuideSans-Bold',8);c.drawString(50,PH-29,'TLDR-ELI5')
        c.setFont('GuideSans',8);c.setFillColor(MUTED);c.drawRightString(PW-50,PH-29,self.part_label)
        c.setStrokeColor(colors.HexColor('#DAE3E8'));c.setLineWidth(.4);c.line(50,33,PW-50,33)
        c.setFont('GuideSans',7.5);c.drawString(50,20,self.content['editorial']['version']+'  |  '+self.content['editorial']['date'])
        c.setFont('GuideSans-Bold',8.5);c.drawRightString(PW-50,20,str(doc.page))
        c.restoreState()

    def afterFlowable(self,f):
        if getattr(f,'_part',None):
            self.part_id,self.part_label=f._part
        if hasattr(f,'_nav'):
            level,text,key=f._nav
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text,key,level=level,closed=(level==0))
            self.notify('TOCEntry',(level,text,self.page,key));self.nav_pages[key]=self.page

def simple_table(headers,rows,widths,compact=False):
    data=[[p(x,'tablehead') for x in headers]]+[[p(x,'table') for x in row] for row in rows]
    table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),INK),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,GRAY]),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),
        ('TOPPADDING',(0,0),(-1,-1),4 if compact else 7),('BOTTOMPADDING',(0,0),(-1,-1),4 if compact else 8),
        ('LINEBELOW',(0,0),(-1,0),.4,INK),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#DEE6EA'))]))
    return table

STATUS_MAP={'Established in the model':'MODEL RESULT','Conditional physical possibility':'PHYSICAL POSSIBILITY',
            'Proposed framework':'PROPOSED FRAMEWORK','Reference value, not prediction':'REFERENCE VALUE',
            'Added modeling rule':'ADDED RULE','Interpretation':'INTERPRETATION'}

def add_scene(story,scene,part,figure_count):
    key=scene['id'];num=scene['display']
    if scene.get('start_page'):
        story.append(PageBreak())
    else:
        story.append(CondPageBreak(220))
    story.append(heading(num+'  '+scene['title'],key,1))
    story.append(p(scene['source'],'source'))
    col=PART_COLORS.get(part,TEAL)
    story+=panel('PICTURE THIS',scene['story'],col,GRAY)
    for item in scene['items']:
        label=rich(item['label']);txt=rich(item['explanation'])
        story.append(Paragraph('<b>'+label+'.</b> '+txt,S['body']))
    kinds=scene.get('figures',[]) or ([scene['figure']] if scene.get('figure') else [])
    for kind in kinds:
        figure_count[0]+=1
        cap='Figure '+str(figure_count[0])+'. '+CAPTIONS[kind]
        story.append(KeepTogether([Spacer(1,4),Diagram(kind,190 if kind in ('observers','histories','noise') else 170),p(cap,'caption')]))
    t=scene.get('thought',{})
    if t:
        text='**Try it:** '+t['prompt']+'\n\n**Follow it through:** '+t['answer']
        story+=panel('A SMALL THOUGHT EXPERIMENT',text,col,colors.HexColor('#F5F7FA'))
    imp=scene['implication'];badge=STATUS_MAP.get(imp['status'],imp['status'].upper())
    badgecolor=AMBER if 'PHYSICAL' in badge or 'REFERENCE' in badge else col
    story+=panel('WHAT THIS COULD MEAN  /  '+badge,imp['text'],badgecolor,colors.HexColor('#F0F6F6') if badgecolor==TEAL else colors.HexColor('#F5F1F8') if badgecolor==PURPLE else colors.HexColor('#FBF5EB'))
    if scene.get('bridge'):story.append(p(scene['bridge'],'bridge'))

def build_story(content):
    ed=content['editorial']; story=[Spacer(1,600),PageBreak()];fig_count=[0]
    story.append(heading('Abstract: a world that moves, and the windows that show it','abstract',0,('A','START HERE')))
    story.append(p(ed['abstract']))
    story+=panel('THE CENTRAL QUESTION','What can stay the same while something changes - and what must an observer retain to recognize that change?')
    for note in ed['reading'][:3]:
        story.append(p(note['title'],'h3'));story.append(p(note['text']))
    story.append(PageBreak())
    story.append(heading('A reader\'s compass','compass',0,('A','START HERE')))
    for note in ed['reading'][3:]:
        story.append(p(note['title'],'h3'));story.append(p(note['text']))
    story.append(KeepTogether([Diagram('evidence',174),p('A proof, a physical test, and an application answer different questions. The arrows mark extra work, not automatic progress.','caption')]))
    story.append(p('This guide explains the current editions. It adds teaching examples and diagrams, not a new physical experiment or a new repository test run. Standard mathematical ideas are used alongside the papers\' particular constructions; no claim of scientific priority is made.','small'))
    story.append(PageBreak())
    story.append(heading('Reading map','contents',0,('A','READING MAP')))
    story.append(p('Click a chapter title or use the PDF bookmarks. The formula index at the back provides another route through the same material.','small'))
    toc=TableOfContents();toc.levelStyles=[S['toc0'],S['toc1']];toc.dotsMinLevel=0
    toc.tableStyle=TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),1)])
    story.append(toc)
    for idx,part in enumerate(ed['parts']):
        pid=part['id'];story.append(PageBreak())
        story.append(p('PART '+str(idx+1),'eyebrow'))
        story.append(heading(part['title'],'part_'+pid,0,(pid,'PAPER '+pid+'  /  '+part['subtitle'].split(',')[0].upper())))
        story.append(p(part['subtitle'],'h3'));story.append(p(part['text']))
        story.append(p(part['source'],'source'))
        for sc in content['parts'][pid]:add_scene(story,sc,pid,fig_count)
    story.append(PageBreak())
    final=ed['closing']
    story.append(p('PART '+final,'eyebrow'))
    story.append(heading('The possibilities, with their conditions attached','part_consequences',0,('closing','CONSEQUENCES AND NEXT QUESTIONS')))
    story.append(p('The most exciting implications become clearer when we name the bridge between a model and a world. These chapters collect the strongest results, the possible physical payoffs, and the next questions worth asking.'))
    for sc in ed['ending']:add_scene(story,sc,'closing',fig_count)

    story.append(PageBreak())
    story.append(heading('Appendix A. The numbers behind the pictures','numbers',0,('A','REFERENCE DESK')))
    story.append(p('These are worked consequences of specified mathematical choices. They are not new measurements of nature. Each row names the condition that makes the number true.'))
    rows=[
      ['A boundary that grows','Double the edge length at fixed shape: area x4; volume x8.','I (21)-(23), A06'],
      ['A diminishing tail','At half weight, after the first 10 weighted terms, the remaining tail is at most M/1024.','I (56)-(57)'],
      ['Suppression with depth','At alpha = 1/2, the first two suppression factors multiply to 8/15, about 0.533.','I (41)-(42)'],
      ['A number called dimension','With alpha = 1/2 and N = 3, the proxy in (45) equals 4.875. It is not a measured spatial dimension.','I (44)-(45)'],
      ['A pure power-law proxy','Frequency x8 gives spectrum x4 when the two-thirds law holds exactly.','I (46)-(47)'],
      ['An overlap budget','Minimum parent overlap amplitude 1/2 permits at most 4 orthogonal alternatives (also limited by ambient dimension).','II C03-C04'],
      ['Many small differences','Product overlap amplitude: 0.99^100 = about 0.366; 0.99^1000 = about 0.0000432.','II C06-C07'],
      ['A repeating carousel','At half weight: 4 steps return the ray, 8 return the vector.','II C18'],
      ['An accumulated error','One-step error <= 0.001 and K = 1: after 100 steps the bound is 0.1 for matching initial data.','III IPT-004'],
      ['An invalid probability total','Historical additive channel reading at alpha = 1/2: trace 2. The corrected mixture: trace 1.','III IPT-005'],
      ['Trace one is not enough','The stated replacement-map example at alpha = 3/4 gives diagonal entries -2 and 3. The negative entry invalidates the state.','III IPT-005'],
      ['A controlled missing tail','At alpha = 1/2, after terms 0-4 the missing weight is 1/32. The completed channel has trace-distance error <= 1/32.','III IPT-005'],
      ['A visible moving image','At half weight: radius 1/3, purity 5/9, adjacent trace distance sqrt(2)/6, about 0.236.','III IPT-006'],
      ['Repeated physical noise','For the specified circle, radius after 3 noisy updates is (1/3)^3 = 1/27.','III IPT-006'],
    ]
    story.append(simple_table(['Picture','Computed consequence','Source'],rows,[116,288,108]))
    story.append(Spacer(1,14))
    story.append(p('The software snapshot reported by the source papers','h3'))
    v=content['validation']
    story.append(simple_table(['Measure','Reported value','Scope'],[
        ['Passing tests',str(v['passed']),'One repository-wide suite, shared by the research papers.'],
        ['Skipped / expected failures',str(v['skipped'])+' / '+str(v['xfailed']),'As printed in the current source editions.'],
        ['Active-core statements',format(v['statements'],','),'The declared active-core coverage scope.'],
        ['Missed / statement coverage',str(v['missed'])+' / '+format(v['coverage_percent'],'.2f')+'%','Execution coverage, not a percentage of nature explained.'],
        ['Warnings',str(v['warnings']),'See the source validation record for warning details.']
    ],[136,116,260]))
    story.append(Spacer(1,9))
    story.append(p('Source snapshot: '+v['snapshot'],'small'))
    story.append(p('A passing counterexample test can show that an overbroad claim is false. A benchmark test can show that a stored number was copied correctly. Therefore a green total is meaningful only together with the claim, assumptions, and evidence it checks. This companion reports the source snapshot; its creation did not independently rerun those tests.','small'))

    story.append(PageBreak())
    story.append(heading('Appendix B. Formula-by-formula index','formula_index',0,('A','FORMULA AND CLAIM INDEX')))
    story.append(p('Every original numbered relation appears below. Select a chapter to return to its explanation. Source equation numbers remain unchanged.','small'))
    rows=[]
    for sc in content['parts']['I']:
        labels={}
        for item in sc['items']:
            m=re.search(r'Equation\s*\((\d+)\)',item['label'],re.I)
            if m: labels[int(m.group(1))]=item['label']
        for num in sc['formula_ids']:
            label=labels.get(num,'Equation ('+str(num)+')')
            desc=re.sub(r'^Equation\s*\(\d+\)\s*[:.-]?\s*','',label,flags=re.I)
            if not desc or desc.lower()==label.lower():desc=sc['title']
            rows.append([str(num),desc,sc['id']])
    data=[[p('Equation','tablehead'),p('Plain-language topic','tablehead'),p('Guide chapter','tablehead')]]
    for num,desc,key in rows:
        dkey=next(sc['display'] for sc in content['parts']['I'] if sc['id']==key)
        data.append([p(num,'table'),p(desc,'table'),Paragraph('<link href="#'+key+'" color="#087F8C">'+dkey+'</link>',S['table'])])
    t=Table(data,colWidths=[64,344,104],repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),INK),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,GRAY]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),3.5),('BOTTOMPADDING',(0,0),(-1,-1),3.5)]))
    story.append(t)
    story.append(PageBreak());story.append(p('Named results and extension claims','h2'))
    story.append(p('Named results in the series','h3'))
    story.append(p('; '.join(content['named'])))
    story.append(p('The extension claims','h3'))
    crow=[]
    for part in list(content['parts'])[1:]:
        for sc in content['parts'][part]:
            ids=', '.join(sc.get('claim_ids',[])) or 'Reproduction'
            crow.append([ids,sc['title'],sc['display']])
    story.append(simple_table(['Source identifiers','Topic','Guide chapter'],crow,[117,311,84],compact=True))

    story.append(PageBreak())
    story.append(heading('Appendix C. A small dictionary for a big idea','glossary',0,('A','PLAIN-LANGUAGE GLOSSARY')))
    story.append(p('Definitions here are reading aids. The source papers supply the precise domains and assumptions.','small'))
    story.append(simple_table(['Word','Working meaning'],ed['glossary'],[125,387]))

    story.append(PageBreak())
    story.append(heading('References and provenance','references',0,('A','REFERENCES AND PROVENANCE')))
    refs=[(f'R{i}', entry['reference'], None)
          for i, entry in enumerate(content['sources'], 1)] + [
      ('CERN','CERN. The Standard Model. Institutional overview used for the background distinction between established particle physics and questions about gravity, dark matter, antimatter, and mass patterns. Accessed December 9, 2026.','https://home.cern/science/physics/standard-model'),
      ('Watrous','John Watrous. The Theory of Quantum Information. Cambridge University Press, 2018. Author-hosted material, especially chapters 2, 3, and 5. Background for channels, distances, and entropy; also cited by the source papers.','https://cs.uwaterloo.ca/~watrous/TQI/'),
      ('Bousso','Raphael Bousso. The Holographic Principle. Reviews of Modern Physics 74, 825-874 (2002); arXiv:hep-th/0203101. Background for why a physical entropy bound requires a specified geometric setting.','https://arxiv.org/abs/hep-th/0203101')]
    for key,text,url in refs:
        story.append(p('['+key+'] '+text))
        if url:story.append(Paragraph('<link href="'+url+'" color="#087F8C">'+html.escape(url)+'</link>',S['small']))
    story.append(p('How this companion was prepared','h3'))
    story.append(p('The supplied PDFs were read directly. Their equations, claim identifiers, and section references anchor the explanations. Stories and diagrams were created for this companion. Numerical illustrations are either reported in the source papers or simple calculations under explicitly stated assumptions. They are not additional experimental evidence. AI assisted explanation, drafting, diagram construction, and consistency review.'))
    story.append(p('The publication workflow runs the shared software suite once before rendering these editions. Its {validation.passed} passing tests do not certify the explanations, establish physical claims, or replace independent review.'))
    story.append(p('Source-file fingerprints','h3'))
    for entry in content['sources']:
        story.append(p(entry['label']+': '+entry['sha256'],'small'))
    return story,fig_count[0]+1

def write_markdown(content,path):
    ed=content['editorial'];out=['# '+ed['title'],'',ed['subtitle'],'',ed['version']+' - '+ed['date'],'',
        '> Generated from [guide.json](../../paper/tldr-eli5/guide.json). See the [illustrated PDF](TLDR-ELI5.pdf) for diagrams and navigation.','',
        '## Abstract','',ed['abstract'],'']
    for note in ed['reading']:out+=['### '+note['title'],'',note['text'],'']
    allparts=[(str(i),pp['title'],content['parts'][pp['id']]) for i,pp in enumerate(ed['parts'],1)]+[(ed['closing'],'Consequences and next questions',ed['ending'])]
    for pid,title,scenes in allparts:
        out+=['# Part '+pid+'. '+title,'']
        for sc in scenes:
            out+=['## '+sc['display']+'  '+sc['title'],'','**Source:** '+sc['source'],'','### Picture this','',sc['story'],'']
            for it in sc['items']:out+=['### '+it['label'],'',it['explanation'],'']
            for kind in sc.get('figures',[]):out+=['**Figure:** '+CAPTIONS[kind],'']
            out+=['### Thought experiment','',sc['thought']['prompt'],'',sc['thought']['answer'],'','### What this could mean - '+sc['implication']['status'],'',sc['implication']['text'],'',sc.get('bridge',''),'']
    out+=['# Glossary','']
    for term,definition in ed['glossary']:out+=['**'+term+':** '+definition,'']
    out+=['# Source editions','']
    for source in content['sources']:
        out += [f"- [{source['label']}]({quote(source['filename'])}): SHA-256 "+source['sha256']]
    out+=['','# Source validation snapshot','','```json',json.dumps(content['validation'],indent=2),'```','',
        'The PDF includes the complete formula index, worked-number table, and references. This readable export preserves all explanatory scenes.','']
    path.write_text(norm('\n'.join(out)),encoding='utf-8')

def main():
    global S
    register_fonts()
    S=styles()
    content=json.load(sys.stdin.buffer)
    os.environ["SOURCE_DATE_EPOCH"] = content["source_date_epoch"]
    attach_examples(content['examples'])
    paths=content["outputs"]
    v=content['validation'];TOKENS.update({'{validation.'+key+'}':val for key,val in v.items()})
    TOKENS['{validation.statements_formatted}']=format(v['statements'],',')
    story,count=build_story(content);doc=GuideDoc(Path(paths["pdf"]),content)
    def canvas_maker(*args,**kw):
        kw['invariant']=1
        return canvas.Canvas(*args,**kw)
    doc.multiBuild(story,canvasmaker=canvas_maker,maxPasses=6)
    write_markdown(content,Path(paths["reader"]))
    chapters=sum(map(len,content["parts"].values()))+len(content["editorial"]["ending"])
    report={'pages':doc.page,'figures':count,'chapters':chapters,'nav_pages':doc.nav_pages,
            'snapshot_id':v['snapshot'],'sources':content["sources"]}
    Path(paths["navigation"]).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"{paths['pdf']}: {doc.page} pages, {count} diagrams, {chapters} chapters")

if __name__=='__main__':main()
