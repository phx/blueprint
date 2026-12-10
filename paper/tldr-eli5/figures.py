"""Vector-only teaching diagrams for TLDR-ELI5.

Public interface: draw_diagram(canvas, kind, x, y, w, h).
All coordinates are clipped to the supplied rectangle. The diagram itself uses
a 504 by 170 point design grid and scales uniformly, preserving circle geometry.
"""

import math
from reportlab.lib.colors import HexColor, Color, white

NAVY = HexColor('#17334A')
TEAL = HexColor('#087F8C')
PURPLE = HexColor('#7051A3')
AMBER = HexColor('#B16B20')
CORAL = HexColor('#C9544D')
GRAY = HexColor('#718391')
LINE = HexColor('#CCD8DE')
PALE = HexColor('#F4F8FA')
PALE_TEAL = HexColor('#E7F4F4')
PALE_PURPLE = HexColor('#F0ECF6')
PALE_AMBER = HexColor('#FAF1E5')
PALE_CORAL = HexColor('#FAEEEB')

CAPTIONS = {
    'admissibility': 'Equal norm does not guarantee a valid successor. The same ray has overlap 1; a perpendicular ray has overlap 0. Strict succession requires an intermediate overlap. Arrows illustrate the real two-dimensional case.',
    'geometric': 'The partial sums 1, 1.5, 1.75 and 1.875 approach 2. Infinitely many shrinking additions can have a finite total; this example uses ratio 1/2.',
    'scale': 'The simultaneous scaling (t, E) -> (2t, 2E) preserves E/t. Coordinates here are dimensionless examples. The source equation leaves x unchanged and separately rescales field amplitude.',
    'area': 'Doubling the edge of the same shape multiplies area by 4 and volume by 8. This geometric fact alone does not establish a physical entropy bound or its coefficient.',
    'span': 'More independent directions become occupied inside the same eight-coordinate space. The keyboard is a metaphor for available coordinates, not a claim about additional physical space.',
    'circle': 'At half weight, each step advances the parameter by 45 degrees. Opposite points represent the same ray: the ray returns after 4 steps and the vector after 8. The complete circle stays invariant.',
    'histories': 'Two choices of +45 or -45 degrees create four histories, three vector endpoints, and two ray classes. The colored opposite endpoints share a ray; a present state need not reveal its history.',
    'intertwine': 'If L W_A = W_B L, either route gives the same final representation. Existence of the reduced update requires that states merged by L also have merged next observations.',
    'channels': 'At alpha = 1/2, the original channel weights total 2, while the corrected geometric mixture totals 1. The last small segment in each bar includes all remaining terms. The comparison assumes each constituent map preserves trace.',
    'observers': 'At alpha = 1/2, the same underlying circle and evolution support three observations: a radius-1/3 moving circle, a constant I/2 image, or the same current image with two different possible next images from different hidden states. The third case is loss of predictive information, not randomness of the underlying evolution.',
    'noise': 'These are different protocols on the selected circle. Observing each underlying state once gives radius 1/3 at every step. Reapplying noise to its own outputs gives radius (1/3)^n; n = 0 is the original state before any noisy step.',
    'embedding': 'Duplicating (a, b) and dividing by sqrt(2) preserves norm. Within this encoded sector the four-sample cyclic shift acts like the two-coordinate swap.',
    'law_state': 'On the specified coupled curve, a law-angle increment of 45 degrees accompanies a state-angle increment of 22.5 degrees. Arrows show changes relative to each variable\'s own initial angle, not identical initial orientations.',
    'spectrum': 'Analytic illustration of the pure f^(2/3) proxy: frequency ratios 1, 2, 4, 8 give relative heights 1, 1.587, 2.520, 4. These bars are calculated values, not observed gravitational-wave data.',
    'evidence': 'A valid mathematical construction, its identification with a physical system, and an engineered capability are different achievements. The later steps require additional evidence and practical conditions.',
}


def _text(c, x, y, value, size=9, color=NAVY, bold=False, align='left'):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    c.setFillColor(color)
    if align == 'center':
        c.drawCentredString(x, y, str(value))
    elif align == 'right':
        c.drawRightString(x, y, str(value))
    else:
        c.drawString(x, y, str(value))


def _line(c, x1, y1, x2, y2, color=LINE, width=1, dash=None):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.setDash(dash or [])
    c.line(x1, y1, x2, y2)
    c.setDash([])


def _arrow(c, x1, y1, x2, y2, color=TEAL, width=1.7, head=5):
    _line(c, x1, y1, x2, y2, color, width)
    a = math.atan2(y2-y1, x2-x1)
    p = c.beginPath()
    p.moveTo(x2, y2)
    p.lineTo(x2-head*math.cos(a)+head*.48*math.sin(a),
             y2-head*math.sin(a)-head*.48*math.cos(a))
    p.lineTo(x2-head*math.cos(a)-head*.48*math.sin(a),
             y2-head*math.sin(a)+head*.48*math.cos(a))
    p.close()
    c.setFillColor(color)
    c.drawPath(p, stroke=0, fill=1)


