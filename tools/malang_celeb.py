#!/usr/bin/env python3
"""말랑 연예인 사주풀이 캐러셀 생성기 (4:5, 1080x1350)
사용: python3 tools/malang_celeb.py data.json OUTDIR  ->  01.jpg(표지) 02.jpg(명식표) 03..(본문) 마지막(신년운세 홍보 고정장)
명식표(네 기둥·십성·12운성·오행)는 birth 로 자동 계산한다(lunar_python 필요). 태어난 시를 모르면 hour 를 빼면 시주가 "?"로 나온다.
data.json: name, birth "YYYY-MM-DD", hour(선택 0~23), meta, photo, photo_y(0~1), kicker, title("\n" 으로 두 줄), cover_sub, chips[3],
  p2_text, sections[ {kicker,title,items[[소제목(" · "로 줄나눔), 풀이]x3]}  또는  {kicker,title,photos[위,아래],text} ]
풀이 글의 [[...]] 는 굵게+형광. 사진 경로는 data.json 기준 상대경로.
"""
import json, os, sys, re, math, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=R+'/malang-saju/assets'
W,H=1080,1350
CREAM=(250,241,228);APR=(231,164,92);CACAO=(118,81,60);SPR=(141,173,145);PLUM=(219,142,145);DAH=(181,71,58);INK=(70,50,38)
N='/usr/share/fonts/opentype/noto/'
def F(n,s): return ImageFont.truetype(N+n,s,index=1)
SB,SM,SK,SR='NotoSansCJK-Bold.ttc','NotoSansCJK-Medium.ttc','NotoSansCJK-Black.ttc','NotoSerifCJK-Bold.ttc'
def crop(im): return im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def fit(im,w=None,h=None):
    s=min((w/im.width) if w else 9e9,(h/im.height) if h else 9e9); return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def base():
    im=BG.copy(); d=ImageDraw.Draw(im); d.rectangle((0,0,W,17),fill=CACAO); d.rectangle((0,H-18,W,H),fill=CACAO); return im
def ctext(d,y,t,f,c):
    bb=d.textbbox((0,0),t,font=f); d.text((W/2-(bb[0]+bb[2])/2,y-bb[1]),t,font=f,fill=c); return bb[3]-bb[1]
def rr(im,box,r,fill,outline=None,width=0):
    L=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle([v*2 for v in box],radius=r*2,fill=fill,outline=outline,width=width*2)
    im.alpha_composite(L.resize((W,H),Image.LANCZOS))
import math
def stitch_rect(im,box,r,col=(196,150,110),dash=14,gap=9,width=3):
    x0,y0,x1,y1=box; pts=[]
    def seg(p,q,n):
        for i in range(n): t=i/n; pts.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    def arc(cx,cy,a0,a1,n):
        for i in range(n): a=math.radians(a0+(a1-a0)*i/n); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    seg((x0+r,y0),(x1-r,y0),400); arc(x1-r,y0+r,-90,0,40); seg((x1,y0+r),(x1,y1-r),300); arc(x1-r,y1-r,0,90,40)
    seg((x1-r,y1),(x0+r,y1),400); arc(x0+r,y1-r,90,180,40); seg((x0,y1-r),(x0,y0+r),300); arc(x0+r,y0+r,180,270,40); pts.append(pts[0])
    stitch_path(im,pts,col,dash,gap,width)
def stitch_path(im,pts,col,dash=14,gap=9,width=3):
    L=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); ld=ImageDraw.Draw(L)
    acc=0; on=True; cur=[pts[0]]
    for p,q in zip(pts,pts[1:]):
        acc+=math.dist(p,q); cur.append(q)
        if acc>=(dash if on else gap):
            if on: ld.line([(a*2,b*2) for a,b in cur],fill=col+(255,),width=width*2,joint='curve')
            on=not on; acc=0; cur=[q]
    im.alpha_composite(L.resize((W,H),Image.LANCZOS))
def stitch_line(im,p,q,col=(206,170,130),dash=12,gap=9,width=2):
    n=int(math.dist(p,q)); pts=[(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n) for i in range(n+1)]; stitch_path(im,pts,col,dash,gap,width)
def pillx(im,x,y,t,f,fill,col,padx=22,h=48):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f); rr(im,(x,y,x+w+2*padx,y+h),h/2,fill)
    d=ImageDraw.Draw(im); bb=d.textbbox((0,0),t,font=f); d.text((x+padx,y+h/2-(bb[1]+bb[3])/2),t,font=f,fill=col); return w+2*padx
