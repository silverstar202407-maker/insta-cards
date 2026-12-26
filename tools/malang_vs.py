#!/usr/bin/env python3
"""말랑햄찌 vs 딱딱햄찌 — 일간별 대비형 카드뉴스 (4:5, 1080x1350, 10장)
사용: python3 tools/malang_vs.py data.json OUTDIR
구성: 표지 / 전제(올해 글자·돈 별 표) / 일간 2개씩 5장(딱딱 3 + 말랑 2) / 처방 / 달 표 / 고정 홍보장
"""
import json, os, sys, re, math, shutil
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=R+'/malang-saju/assets'
W,H=1080,1350
CREAM=(250,241,228);APR=(231,164,92);CACAO=(118,81,60);SPR=(141,173,145);PLUM=(219,142,145);DAH=(181,71,58);INK=(70,50,38)
SLATE=(92,104,118);GOLD=(214,150,52);MUTE=(130,104,86)
N='/usr/share/fonts/opentype/noto/'
def F(n,s): return ImageFont.truetype(N+n,s,index=1)
SB,SM,SK,SR='NotoSansCJK-Bold.ttc','NotoSansCJK-Medium.ttc','NotoSansCJK-Black.ttc','NotoSerifCJK-Bold.ttc'
def crop(im): return im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def fit(im,w=None,h=None):
    s=min((w/im.width) if w else 9e9,(h/im.height) if h else 9e9); return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def rr(im,box,r,fill,outline=None,width=0):
    L=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle([v*2 for v in box],radius=r*2,fill=fill,outline=outline,width=width*2)
    im.alpha_composite(L.resize((W,H),Image.LANCZOS))
def stitch_path(im,pts,col,dash=14,gap=9,width=3):
    L=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); ld=ImageDraw.Draw(L); acc=0; on=True; cur=[pts[0]]
    for p,q in zip(pts,pts[1:]):
        acc+=math.dist(p,q); cur.append(q)
        if acc>=(dash if on else gap):
            if on: ld.line([(a*2,b*2) for a,b in cur],fill=col+(255,),width=width*2,joint='curve')
            on=not on; acc=0; cur=[q]
    im.alpha_composite(L.resize((W,H),Image.LANCZOS))
def stitch_rect(im,box,r,col=(196,150,110),dash=14,gap=9,width=3):
    x0,y0,x1,y1=box; pts=[]
    def seg(p,q,n):
        for i in range(n): t=i/n; pts.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    def arc(cx,cy,a0,a1,n):
        for i in range(n): a=math.radians(a0+(a1-a0)*i/n); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    seg((x0+r,y0),(x1-r,y0),400); arc(x1-r,y0+r,-90,0,40); seg((x1,y0+r),(x1,y1-r),300); arc(x1-r,y1-r,0,90,40)
    seg((x1-r,y1),(x0+r,y1),400); arc(x0+r,y1-r,90,180,40); seg((x0,y1-r),(x0,y0+r),300); arc(x0+r,y0+r,180,270,40); pts.append(pts[0])
    stitch_path(im,pts,col,dash,gap,width)
def stitch_line(im,p,q,col=(206,170,130),dash=12,gap=9,width=2):
    n=int(math.dist(p,q)); pts=[(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n) for i in range(n+1)]; stitch_path(im,pts,col,dash,gap,width)
def pillx(im,x,y,t,f,fill,col,padx=22,h=48):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f); rr(im,(x,y,x+w+2*padx,y+h),h/2,fill+(255,) if len(fill)==3 else fill)
    d=ImageDraw.Draw(im); bb=d.textbbox((0,0),t,font=f); d.text((x+padx,y+h/2-(bb[1]+bb[3])/2),t,font=f,fill=col); return w+2*padx
def pillc(im,cx,y,t,f,fill,col,padx=40,h=72):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f); return pillx(im,cx-w/2-padx,y,t,f,fill,col,padx,h)
def runs(text): return [(p,i%2==1) for i,p in enumerate(re.split(r'\[\[|\]\]',text)) if p]
def wrap(d,text,f,fb,maxw):
    words=[]
    for seg,hl in runs(text):
        if seg.startswith(' ') and words: words[-1][2]=True
        toks=seg.split(' ')
        for i,t in enumerate(toks):
            if t=='': continue
            words.append([t,hl,i<len(toks)-1])
        if seg.endswith(' ') and words: words[-1][2]=True
    lines=[];cur=[];w=0
    for t,hl,sp in words:
        ff=fb if hl else f; tw=d.textlength(t,font=ff)
        if cur and w+tw>maxw: lines.append(cur);cur=[];w=0
        s=t+(' ' if sp else ''); cur.append((s,hl)); w+=d.textlength(s,font=ff)
    if cur: lines.append(cur)
    return lines