def _dot(c, x, y, r=3, color=TEAL):
    c.setFillColor(color)
    c.circle(x, y, r, stroke=0, fill=1)


def _box(c, x, y, w, h, fill=PALE_TEAL, stroke=LINE, radius=6):
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.setLineWidth(.8)
    c.roundRect(x, y, w, h, radius, stroke=1, fill=1)


def _admissibility(c):
    centers = [84, 252, 420]
    titles = ['Same ray', 'Perpendicular ray', 'Strict successor']
    for cx, theta, title, color in zip(centers, [0, 90, 45], titles, [CORAL, CORAL, TEAL]):
        _text(c, cx, 147, title, 10, bold=True, align='center')
        c.setStrokeColor(LINE)
        c.setLineWidth(1)
        c.circle(cx, 79, 43, stroke=1, fill=0)
        _arrow(c, cx, 79, cx+43, 79, GRAY, 1.1)
        a = math.radians(theta)
        _arrow(c, cx, 79, cx+43*math.cos(a), 79+43*math.sin(a), color, 2.1)
        _dot(c, cx, 79, 2.2, NAVY)
        if theta == 0:
            _text(c, cx+20, 66, 'F and G', 8.5, color, align='center')
        else:
            _text(c, cx+44, 66, 'F', 8.5, GRAY, align='center')
            _text(c, cx+43*math.cos(a)+7, 83+43*math.sin(a), 'G', 8.5, color)
        label = ['overlap = 1', 'overlap = 0', '0 < overlap < 1'][centers.index(cx)]
        _text(c, cx, 19, label, 9.5, color, bold=True, align='center')


def _geometric(c):
    xs = [75, 175, 275, 375]
    vals = [1, 1.5, 1.75, 1.875]
    y0, unit = 25, 50
    _line(c, 42, y0, 455, y0, GRAY)
    _line(c, 42, y0, 42, 138, GRAY)
    _line(c, 43, y0+2*unit, 455, y0+2*unit, AMBER, 1, [3, 3])
    _text(c, 455, 135, 'limit = 2', 9, AMBER, bold=True, align='right')
    last = None
    for n, (x, v) in enumerate(zip(xs, vals), 1):
        y = y0+v*unit
        if last:
            _line(c, *last, x, y, TEAL, 1.8)
        _dot(c, x, y, 4, TEAL)
        _text(c, x, y-17, str(v), 9.5, TEAL, bold=True, align='center')
        _text(c, x, 10, 'step '+str(n), 8.5, GRAY, align='center')
        last = (x, y)
    _text(c, 252, 153, 'Smaller additions, a finite total', 10, bold=True, align='center')


def _scale(c):
    x0, y0, dx, dy = 65, 32, 82, 22
    _arrow(c, x0, y0, 270, y0, GRAY, 1)
    _arrow(c, x0, y0, x0, 143, GRAY, 1)
    _text(c, 278, 29, 't', 10, GRAY)
    _text(c, 54, 148, 'E', 10, GRAY)
    for t, e, color in [(1, 2, TEAL), (2, 4, PURPLE)]:
        x, y = x0+dx*t, y0+dy*e
        _line(c, x, y0, x, y, LINE, .8, [2, 3])
        _line(c, x0, y, x, y, LINE, .8, [2, 3])
        _dot(c, x, y, 4, color)
        _text(c, x+9, y-3, '('+str(t)+', '+str(e)+')', 9.5, color, bold=True)
        _text(c, x, y0-14, str(t), 8.5, GRAY, align='center')
        _text(c, x0-10, y-3, str(e), 8.5, GRAY, align='right')
    _arrow(c, x0+dx+10, y0+2*dy+5, x0+2*dx-10, y0+4*dy-5, PURPLE, 1.8)
    _box(c, 325, 63, 150, 61, PALE_PURPLE)
    _text(c, 400, 101, 'E / t = 2', 13, PURPLE, bold=True, align='center')
    _text(c, 400, 81, 'on both points', 9, align='center')
    _text(c, 252, 153, 'Double both coordinates', 10, bold=True, align='center')


def _cube(c, x, y, edge):
    ox, oy = edge*.36, edge*.27
    c.setFillColor(PALE_TEAL); c.setStrokeColor(TEAL); c.setLineWidth(1)
    c.rect(x, y, edge, edge, stroke=1, fill=1)
    for pts, fill in [([(x,y+edge),(x+ox,y+edge+oy),(x+edge+ox,y+edge+oy),(x+edge,y+edge)], HexColor('#D0EBEB')),
                      ([(x+edge,y),(x+edge+ox,y+oy),(x+edge+ox,y+edge+oy),(x+edge,y+edge)], HexColor('#AEDADA'))]:
        p=c.beginPath(); p.moveTo(*pts[0])
        for xy in pts[1:]: p.lineTo(*xy)
        p.close(); c.setFillColor(fill); c.drawPath(p,stroke=1,fill=1)