def pillc(im,cx,y,t,f,fill,col,padx=40,h=72):
    d=ImageDraw.Draw(im); w=d.textlength(t,font=f); return pillx(im,cx-w/2-padx,y,t,f,fill,col,padx,h)
def runs(text):
    return [(p,i%2==1) for i,p in enumerate(re.split(r'\[\[|\]\]',text)) if p]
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
def draw_lines(im,x,y,lines,f,fb,lh,col=INK):
    d=ImageDraw.Draw(im); L=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(L); yy=y
    for ln in lines:
        xx=x
        for s,hl in ln:
            ff=fb if hl else f; w=d.textlength(s.rstrip(),font=ff)
            if hl: ld.rectangle((xx-2,yy+f.size*0.6,xx+w+2,yy+f.size*1.2),fill=(250,214,160,210))
            xx+=d.textlength(s,font=ff)
        yy+=lh
    im.alpha_composite(L); d=ImageDraw.Draw(im); yy=y
    for ln in lines:
        xx=x
        for s,hl in ln:
            ff=fb if hl else f; d.text((xx,yy),s,font=ff,fill=col); xx+=d.textlength(s,font=ff)
        yy+=lh
    return yy
BG=Image.blend(Image.open(A+'/bg.png').convert('RGBA').resize((W,H),Image.LANCZOS),Image.new('RGBA',(W,H),(255,253,247,255)),0.78)
LOGO=crop(Image.open(A+'/work/logo.png').convert('RGBA'))
IC=[Image.open(f'{A}/ilgan/{i:02d}.png').convert('RGBA') for i in range(10)]
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True); JD=os.path.dirname(os.path.abspath(sys.argv[1]))
def P(p): return p if os.path.isabs(p) else os.path.join(JD,p)
EL={'목':SPR,'화':DAH,'토':APR,'금':PLUM,'수':CACAO}
GS='甲乙丙丁戊己庚辛壬癸'; ZS='子丑寅卯辰巳午未申酉戌亥'; GK='갑을병정무기경신임계'; ZK='자축인묘진사오미신유술해'; E5='목화토금수'
GAN={c:(GK[i],E5[i//2]) for i,c in enumerate(GS)}
JI={c:(ZK[i],'수토목목토화화토금금토수'[i]) for i,c in enumerate(ZS)}
MAIN=dict(zip(ZS,'癸己甲乙戊丙丁己庚辛戊壬'))
def sip(day,g):
    a,b=GS.index(day),GS.index(g); rel=(b//2-a//2)%5; same=a%2==b%2
    return [('비견','겁재'),('식신','상관'),('편재','정재'),('편관','정관'),('편인','정인')][rel][0 if same else 1]
UN=['장생','목욕','관대','건록','제왕','쇠','병','사','묘','절','태','양']; START=dict(zip(GS,[11,6,2,9,2,9,5,0,8,3]))
def unseong(day,z):
    k=ZS.index(z)-START[day]; return UN[(k if GS.index(day)%2==0 else -k)%12]
def chart_data():
    from lunar_python import Solar
    y,m,dd=map(int,D['birth'].split('-')); hr=D.get('hour'); e=Solar.fromYmdHms(y,m,dd,12 if hr is None else hr,0,0).getLunar().getEightChar()
    ps=[('시주',e.getTime() if hr is not None else '??'),('일주',e.getDay()),('월주',e.getMonth()),('년주',e.getYear())]; day=e.getDay()[0]; out=[]; cnt=dict.fromkeys(E5,0)
    for lab,p in ps:
        if p=='??': out.append([lab,'?','?','모름','모름','-']); continue
        g,z=p; cnt[GAN[g][1]]+=1; cnt[JI[z][1]]+=1
        out.append([lab,g,z,'일간' if lab=='일주' else sip(day,g),sip(day,MAIN[z]),unseong(day,z)])
    return out,[[k,cnt[k]] for k in E5],GS.index(day)
PILLARS,OHAENG,DAY=chart_data(); ILGAN=''.join(GAN[GS[DAY]])
_y,_m,_d=map(int,D['birth'].split('-')); _zs='자축인묘진사오미신유술해'
P2SUB=f"{_y}년 {_m}월 {_d}일생 · "+("태어난 시는 알려지지 않았어요" if D.get('hour') is None else _zs[((D['hour']+1)//2)%12]+'시생')
SECS=D['sections']; TOT=len(SECS)+3
def tr(im,cx,y,t,f,c,trk=-3):
    d=ImageDraw.Draw(im); ws=[d.textlength(ch,font=f) for ch in t]; tot=sum(ws)+trk*(len(t)-1); bb=d.textbbox((0,0),t,font=f); x=cx-tot/2
    for ch,w in zip(t,ws): d.text((x,y-bb[1]),ch,font=f,fill=c); x+=w+trk
    return bb[3]-bb[1]
def hdr(im,pg):
    d=ImageDraw.Draw(im); lg=fit(LOGO,h=44); im.alpha_composite(lg,(70,84-lg.height//2)); d=ImageDraw.Draw(im)
    fm=F(SM,24); meta=f"{D['meta']}  {pg} / {TOT}"; d.text((1010-d.textlength(meta,font=fm),70),meta,font=fm,fill=(130,104,86)); d.line((70,134,1010,134),fill=(214,196,170),width=2)
# ---- cover
def cover():
    im=base(); lg=fit(LOGO,h=56); im.alpha_composite(lg,((W-lg.width)//2,50))
    TL=D['title'].split('\n'); src=Image.open(P(D['photo'])).convert('RGB') if os.path.exists(P(D.get('photo','-'))) else Image.new('RGB',(940,800),(232,220,204)); pw,phh=940,(800 if len(TL)==1 else 690)
    sc=max(pw/src.width,phh/src.height); src=src.resize((round(src.width*sc),round(src.height*sc)),Image.LANCZOS)
    ox=(src.width-pw)//2; oy=int((src.height-phh)*D.get('photo_y',0.5)); ph=src.crop((ox,oy,ox+pw,oy+phh)).convert('RGBA')
    px=(W-pw)//2; py=132; m=Image.new('L',ph.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,phh-1),34,fill=255); ph.putalpha(m)
    im.alpha_composite(ph,(px,py)); rr(im,(px-1,py-1,px+pw+1,py+phh+1),35,None,outline=CACAO+(255,),width=3)
    y=py+phh-32; pillc(im,W/2,y,D['kicker'],F(SK,32),DAH,(255,255,255),h=64)
    y=py+phh+62
    for k,t in enumerate(TL):
        ft=F(SK,112 if len(TL)==1 else 104); d=ImageDraw.Draw(im)
        while d.textlength(t,font=ft)-6*len(t)>960: ft=F(SK,ft.size-2)
        h=tr(im,W/2,y,t,ft,DAH if (k==1) else CACAO,-6); y+=h+(22 if k<len(TL)-1 else 30)
    tr(im,W/2,y,D['cover_sub'],F(SB,36),INK,-1)
    # keyword chips
    d=ImageDraw.Draw(im); f=F(SB,28); ws=[d.textlength(t,font=f)+52 for t in D['chips']]; x=W/2-(sum(ws)+18*(len(ws)-1))/2; y+=74
    for t,w,c in zip(D['chips'],ws,(CACAO,SPR,APR)):
        pillx(im,x,y,t,f,c,(255,255,255),padx=26,h=56); x+=w+18
    return im
# ---- chart page
def chart():
    im=base(); hdr(im,2); d=ImageDraw.Draw(im)
    tr(im,W/2,166,D.get('p2_title',D['name']+'의 사주 명식'),F(SK,62),CACAO,-3); tr(im,W/2,248,P2SUB,F(SM,27),(130,104,86),-1)
    cols=PILLARS; ty=304; bh=520; box=(70,ty,1010,ty+bh); rr(im,box,30,(255,251,244,245)); stitch_rect(im,box,30)
    LW=130; x0=70+LW; cw=(1010-x0-20)/4; s=150
    rows=[('',ty+18,52),('십성',ty+70,44),('천간',ty+118,s),('지지',ty+280,s),('십성',ty+438,44)]
    rr(im,(70+14,ty+62,1010-14,ty+62+52),14,(244,232,214,255)); rr(im,(70+14,ty+434,1010-14,ty+434+52),14,(244,232,214,255))
    d=ImageDraw.Draw(im); fl=F(SB,24)
    for lab,yy,hh in rows:
        if lab: bb=d.textbbox((0,0),lab,font=fl); d.text((70+LW/2+6-(bb[0]+bb[2])/2,yy+hh/2-(bb[1]+bb[3])/2+(4 if hh==44 else 0)),lab,font=fl,fill=(150,118,92))
    def cen(cx,cy,t,f,c):
        bb=d.textbbox((0,0),t,font=f); d.text((cx-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),t,font=f,fill=c)
    for i,(lab,g,j,gs,js,un) in enumerate(cols):
        cx=x0+cw*i+cw/2; unk=g=='?'; me=lab=='일주'
        if me: rr(im,(cx-cw/2+8,ty+12,cx+cw/2-8,ty+bh-12),22,None,outline=DAH+(255,),width=3)
        d=ImageDraw.Draw(im); cen(cx,ty+40,lab+(' (나)' if me else ''),F(SB,26),DAH if me else (130,104,86))
        cen(cx,ty+88,gs,F(SB,26),DAH if gs=='일간' else INK)
        for k,ch in enumerate((g,j)):
            cy=ty+118+k*162
            if unk: rr(im,(cx-s/2,cy,cx+s/2,cy+s),24,(236,226,212,255)); d=ImageDraw.Draw(im); cen(cx,cy+s/2,'?',F(SB,70),(180,160,140))
            else:
                kr,el=(GAN if k==0 else JI)[ch]; rr(im,(cx-s/2,cy,cx+s/2,cy+s),24,EL[el]+(255,)); d=ImageDraw.Draw(im)
                cen(cx,cy+60,ch,F(SR,88),(255,255,255)); cen(cx,cy+124,kr+el,F(SB,24),(255,255,255))
        cen(cx,ty+460,js if unk else f'{js} · {un}',F(SB,26),INK)
    # ohaeng bar
    y=ty+bh+26; fs=F(SB,28); d.text((84,y+8),'오행 분포',font=fs,fill=CACAO); x=234; gw=(1010-x-4*12)/5
    for el,n in OHAENG:
        rr(im,(x,y,x+gw,y+54),27,(EL[el] if n else (226,214,198))+(255,)); d=ImageDraw.Draw(im); cen(x+gw/2,y+27,f'{el} {n}',F(SB,28),(255,255,255)); x+=gw+12
    # hamster box
    by=y+80; box=(70,by,1010,1300); rr(im,box,30,(255,251,244,245)); stitch_rect(im,box,30)
    bhh=1300-by; ic=fit(IC[DAY],w=170,h=170); iy=by+(bhh-170-50)//2; im.alpha_composite(ic,(100+(170-ic.width)//2,iy)); pillc(im,185,iy+182,ILGAN+' 햄찌',F(SB,24),CACAO,(255,255,255),padx=18,h=40)
    d=ImageDraw.Draw(im); f=F(SM,28); fb=F(SB,28); lines=wrap(d,D['p2_text'],f,fb,1010-300-44); LH=42
    draw_lines(im,300,by+(bhh-len(lines)*LH)//2+2,lines,f,fb,LH)
    return im
# ---- section page (table)
def section(pg,p):
    im=base(); hdr(im,pg); d=ImageDraw.Draw(im)
    pillc(im,W/2,160,p['kicker'],F(SK,30),DAH,(255,255,255),h=54)
    tr(im,W/2,236,p['title'],F(SK,64),CACAO,-3)
    f=F(SM,30); fb=F(SB,30); LH=46; C1=210; top=336; bot=1300; x0,x1=70,1010
    blocks=[(lab,wrap(d,txt,f,fb,x1-x0-C1-64)) for lab,txt,*_ in p['items']]
    n=len(blocks); IH=256; imgs=[it[2] if len(it)>2 else None for it in p['items']]
    need=[len(l)*LH+44+(IH+16 if g else 0) for (_,l),g in zip(blocks,imgs)]
    fixed=sum(h for h,g in zip(need,imgs) if g); free=[i for i,g in enumerate(imgs) if not g]
    rhs=[need[i] if imgs[i] else (bot-top-fixed)/len(free) for i in range(n)]
    for i in free:
        if need[i]>rhs[i]: print('OVERFLOW',pg,i)
    ys=[top+sum(rhs[:i]) for i in range(n)]
    rr(im,(x0,top,x1,bot),30,(255,251,244,255)); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((x0,top,x1,bot),30,fill=(246,233,214,255))
    L.paste((0,0,0,0),(x0+C1,0,W,H)); im.alpha_composite(L); stitch_rect(im,(x0,top,x1,bot),30,width=3)
    stitch_line(im,(x0+C1,top+16),(x0+C1,bot-16))
    cols=(DAH,APR,SPR)
    for i,(lab,lines) in enumerate(blocks):
        y=ys[i]; rh=rhs[i]
        if i: stitch_line(im,(x0+16,y),(x1-16,y))
        cx=x0+C1/2; parts=lab.split(' · '); bh2=84+16+len(parts)*40; cy=y+(rh-bh2)/2
        rr(im,(cx-42,cy,cx+42,cy+84),42,cols[i%3]+(255,)); d=ImageDraw.Draw(im)
        t=f'{i+1:02d}'; fn=F(SK,40); bb=d.textbbox((0,0),t,font=fn); d.text((cx-(bb[0]+bb[2])/2,cy+42-(bb[1]+bb[3])/2),t,font=fn,fill=(255,255,255))
        for k,pt in enumerate(parts):
            fp=F(SK,30); 
            while d.textlength(pt,font=fp)>C1-24: fp=F(SK,fp.size-1)
            bb=d.textbbox((0,0),pt,font=fp); d.text((cx-(bb[0]+bb[2])/2,cy+100+k*40-bb[1]+4),pt,font=fp,fill=CACAO)
        g=imgs[i]; th=len(lines)*LH+(IH+16 if g else 0); ty=y+(rh-th)/2+2
        yy=draw_lines(im,x0+C1+34,ty,lines,f,fb,LH)
        if g:
            tw=x1-x0-C1-64; gw=(tw-14)//len(g); gx=x0+C1+34; gy=int(yy+12)
            for q in g:
                t=Image.open(P(q)).convert('RGB'); sc=max(gw/t.width,IH/t.height); t=t.resize((round(t.width*sc)+1,round(t.height*sc)+1),Image.LANCZOS)
                ox=(t.width-gw)//2; oy=(t.height-IH)//2; t=t.crop((ox,oy,ox+gw,oy+IH)).convert('RGBA')
                m=Image.new('L',t.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,gw-1,IH-1),18,fill=255); t.putalpha(m); im.alpha_composite(t,(gx,gy))
                rr(im,(gx-1,gy-1,gx+gw+1,gy+IH+1),19,None,outline=CACAO+(255,),width=2); gx+=gw+14
    return im
def photo(pg,p):
    im=base(); hdr(im,pg); d=ImageDraw.Draw(im)
    pillc(im,W/2,160,p['kicker'],F(SK,30),DAH,(255,255,255),h=54); tr(im,W/2,236,p['title'],F(SK,64),CACAO,-3)
    y=330; gw,gh=940,380
    for q,fy in zip(p['photos'],p.get('photos_y',[0.5]*9)):
        t=Image.open(P(q)).convert('RGB'); sc=max(gw/t.width,gh/t.height); t=t.resize((round(t.width*sc)+1,round(t.height*sc)+1),Image.LANCZOS)
        ox=(t.width-gw)//2; oy=int((t.height-gh)*fy); t=t.crop((ox,oy,ox+gw,oy+gh)).convert('RGBA')
        m=Image.new('L',t.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,gw-1,gh-1),26,fill=255); t.putalpha(m); im.alpha_composite(t,(70,y))
        rr(im,(69,y-1,70+gw+1,y+gh+1),27,None,outline=CACAO+(255,),width=3); y+=gh+16
    box=(70,y+4,1010,1300); rr(im,box,28,(255,251,244,245)); stitch_rect(im,box,28)
    d=ImageDraw.Draw(im); f=F(SM,29); fb=F(SB,29); LH=44; lines=wrap(d,p['text'],f,fb,860)
    if len(lines)*LH+30>1300-y-4: print('OVERFLOW',pg)
    draw_lines(im,110,y+4+(1300-y-4-len(lines)*LH)/2+2,lines,f,fb,LH)
    return im
pages=[cover(),chart()]+[(photo if 'photos' in p else section)(i+3,p) for i,p in enumerate(SECS)]
for i,im in enumerate(pages): im.convert('RGB').save(f'{OUT}/{i+1:02d}.jpg',quality=93)
shutil.copy(R+'/malang-saju/fixed/last_promo.jpg',f'{OUT}/{len(pages)+1:02d}.jpg')
print('pillars',PILLARS); print('saved',len(pages)+1,'pages ->',OUT)