def draw_lines(im,x,y,lines,f,fb,lh,col=INK,hl=(250,214,160,255)):
    d=ImageDraw.Draw(im); yy=y
    for ln in lines:
        xx=x
        for s,h in ln:
            ff=fb if h else f; w=d.textlength(s.rstrip(),font=ff)
            if h: d.rectangle((xx-2,yy+f.size*0.62,xx+w+2,yy+f.size*1.22),fill=hl)
            xx+=d.textlength(s,font=ff)
        yy+=lh
    yy=y
    for ln in lines:
        xx=x
        for s,h in ln:
            ff=fb if h else f; d.text((xx,yy),s,font=ff,fill=col); xx+=d.textlength(s,font=ff)
        yy+=lh
    return yy
def tr(im,cx,y,t,f,c,trk=-3,left=None):
    d=ImageDraw.Draw(im); ws=[d.textlength(ch,font=f) for ch in t]; tot=sum(ws)+trk*(len(t)-1); bb=d.textbbox((0,0),t,font=f); x=left if left is not None else cx-tot/2
    for ch,w in zip(t,ws): d.text((x,y-bb[1]),ch,font=f,fill=c); x+=w+trk
    return bb[3]-bb[1]
def cen(d,cx,cy,t,f,c):
    bb=d.textbbox((0,0),t,font=f); d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),t,font=f,fill=c)
_lin=Image.open(A+'/bg.png').convert('RGBA').resize((W,H),Image.LANCZOS)
BGS={'warm':Image.blend(_lin,Image.new('RGBA',(W,H),(255,253,247,255)),0.78),
     'soft':Image.blend(_lin,Image.new('RGBA',(W,H),(255,246,222,255)),0.72),
     'hard':Image.blend(_lin,Image.new('RGBA',(W,H),(234,238,242,255)),0.80)}
LOGO=crop(Image.open(A+'/work/logo.png').convert('RGBA'))
IC=[crop(Image.open(f'{A}/ilgan/{i:02d}.png').convert('RGBA')) for i in range(10)]
def gif0(p): return crop(Image.open(p).convert('RGBA'))
GOOD=gif0(A+'/reel/money_good.gif'); BAD=gif0(A+'/reel/money_bad.gif'); MAIN=gif0(A+'/hamster.gif')
GK='갑을병정무기경신임계'; GS='甲乙丙丁戊己庚辛壬癸'; EK='나무 나무 불 불 흙 흙 쇠 쇠 물 물'.split(); EO='목목화화토토금금수수'
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True); TOT=D['total']
def base(tone='warm'):
    im=BGS[tone].copy(); d=ImageDraw.Draw(im); d.rectangle((0,0,W,17),fill=CACAO); d.rectangle((0,H-18,W,H),fill=CACAO); return im