def _area(c):
    _text(c, 126, 146, 'Area: 4 times as much', 10, TEAL, bold=True, align='center')
    _text(c, 375, 146, 'Volume: 8 times as much', 10, PURPLE, bold=True, align='center')
    _line(c, 252, 23, 252, 145, LINE)
    for x,y,s,label in [(38,61,35,'a'),(135,38,70,'2a')]:
        c.setFillColor(PALE_TEAL); c.setStrokeColor(TEAL); c.rect(x,y,s,s,stroke=1,fill=1)
        _text(c,x+s/2,y-15,label,9.5,align='center')
    _arrow(c,87,78,120,78,TEAL)
    _cube(c,292,69,25); _cube(c,393,42,50)
    _text(c,304,51,'a',9.5,align='center');_text(c,418,24,'2a',9.5,align='center')
    _arrow(c,335,87,377,87,PURPLE)
    _text(c,126,14,'Same shape; twice the edge',8.5,GRAY,align='center')


def _span(c):
    _text(c,252,151,'The available space stays fixed',10,bold=True,align='center')
    for y,n in [(112,1),(69,2),(26,4)]:
        _text(c,20,y+8,str(n)+' used',9,TEAL,bold=True)
        for j in range(8):
            c.setFillColor(PALE_TEAL if j<n else white); c.setStrokeColor(LINE)
            c.rect(82+j*26,y,25,25,stroke=1,fill=1)
            if j<n: _dot(c,94+j*26,y+12,3.8,TEAL)
        _text(c,321,y+9,str(n)+' independent direction'+('s' if n>1 else ''),9.5)


def _circle(c):
    cx,cy,r=132,85,48
    c.setStrokeColor(LINE);c.setLineWidth(1);c.circle(cx,cy,r,stroke=1,fill=0)
    colors=[TEAL,PURPLE,AMBER,CORAL]
    for j in range(8):
        a=j*math.pi/4;x=cx+r*math.cos(a);y=cy+r*math.sin(a)
        _dot(c,x,y,4.4,colors[j%4])
        _text(c,cx+(r+15)*math.cos(a),cy+(r+15)*math.sin(a)-3,str(j),9,colors[j%4],True,'center')
        b=a+math.pi/4
        q1=(cx+r*math.cos(a+.12),cy+r*math.sin(a+.12))
        q2=(cx+r*math.cos(b-.12),cy+r*math.sin(b-.12))
        _arrow(c,*q1,*q2,GRAY,.8,3)
    for j in range(4):
        _dot(c,265,137-j*20,3.6,colors[j])
        _text(c,278,134-j*20,str(j)+' and '+str(j+4)+': same ray',9)
    _text(c,265,39,'Ray returns after 4 steps',10,TEAL,True)
    _text(c,265,21,'Vector returns after 8 steps',10,PURPLE,True)


def _histories(c):
    nodes=[(35,85),(151,120),(151,50),(315,140),(315,85),(315,30)]
    edges=[(0,1,'+45',92,116),(0,2,'-45',92,60),(1,3,'+45',227,141),
           (1,4,'-45',228,106),(2,4,'+45',228,64),(2,5,'-45',228,28)]
    for i,j,label,tx,ty in edges:
        p=nodes[i];q=nodes[j];dx=q[0]-p[0];dy=q[1]-p[1];l=math.hypot(dx,dy)
        _arrow(c,p[0]+5*dx/l,p[1]+5*dy/l,q[0]-5*dx/l,q[1]-5*dy/l,GRAY,1,4)
        _text(c,tx,ty,label,8.5,PURPLE,align='center')
    for i,(x,y) in enumerate(nodes):_dot(c,x,y,4.3,TEAL if i==4 else PURPLE)
    _text(c,35,68,'start',8.5,align='center')
    _text(c,332,137,'+90 degrees',9,PURPLE,True)
    _text(c,332,82,'0 degrees',9,TEAL,True)
    _text(c,332,27,'-90 degrees',9,PURPLE,True)
    _text(c,252,157,'4 histories -> 3 vectors -> 2 rays',9.5,bold=True,align='center')
    _text(c,486,102,'same',8.5,PURPLE,align='right');_text(c,486,90,'ray',8.5,PURPLE,align='right')
    _line(c,444,140,455,140,PURPLE);_line(c,455,140,455,30,PURPLE);_line(c,444,30,455,30,PURPLE)


def _intertwine(c):
    for x,y,label,fill in [(25,109,'state x',PALE_TEAL),(335,109,'updated W_A(x)',PALE_TEAL),
                           (25,35,'translated L(x)',PALE_PURPLE),(335,35,'same final image',PALE_PURPLE)]:
        _box(c,x,y,144,35,fill);_text(c,x+72,y+13,label,9.5,bold=True,align='center')
    _arrow(c,176,126,328,126,TEAL);_text(c,252,138,'update W_A',9,TEAL,align='center')
    _arrow(c,176,52,328,52,PURPLE);_text(c,252,64,'update W_B',9,PURPLE,align='center')
    _arrow(c,97,103,97,76,PURPLE);_text(c,108,86,'L',10,PURPLE,True)
    _arrow(c,407,103,407,76,TEAL);_text(c,418,86,'L',10,TEAL,True)
    _text(c,252,13,'The two routes agree when the intertwining condition holds',9,GRAY,align='center')


def _channels(c):
    x0,unit=142,160
    colors=[TEAL,PURPLE,AMBER,CORAL,GRAY]
    _text(c,252,151,'Geometric weights at alpha = 1/2',10,bold=True,align='center')
    for y,weights,name,subtitle in [(100,[1,.5,.25,.125,.125],'Original','starts with weight 1'),
                                   (51,[.5,.25,.125,.0625,.0625],'Corrected','starts with weight 1/2')]:
        _text(c,15,y+15,name,10,bold=True)
        _text(c,15,y,subtitle,8.5,GRAY)
        x=x0
        for k,(v,color) in enumerate(zip(weights,colors)):
            c.setFillColor(color);c.rect(x,y,v*unit,24,stroke=0,fill=1)
            if v*unit>=38:
                label={1:'1',.5:'1/2',.25:'1/4'}[v]
                _text(c,x+v*unit/2,y+8,label,8.5,white,True,'center')
            x+=v*unit
        _text(c,x,y+30,'total '+str(sum(weights)).rstrip('0').rstrip('.'),9.5,NAVY,True,'right')
    _line(c,x0,27,x0+2*unit,27,GRAY)
    for t in [0,1,2]:
        _line(c,x0+t*unit,24,x0+t*unit,30,GRAY)
        _text(c,x0+t*unit,12,str(t),8.5,GRAY,align='center')


def _observers(c):
    for x,title in [(8,'Motion retained'),(174,'Motion hidden'),(340,'Prediction lost')]:
        _box(c,x,10,156,149,white,LINE,6);_text(c,x+78,141,title,9.5,bold=True,align='center')
    cx,cy=86,85
    c.setStrokeColor(LINE);c.setDash([3,3]);c.circle(cx,cy,39,stroke=1,fill=0);c.setDash([])
    c.setStrokeColor(TEAL);c.setLineWidth(1.5);c.circle(cx,cy,13,stroke=1,fill=0)
    for a in [0,math.pi/2,math.pi,3*math.pi/2]:_dot(c,cx+13*math.cos(a),cy+13*math.sin(a),2.2,TEAL)
    _text(c,cx,33,'radius 1/3',9,TEAL,True,'center')
    _text(c,cx,18,'same underlying U',8.5,GRAY,align='center')
    _dot(c,252,85,5,PURPLE);_text(c,252,63,'I/2',10,PURPLE,True,'center')
    _text(c,252,33,'one image forever',9,PURPLE,True,'center')
    _text(c,252,18,'same underlying U',8.5,GRAY,align='center')
    _box(c,349,70,35,29,PALE_AMBER,AMBER,5);_text(c,366.5,80,'I/2',9,AMBER,True,'center')
    _arrow(c,388,89,460,112,CORAL,1.2,4);_arrow(c,388,80,460,59,CORAL,1.2,4)
    _dot(c,470,115,10,CORAL);_text(c,470,112,'P',9,white,True,'center')
    _dot(c,470,56,10,TEAL);_text(c,470,53,'Q',9,white,True,'center')
    _text(c,418,33,'different hidden states',8.5,GRAY,align='center')
    _text(c,418,18,'same underlying U',8.5,GRAY,align='center')


def _noise(c):
    x0,y0,dx,dy=60,30,75,95
    _line(c,x0,y0,450,y0,GRAY);_line(c,x0,y0,x0,129,GRAY)
    for r,label in [(0,'0'),(1/3,'1/3'),(1,'1')]:
        yy=y0+dy*r;_line(c,x0,yy,450,yy,LINE,.6,[2,3]);_text(c,49,yy-3,label,8.5,GRAY,align='right')
    _line(c,100,155,120,155,TEAL,2);_text(c,126,152,'observe each state once',8.5,TEAL)
    _line(c,290,155,310,155,CORAL,2);_text(c,316,152,'feed noise back',8.5,CORAL)
    for vals,color in [([1/3]*6,TEAL),([3**(-n) for n in range(6)],CORAL)]:
        prev=None
        for n,r in enumerate(vals):
            p=(x0+dx*n,y0+dy*r)
            if prev:_line(c,*prev,*p,color,1.7)
            _dot(c,*p,2.8,color);prev=p
    for n in range(6):_text(c,x0+dx*n,15,str(n),8.5,GRAY,align='center')
    _text(c,465,15,'step n',8.5,GRAY)
    _text(c,15,138,'radius',8.5,GRAY)