def hdr(im,pg):
    lg=fit(LOGO,h=44); im.alpha_composite(lg,(70,84-lg.height//2)); d=ImageDraw.Draw(im)
    fm=F(SM,24); meta=f"{D['meta']}  {pg} / {TOT}"; d.text((1010-d.textlength(meta,font=fm),70),meta,font=fm,fill=MUTE); d.line((70,134,1010,134),fill=(214,196,170),width=2)
def cover():
    c=D['cover']; im=base(); lg=fit(LOGO,h=60); im.alpha_composite(lg,((W-lg.width)//2,52))
    pillc(im,W/2,142,c['kicker'],F(SK,32),CACAO,(255,255,255),h=62)
    y=242
    for t,col in zip(c['title'],(CACAO,DAH)):
        ft=F(SK,104); d=ImageDraw.Draw(im)
        while d.textlength(t,font=ft)-6*len(t)>960: ft=F(SK,ft.size-2)
        y+=tr(im,W/2,y,t,ft,col,-6)+26
    # 대결 판
    top=y+18; bot=1058; box=(70,top,1010,bot)
    rr(im,(70,top,540,bot),34,(255,240,205,255)); rr(im,(540,top,1010,bot),34,(226,231,237,255))
    ImageDraw.Draw(im).rectangle((505,top,575,bot),fill=(255,240,205)); ImageDraw.Draw(im).rectangle((540,top,575,bot),fill=(226,231,237))
    stitch_rect(im,box,34); stitch_line(im,(540,top+18),(540,bot-18))
    hh=bot-top-150
    for cx,g,lab,sub,col in ((305,GOOD,'말랑햄찌','돈이 술술 들어오는 일간',GOLD),(775,BAD,'딱딱햄찌','지갑 단속이 필요한 일간',SLATE)):
        g2=fit(g,w=400,h=hh); im.alpha_composite(g2,(cx-g2.width//2,top+26+(hh-g2.height)//2))
        pillc(im,cx,bot-128,lab,F(SK,34),col,(255,255,255),padx=30,h=58)
        d=ImageDraw.Draw(im); cen(d,cx,bot-40,sub,F(SB,26),INK)
    rr(im,(540-52,(top+bot)//2-90,540+52,(top+bot)//2+14),52,DAH+(255,)); d=ImageDraw.Draw(im); cen(d,540,(top+bot)//2-40,'VS',F(SK,46),(255,255,255))
    tr(im,W/2,1090,c['sub'],F(SB,36),INK,-1)
    d=ImageDraw.Draw(im); f=F(SB,28); ws=[d.textlength(t,font=f)+52 for t in c['chips']]; x=W/2-(sum(ws)+18*(len(ws)-1))/2
    for t,w,col in zip(c['chips'],ws,(CACAO,SPR,APR)):
        pillx(im,x,1166,t,f,col,(255,255,255),padx=26,h=56); x+=w+18
    tr(im,W/2,1256,c['foot'],F(SM,26),MUTE,-1)
    return im
def title(im,p,col=DAH):
    pillc(im,W/2,160,p['kicker'],F(SK,30),col,(255,255,255),h=54)
    tr(im,W/2,236,p['title'],F(SK,64),CACAO,-3)
    if p.get('sub'): tr(im,W/2,322,p['sub'],F(SB,30),col,-1)
def premise(pg,p):
    im=base(); hdr(im,pg); title(im,p); d=ImageDraw.Draw(im)
    # 한자 칩 두 개
    y=372; s=132
    for cx,ch,kr,ex,col in ((300,'丁','정화','작은 불, 촛불과 등불',DAH),(780,'未','미토','한여름의 뜨거운 흙',APR)):
        rr(im,(cx-210,y,cx+210,y+s),28,(255,251,244,255)); stitch_rect(im,(cx-210,y,cx+210,y+s),28)
        rr(im,(cx-190,y+18,cx-190+114,y+s-18),22,col+(255,)); d=ImageDraw.Draw(im); cen(d,cx-133,y+s/2-4,ch,F(SR,70),(255,255,255))
        d.text((cx-56,y+26),kr,font=F(SK,40),fill=CACAO); d.text((cx-56,y+82),ex,font=F(SM,24),fill=MUTE)
    # 설명
    f=F(SM,29); fb=F(SB,29); lines=wrap(d,p['lead'],f,fb,900); yy=draw_lines(im,90,528,lines,f,fb,44)
    # 표
    top=yy+20; rows=p['rows']; rh=84; hd=56; bot=top+hd+rh*len(rows); box=(70,top,1010,bot)
    rr(im,box,26,(255,251,244,255)); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((70,top,1010,top+hd+26),26,fill=CACAO+(255,)); L.paste((0,0,0,0),(0,top+hd,W,H)); im.alpha_composite(L)
    d=ImageDraw.Draw(im); X=(70,360,620,1010)
    for i,t in enumerate(p['head']): cen(d,(X[i]+X[i+1])/2,top+hd/2-2,t,F(SB,26),(255,255,255))
    for i,(el,mine,res,mark) in enumerate(rows):
        y0=top+hd+rh*i
        if i: stitch_line(im,(86,y0),(994,y0))
        a,b=IC[i*2],IC[i*2+1]; a=fit(a,h=62); b=fit(b,h=62); im.alpha_composite(a,(92,int(y0+rh/2-31))); im.alpha_composite(b,(92+a.width-8,int(y0+rh/2-31)))
        d=ImageDraw.Draw(im); d.text((232,y0+9),el,font=F(SK,28),fill=CACAO); d.text((232,y0+46),GK[i*2]+'·'+GK[i*2+1],font=F(SM,22),fill=MUTE)
        cen(d,(X[1]+X[2])/2,y0+rh/2-2,mine,F(SB,28),INK)
        col={'o':GOLD,'x':SLATE,'t':APR}[mark]; lab={'o':'말랑','x':'딱딱','t':'딱딱'}[mark]
        w=pillx(im,X[2]+24,y0+rh/2-22,lab,F(SK,22),col,(255,255,255),padx=16,h=44); d=ImageDraw.Draw(im)
        bb=d.textbbox((0,0),res,font=F(SB,26)); d.text((X[2]+24+w+14,y0+rh/2-(bb[1]+bb[3])/2-2),res,font=F(SB,26),fill=INK)
    stitch_rect(im,box,26)
    # 일간 찾는 법
    by=bot+24; box=(70,by,1010,1300); rr(im,box,26,(255,244,220,255)); stitch_rect(im,box,26)
    m=fit(MAIN,h=1300-by-28); im.alpha_composite(m,(96,by+14)); d=ImageDraw.Draw(im)
    f=F(SM,27); fb=F(SB,27); lines=wrap(d,p['how'],f,fb,1010-96-m.width-50); LH=40
    draw_lines(im,96+m.width+24,by+(1300-by-len(lines)*LH)/2-2,lines,f,fb,LH)
    if bot+24+len(lines)*LH+20>1300: print('OVERFLOW premise')
    return im
def pair(pg,p):
    hard=p['tone']=='hard'; col=SLATE if hard else GOLD; hlc=(214,224,234,255) if hard else (255,220,150,255)
    im=base(p['tone']); hdr(im,pg); title(im,p,col)
    # 제목 옆 작은 햄찌
    g=fit(BAD if hard else GOOD,h=150); im.alpha_composite(g,(1010-g.width,148))
    top=378; gap=22; ch=(1300-top-gap)/2; d=ImageDraw.Draw(im)
    for k,it in enumerate(p['items']):
        y0=top+k*(ch+gap); y1=y0+ch; i=it['i']; box=(70,y0,1010,y1)
        rr(im,box,30,(255,252,246,255)); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle(box,30,fill=((228,234,240,255) if hard else (255,238,200,255))); L.paste((0,0,0,0),(70+214,0,W,H)); im.alpha_composite(L)
        stitch_rect(im,box,30); stitch_line(im,(284,y0+16),(284,y1-16))
        ic=fit(IC[i],w=170,h=170); cx=177; iy=y0+(ch-170-118)/2; im.alpha_composite(ic,(int(cx-ic.width/2),int(iy+(170-ic.height)/2)))
        d=ImageDraw.Draw(im); cen(d,cx,iy+170+38,GK[i]+EO[i],F(SK,40),CACAO); 
        rr(im,(cx-34,iy+170+72,cx+34,iy+170+118),14,col+(255,)); d=ImageDraw.Draw(im); cen(d,cx,iy+170+93,GS[i],F(SR,32),(255,255,255))
        # 오른쪽
        x=314; mw=1010-x-30; f=F(SM,30); fb=F(SB,30); LH=44
        body=wrap(d,it['body'],f,fb,mw); tip=wrap(d,it['tip'],F(SB,27),F(SB,27),mw-132)
        hgt=52+18+len(body)*LH+20+max(48,len(tip)*38)
        if hgt>ch-30: print('OVERFLOW',pg,k,hgt,ch)
        yy=y0+(ch-hgt)/2
        tr(im,0,yy,it['head'],F(SK,40),DAH if not hard else (72,84,100),-2,left=x); yy+=52+18
        yy=draw_lines(im,x,yy,body,f,fb,LH,hl=hlc)+20
        stitch_line(im,(x,yy-10),(1010-30,yy-10)); yy+=6
        pillx(im,x,yy,'말랑 팁',F(SK,22),SPR,(255,255,255),padx=16,h=42)
        draw_lines(im,x+132,yy+2,tip,F(SB,27),F(SB,27),38,col=CACAO)
    return im
def remedy(pg,p):
    im=base(); hdr(im,pg); title(im,p); d=ImageDraw.Draw(im)
    f=F(SM,32); fb=F(SB,32); LH=50; C1=230; top=378; x0,x1=70,1010
    note=wrap(d,p['note'],F(SM,27),F(SB,27),1010-96-150-60); nh=max(150,len(note)*40+44); bot=1300-nh-22
    n=len(p['items']); rh=(bot-top)/n
    rr(im,(x0,top,x1,bot),30,(255,251,244,255)); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((x0,top,x1,bot),30,fill=(246,233,214,255)); L.paste((0,0,0,0),(x0+C1,0,W,H)); im.alpha_composite(L)
    stitch_rect(im,(x0,top,x1,bot),30); stitch_line(im,(x0+C1,top+16),(x0+C1,bot-16))
    for k,(e,txt) in enumerate(p['items']):
        y=top+rh*k
        if k: stitch_line(im,(x0+16,y),(x1-16,y))
        a=fit(IC[e*2],h=84); b=fit(IC[e*2+1],h=84); cx=x0+C1/2; tw=a.width+b.width-10; iy=y+(rh-84-82)/2
        im.alpha_composite(a,(int(cx-tw/2),int(iy))); im.alpha_composite(b,(int(cx-tw/2+a.width-10),int(iy))); d=ImageDraw.Draw(im)
        cen(d,cx,iy+84+30,EK[e*2]+' 일간',F(SK,30),CACAO); cen(d,cx,iy+84+68,GK[e*2]+EO[e*2]+'·'+GK[e*2+1]+EO[e*2],F(SM,22),MUTE)
        lines=wrap(d,txt,f,fb,x1-x0-C1-64)
        if len(lines)*LH>rh-24: print('OVERFLOW remedy',k)
        draw_lines(im,x0+C1+34,y+(rh-len(lines)*LH)/2,lines,f,fb,LH)
    by=bot+22; box=(70,by,1010,1300); rr(im,box,26,(255,244,220,255)); stitch_rect(im,box,26)
    m=fit(MAIN,h=nh-28); im.alpha_composite(m,(96,by+14)); draw_lines(im,96+m.width+24,by+(nh-len(note)*40)/2-2,note,F(SM,27),F(SB,27),40)
    return im
def months(pg,p):
    im=base(); hdr(im,pg); title(im,p); d=ImageDraw.Draw(im)
    top=378; hd=64; rows=p['rows']; f=F(SM,26); fb=F(SB,26)
    note=wrap(d,p['note'],f,fb,860); nh=len(note)*38+40; cta=78; bot=1300-cta-18-nh-18
    rh=(bot-top-hd)/len(rows); box=(70,top,1010,bot); X=(70,330,670,1010)
    rr(im,box,26,(255,251,244,255))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(L); ld.rounded_rectangle(box,26,fill=(255,238,200,255)); L.paste((0,0,0,0),(0,0,X[1],H)); L.paste((0,0,0,0),(X[2],0,W,H)); im.alpha_composite(L)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(L); ld.rounded_rectangle(box,26,fill=(228,234,240,255)); L.paste((0,0,0,0),(0,0,X[2],H)); im.alpha_composite(L)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((70,top,1010,top+hd+26),26,fill=CACAO+(255,)); L.paste((0,0,0,0),(0,top+hd,W,H)); im.alpha_composite(L)
    d=ImageDraw.Draw(im)
    for i,t in enumerate(p['head']): cen(d,(X[i]+X[i+1])/2,top+hd/2-2,t,F(SB,27),(255,255,255))
    for i,(good,gs,bad,bs) in enumerate(rows):
        y0=top+hd+rh*i
        if i: stitch_line(im,(86,y0),(994,y0))
        a=fit(IC[i*2],h=74); b=fit(IC[i*2+1],h=74); im.alpha_composite(a,(88,int(y0+rh/2-37))); im.alpha_composite(b,(88+a.width-10,int(y0+rh/2-37)))
        d=ImageDraw.Draw(im); tx=88+a.width+b.width; d.text((tx,y0+rh/2-40),EK[i*2],font=F(SK,30),fill=CACAO); d.text((tx,y0+rh/2+4),GK[i*2]+'·'+GK[i*2+1],font=F(SM,23),fill=MUTE)
        cen(d,(X[1]+X[2])/2,y0+rh/2-20,good,F(SK,40),DAH); cen(d,(X[1]+X[2])/2,y0+rh/2+30,gs,F(SM,22),MUTE)
        cen(d,(X[2]+X[3])/2,y0+rh/2-20,bad,F(SK,40),(72,84,100)); cen(d,(X[2]+X[3])/2,y0+rh/2+30,bs,F(SM,22),MUTE)
    stitch_rect(im,box,26); stitch_line(im,(X[1],top+hd+10),(X[1],bot-14)); stitch_line(im,(X[2],top+hd+10),(X[2],bot-14))
    draw_lines(im,110,bot+26,note,f,fb,38)
    rr(im,(70,1300-cta,1010,1300),22,DAH+(255,)); d=ImageDraw.Draw(im); cen(d,540,1300-cta/2-3,p['cta'],F(SK,34),(255,255,255))
    return im
FN={'premise':premise,'pair':pair,'remedy':remedy,'months':months}
pages=[cover()]+[FN[p['type']](i+2,p) for i,p in enumerate(D['pages'])]
for i,im in enumerate(pages): im.convert('RGB').save(f'{OUT}/{i+1:02d}.jpg',quality=93)
shutil.copy(R+'/malang-saju/fixed/last_promo.jpg',f'{OUT}/{len(pages)+1:02d}.jpg')
print('saved',len(pages)+1)