def _embedding(c):
    for x,label,fill,color in [(58,'a',PALE_TEAL,TEAL),(116,'b',PALE_PURPLE,PURPLE)]:
        _box(c,x,78,48,50,fill,color);_text(c,x+24,96,label,17,color,True,'center')
    _arrow(c,181,103,257,103,GRAY,1.6)
    for j,(label,fill,color) in enumerate([('a',PALE_TEAL,TEAL),('b',PALE_PURPLE,PURPLE)]*2):
        x=272+j*48;_box(c,x,78,42,50,fill,color);_text(c,x+21,96,label,17,color,True,'center')
    _text(c,111,52,'(a, b)',11,bold=True,align='center')
    _text(c,365,52,'(a, b, a, b) / sqrt(2)',11,bold=True,align='center')
    _text(c,252,151,'Two coordinates inside the four-sample system',10,bold=True,align='center')
    _text(c,252,21,'Duplication plus rescaling preserves norm',9,GRAY,align='center')


def _law_state(c):
    for cx,angle,color,title in [(135,45,PURPLE,'Law angle: +45 degrees'),(370,22.5,TEAL,'State angle: +22.5 degrees')]:
        cy,r=83,42
        c.setStrokeColor(LINE);c.circle(cx,cy,r,stroke=1,fill=0)
        _arrow(c,cx,cy,cx+r,cy,GRAY,1)
        a=math.radians(angle);_arrow(c,cx,cy,cx+r*math.cos(a),cy+r*math.sin(a),color,2.3)
        c.setStrokeColor(color);c.setLineWidth(1.2);c.arc(cx-26,cy-26,cx+26,cy+26,0,angle)
        _dot(c,cx,cy,2.4,NAVY)
        _text(c,cx,145,title,9.5,color,True,'center')
    _text(c,252,16,'One coupled step on the specified curve',9,GRAY,align='center')


def _spectrum(c):
    x0,y0,unit=48,31,24
    _line(c,x0,y0,462,y0,GRAY);_line(c,x0,y0,x0,136,GRAY)
    for v in [0,2,4]:
        _text(c,38,y0+v*unit-3,str(v),8.5,GRAY,align='right')
        _line(c,x0,y0+v*unit,462,y0+v*unit,LINE,.6,[2,3])
    for x,f in zip([99,202,305,408],[1,2,4,8]):
        v=f**(2/3);c.setFillColor(TEAL);c.rect(x-22,y0,44,v*unit,stroke=0,fill=1)
        _text(c,x,y0+v*unit+7,('%.3f'%v).rstrip('0').rstrip('.'),9,TEAL,True,'center')
        _text(c,x,17,str(f),9,GRAY,align='center')
    _text(c,252,153,'Calculated f^(2/3) proxy',10,bold=True,align='center')
    _text(c,252,3,'frequency divided by reference frequency',8.5,GRAY,align='center')


def _evidence(c):
    data=[(10,PALE_TEAL,TEAL,'Mathematical result',['stated assumptions','and a valid argument']),
          (176,PALE_PURPLE,PURPLE,'Physical identification',['measured correspondence','and tests against nature']),
          (342,PALE_AMBER,AMBER,'Engineered control',['resources, reliability','and demonstrated control'])]
    for x,fill,color,title,lines in data:
        _box(c,x,43,152,85,fill,color,6)
        _text(c,x+76,106,title,9.5,color,True,'center')
        for n,line in enumerate(lines):_text(c,x+76,85-14*n,line,8.5,NAVY,align='center')
    for a,b in [(164,174),(330,340)]:_arrow(c,a,86,b,86,GRAY,1,3)
    _text(c,252,150,'Three different achievements',10,bold=True,align='center')
    _text(c,252,18,'The next step requires additional evidence and conditions',9,GRAY,align='center')


_DRAWERS={
    'admissibility':_admissibility,'geometric':_geometric,'scale':_scale,
    'area':_area,'span':_span,'circle':_circle,'histories':_histories,
    'intertwine':_intertwine,'channels':_channels,'observers':_observers,
    'noise':_noise,'embedding':_embedding,'law_state':_law_state,
    'spectrum':_spectrum,'evidence':_evidence,
}


def draw_diagram(c, kind, x, y, w, h):
    """Draw a named diagram within the exact supplied canvas rectangle."""
    if kind not in _DRAWERS:
        raise ValueError('Unknown teaching diagram: '+str(kind))
    if w <= 0 or h <= 0:
        raise ValueError('Diagram bounds must be positive')
    c.saveState()
    p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0,fill=0)
    c.setFillColor(PALE);c.roundRect(x,y,w,h,8,stroke=0,fill=1)
    s=min(w/504.,h/170.)
    c.translate(x+(w-504*s)/2,y+(h-170*s)/2);c.scale(s,s)
    _DRAWERS[kind](c)
    c.restoreState()


def _budget(c):
    _text(c,252,154,'Four orthogonal coordinate states',10,bold=True,align='center')
    for j,(color,fill) in enumerate([(TEAL,PALE_TEAL),(PURPLE,PALE_PURPLE),(AMBER,PALE_AMBER),(CORAL,PALE_CORAL)]):
        x=14+123*j
        _box(c,x,75,108,67,fill,color,5)
        _text(c,x+54,122,'e'+str(j+1),13,color,True,'center')
        _text(c,x+54,104,'overlap >= 0.5',9,align='center')
        _text(c,x+54,88,'squared share >= 0.25',8.5,align='center')
    _text(c,252,55,'At the threshold: 4 x (0.5)^2 = 1',10,bold=True,align='center')
    for j,color in enumerate([TEAL,PURPLE,AMBER,CORAL]):
        c.setFillColor(color);c.rect(36+j*108,29,108,12,stroke=0,fill=1)
    _text(c,252,12,'The unit parent has one total squared-overlap budget',8.5,GRAY,align='center')


def _tensor(c):
    _text(c,252,153,'Two two-coordinate descriptions',10,bold=True,align='center')
    for j,label in enumerate(['B0','B1']):_text(c,234+72*j,130,label,10,PURPLE,True,'center')
    for i,label in enumerate(['A0','A1']):_text(c,178,98-42*i,label,10,TEAL,True,'right')
    for row in range(2):
        for col in range(2):
            x=200+72*col;y=84-42*row
            _box(c,x,y,68,38,PALE_TEAL if row==col else PALE_PURPLE,LINE,4)
            _text(c,x+34,y+14,'A'+str(row)+' B'+str(col),9.5,bold=True,align='center')
    _box(c,19,76,111,42,PALE_TEAL,TEAL,5)
    _text(c,74.5,93,'A: 2 slots',10,TEAL,True,'center')
    _box(c,374,76,111,42,PALE_PURPLE,PURPLE,5)
    _text(c,429.5,93,'B: 2 slots',10,PURPLE,True,'center')
    _text(c,252,17,'2 x 2 = 4 joint slots',10,bold=True,align='center')


def _contraction(c):
    x0,unit=74,380
    _text(c,252,153,'Contraction example: each distance is halved',10,bold=True,align='center')
    _line(c,x0,23,x0,136,LINE,1)
    for n,(y,value) in enumerate([(126,1),(101,.5),(76,.25),(51,.125)]):
        x=x0+unit*value
        _text(c,44,y-3,'n = '+str(n),8.5,GRAY,align='right')
        _line(c,x0,y,x,y,TEAL,2.5)
        _dot(c,x,y,3.2,TEAL)
        _text(c,x+10,y-3,str(value),9,TEAL,True)
    _line(c,x0,23,464,23,GRAY,1)
    for val,label in [(0,'0'),(.25,'0.25'),(.5,'0.5'),(.75,'0.75'),(1,'1')]:
        xx=x0+unit*val;_line(c,xx,20,xx,26,GRAY,.7);_text(c,xx,9,label,8.5,GRAY,align='center')
    _text(c,74,138,'target',8.5,GRAY,align='center')


def _tower(c):
    _text(c,252,153,'Conditional independent-state tower',10,bold=True,align='center')
    for n,(count,multiple) in enumerate([(2,1),(4,2),(16,4),(256,8)]):
        x=14+125*n;good=n<3
        color=TEAL if good else CORAL;fill=PALE_TEAL if good else PALE_CORAL
        _box(c,x,66,95,75,fill,color,5)
        _text(c,x+47.5,124,'n = '+str(n),8.5,GRAY,align='center')
        _text(c,x+47.5,99,str(count),19,color,True,'center')
        _text(c,x+47.5,79,str(multiple)+' x ln(2)',9,color,align='center')
        if n<3:_arrow(c,x+100,105,x+120,105,GRAY,1.2,4)
    _box(c,14,12,470,39,PALE_AMBER,AMBER,5)
    _text(c,249,35,'Example fixed budget: ln(16) = 4 x ln(2)',9.5,AMBER,True,'center')
    _text(c,249,21,'2, 4 and 16 fit; 256 independently accessible states do not',8.5,NAVY,align='center')


CAPTIONS.update({
    'budget': 'The cards are abstract orthogonal coordinate states, not compass directions. For a unit parent, four overlaps of amplitude 0.5 use the full squared-overlap budget: 4 x 0.25 = 1. A fifth orthogonal state cannot keep that minimum overlap; ambient dimension can impose a tighter limit.',
    'tensor': 'A tensor-product description has one slot for each combination of component coordinates: two times two gives four. The grid describes combinations; it introduces neither an interaction nor automatic entanglement.',
    'contraction': 'For the separate stabilizer example T(x) = 0.5x, distances from the fixed point zero shrink as 1, 0.5, 0.25, 0.125. This is attraction to one point, not the norm-preserving generative circle.',
    'tower': 'If every matrix coordinate becomes an independently accessible next-level state, the state counts square and their maximum entropies double. A common budget of ln(16) fits levels 0-2 here. Matrix dimensions alone do not establish that physical accessibility or impose that entropy budget.',
})
_DRAWERS.update({'budget':_budget,'tensor':_tensor,'contraction':_contraction,'tower':_tower})


def attach_examples(data):
    """Render saved traces from participation-v1 and observation-v1."""
    attach_closure(data['closure'])
    def heights(c):
        _line(c,28,80,479,80,GRAY)
        _text(c,28,151,'IDEAL HEIGHT   /   ONE QUARTER OF A TURN EACH TICK',10,NAVY,True)
        for i,v in enumerate(data['history']):
            x=62+94*i
            _line(c,x,80,x,80+55*v,TEAL,4)
            _dot(c,x,80+55*v,5,PURPLE)
            _text(c,x,80+55*v+(9 if v>0 else -15),f'{v:+.1f}',10,NAVY,True,'center')
            _text(c,x,6,'tick '+str(i),9,GRAY,align='center')

    def gap(c):
        _text(c,22,149,'HOW FAR APART?   /   GAP IN RADIANS',10,NAVY,True)
        for i,v in enumerate(data['pair']):
            x=46+82*i
            _line(c,x,31,x,31+220*v,TEAL,13)
            _text(c,x,40+220*v,f'{v:.3f}',9,NAVY,True,'center')
            _text(c,x,10,'step '+str(i),9,GRAY,align='center')
        _line(c,19,31,483,31,GRAY)

    def bits(c):
        for y,groups in [(119,1),(49,2)]:
            for j in range(8):
                _box(c,28+j*57,y,48,27,PALE_TEAL if groups==1 or j<4 else PALE_PURPLE)
                _text(c,52+j*57,y+9,'0 or 1',9,NAVY,True,'center')
        _text(c,252,97,'One height: 256 labels',10,NAVY,True,'center')
        _text(c,138,26,'Earlier: 16 labels',10,TEAL,True,'center')
        _text(c,366,26,'Now: 16 labels',10,PURPLE,True,'center')

    _DRAWERS.update(height=heights, gap=gap, bits=bits)
    CAPTIONS.update(
        height='Saved half-weight readings. Each height is the negative of the one two ticks earlier. These are averages, not five signs from one specimen.',
        gap='Saved nearby pair, starting gap pi/8 and gain 1/8. The skaters move at every step. Exactly opposite starts would not close the gap.',
        bits='Eight logical bits either way. Different heights may share a label. This picture does not include space for the prediction rule.')


def attach_closure(d):
    """Small teaching charts. Values come from the same stage as the manuscripts."""
    def row(c,y,values,centers,header=False):
        for j,(x,value) in enumerate(zip(centers,values)):
            color = NAVY if header else (TEAL if j%2 == 0 else PURPLE)
            _text(c,x,y,str(value),9 if header else 11,color,True,'center')

    def split(c):
        _text(c,20,149,'START',10,NAVY,True)
        for j in range(8):
            _text(c,143+j*45,149,str(j),10,NAVY,True,'center')
        for i in range(7):
            y=127-i*19
            _text(c,20,y,'Look '+str(i+1),10,NAVY,True)
            blocks=d['marker'][i]
            for j,v in enumerate(blocks):
                x=143+j*45
                _box(c,x-20,y-4,40,16,PALE_PURPLE if blocks.count(v)>1 else PALE_TEAL)
                _text(c,x,y,chr(65+v),10,NAVY,True,'center')

    def swap(c):
        for i,n in enumerate(d['ranks']):
            y=117-i*47
            _text(c,20,y+9,'After look '+str(i+1),10,NAVY,True)
            for j in range(4):
                x=160+j*92
                _box(c,x-38,y,76,29,PALE_TEAL if j<n else white)
                _text(c,x,y+10,('Card '+str(j+1)) if j<n else ('Pocket ?' if j==3 else '?'),
                      10,TEAL if j<n else GRAY,True,'center')

    def carry(c):
        trace=d['carry']
        xs=[50,159,311,445]
        row(c,141,['START','WARNING NOW','WARNING NEXT','TWO CLICKS'],xs,True)
        for i,j in enumerate(trace['collision']):
            color=['white','blue'][trace['second_high'][j]]
            warn=lambda key: ['no','yes'][trace[key][j][1]]
            row(c,99-41*i,[j,warn('summary'),warn('successor'),color],xs)
        _line(c,24,82,480,82)
        _text(c,252,17,'Both start white. Both stay white for one more click.',10,NAVY,True,'center')

    def dials(c):
        _text(c,21,149,'SPEEDS',9,NAVY,True)
        _text(c,126,149,'STOPS MATCHING STOP ZERO',9,NAVY,True)
        _text(c,443,149,'GROUPS  x  SIZE',9,NAVY,True,'center')
        for i,g in enumerate(r for r in d['groups'] if r['orders'] in
                             ([6],[10],[15],[6,10],[6,10,15])):
            y=124-i*26
            _text(c,21,y,', '.join(map(str,g['orders'])),10,NAVY,True)
            for j,block in enumerate(g['blocks']):
                _dot(c,126+j*8.5,y+4,3.5 if not block else 2,PURPLE if not block else LINE)
            _text(c,443,y,f"{g['classes']}  x  {g['ambiguity']}",10,TEAL,True,'center')

    def routes(c):
        xs=[66,207,330,438]
        row(c,143,['ROUTE','TURN COUNT','SEPARATE','SHARED'],xs,True)
        for i,(key,rule) in enumerate([('Q5','6 + 10 - 15'),('Q2','(2 x 6 - 10) x 8 - 15')]):
            row(c,100-i*42,[['Short','Long'][i],rule,*(f"{r[key]:.5f}" for r in d['errors'])],xs)
        _text(c,252,16,'Average squared distance between hand tips on a circle of radius one',10,NAVY,True,'center')

    def rounding(c):
        for i,key in enumerate(('Q5','Q2')):
            for j,(_,bits,r) in enumerate(v for v in d['precision'] if v[0]==key):
                x=60+96*j+(i*36-18)
                _line(c,x,28,x,28+34*r,[TEAL,PURPLE][i],18)
                _text(c,x,34+34*r,f'{math.degrees(r):.1f}',9,NAVY,True,'center')
                if not i:
                    _text(c,x+18,8,str(bits)+' bits',10,NAVY,True,'center')
        _line(c,20,28,484,28,GRAY)

    def traffic(c):
        _text(c,20,148,'BITS AT THE DESK',10,TEAL,True)
        _text(c,198,148,'BITS OVER ALL LINKS',10,PURPLE,True)
        for i,r in enumerate(d['costs']):
            y=120-45*i
            _text(c,20,y-10,['Direct','Via 5','Via 2'][i],11,NAVY,True)
            for j,k in enumerate(('root','traffic')):
                end=107+r[k]*34
                _line(c,107,y-15*j,end,y-15*j,[TEAL,PURPLE][j],10)
                _text(c,end+9,y-15*j-4,str(r[k]),10,NAVY,True)

    def fading(c):
        xs=[70,250,422]
        row(c,146,['TICK','FRESH PICTURE','COPY OF COPY'],xs,True)
        for i,v in enumerate(d['layer']['feedback']):
            y=119-43*i
            _text(c,70,y-6,str(i+1),11,NAVY,True,'center')
            for j,f in enumerate([d['layer']['fresh'][0],v]):
                x=xs[1+j]
                _line(c,x-60,y,x+60,y,LINE,9)
                _line(c,x-60,y,x-60+120*f,y,[TEAL,PURPLE][j],9)
                _text(c,x,y-19,'1 / '+str(round(1/f)),10,NAVY,True,'center')

    def choices(c):
        xs=[83,196,308,420]
        row(c,146,['TEAM','CLOCK 1','CLOCK 2','CLOCK 3'],xs,True)
        for i,orders in enumerate(d['teams']):
            row(c,113-i*31,[chr(65+i),*orders],xs)
            _line(c,25,104-i*31,480,104-i*31)

    def steer(c):
        row(c,145,['START','SAME NOW','FIXED TURN','STEERED'],[57,168,293,420],True)
        for i,r in enumerate(d['steering']):
            y=101-i*65
            _text(c,57,y-4,'Top' if r['u_imag']>0 else 'Bottom',11,NAVY,True,'center')
            for x,(a,b) in zip([168,293,420],[(r['Q2'],0),(r['fixed_next'],0),r['adaptive_next']]):
                c.setStrokeColor(LINE)
                c.circle(x,y,26,stroke=1,fill=0)
                _arrow(c,x,y,x+25*a,y+25*b,PURPLE if x==420 else TEAL,2)

    _DRAWERS.update(split=split,swap=swap,carry=carry,dials=dials,routes=routes,
                    rounding=rounding,traffic=traffic,fading=fading,choices=choices,steer=steer)
    CAPTIONS.update(
        split='Within one row, equal letters mean identical flash records so far. Purple marks groups with more than one possible start.',
        swap='The clues from one seat grow from one to three. Each card stands for one moving position at the start.',
        carry='One warning, two possible next warnings. Even a perfect calculator receiving the same message faces the same tie.',
        dials='Purple dots give all the possible starts when every visible hand points to zero. Each row covers the same thirty stops.',
        routes='Saved trials: 240 pictures per kind of wobble. Smaller is better. The shared slip reaches both answers unchanged.',
        rounding='Largest miss in degrees after rounding each message. Short route on the left in teal, long on the right in purple.',
        traffic='One bit sent twice costs two crossings. The helper builds a hand running at five or two times the hidden speed.',
        fading='Fraction of original contrast left after one layer per tick. Gray tracks show the full starting contrast.',
        choices='The four teams tied on the practice puzzles. Each got all 120 fresh puzzles right in this run.',
        steer='The fast hand points left for both starts. With steering, its next two possible directions are a right angle apart.')
