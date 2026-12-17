import json, os, sys, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=os.path.join(ROOT,'malang-saju','assets')
W,H=1080,1350
CREAM=(250,241,228);APR=(231,164,92);CACAO=(118,81,60);SPR=(141,173,145);PLUM=(219,142,145);DAH=(181,71,58);INK=(70,50,38)
N='/usr/share/fonts/opentype/noto/'
def F(n,s): return ImageFont.truetype(N+n,s,index=1)
SB,SM,SK,SR='NotoSansCJK-Bold.ttc','NotoSansCJK-Medium.ttc','NotoSansCJK-Black.ttc','NotoSerifCJK-Bold.ttc'
def crop(im): return im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
def fit(im,w=None,h=None):
    s=min((w/im.width) if w else 9e9,(h/im.height) if h else 9e9); return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
BG=Image.blend(Image.open(A+'/bg.png').convert('RGBA').resize((W,H),Image.LANCZOS),Image.new('RGBA',(W,H),(255,253,247,255)),0.78)
LOGO=crop(Image.open(A+'/work/logo.png').convert('RGBA'))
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
# ── 말랑사주 월간운세 (2026-12-17 확정 양식) ─────────────────────────────
# 사용: python3 tools/malang_monthly.py data.json OUTDIR
#   → OUTDIR/monthly.gif(움직이는 4:5), reel.mp4(4:5 14.4초, 인스타 릴스용), cover.jpg
# data.json = {"year":2027, "month":1, "animal":"rat",
#   "cats":[["총운","★★★★☆","본문"],["재물운",...],["대인관계",...],["애정운",...]],
#   "years":[["60년생","본문(두 줄 얼추 채우는 분량)"], ...4개]}
# animal: rat ox tiger rabbit dragon snake horse sheep monkey rooster dog pig
# 본문은 합니다체, 핵심 구절은 [[...]] 로 하이라이트. 각 항목 4줄 안팎.
from PIL import ImageSequence
import subprocess
M=os.path.join(A,'monthly')
def T(n): return Image.open(os.path.join(M,'txt',n+'.png')).convert('RGBA')
def render(D):
    im=base(); im.alpha_composite(Image.new('RGBA',(W,H),(232,240,248,70)))
    d=ImageDraw.Draw(im); d.rectangle((0,0,W,17),fill=CACAO); d.rectangle((0,H-18,W,H),fill=CACAO)
    lg=fit(LOGO,h=36); im.alpha_composite(lg,(70,38))
    fm=F(SM,22); t=f"{D['year']}년 {D['month']}월 띠별 월운"; d.text((1010-d.textlength(t,font=fm),44),t,font=fm,fill=(130,104,86))
    d.line((70,88,1010,88),fill=(214,196,170),width=2)
    yp=os.path.join(M,'txt',f"{D['year']}.png")
    y27=fit(T(str(D['year'])),h=52) if os.path.exists(yp) else None
    w1=fit(T(f"m{D['month']}"),h=64)
    jw=fit(T(D['animal']),h=104); un=fit(T('unse'),h=104)
    HX,HY,S=58,96,196; X=HX+S+16; Y=98
    if y27 is None:
        fy=F(SR,48); y27=Image.new('RGBA',(int(d.textlength(f"{D['year']}년",font=fy))+4,60),(0,0,0,0)); ImageDraw.Draw(y27).text((0,0),f"{D['year']}년",font=fy,fill=CACAO)
    im.alpha_composite(y27,(X,Y+10)); im.alpha_composite(w1,(X+y27.width+10,Y))
    Y2=Y+w1.height+6
    im.alpha_composite(jw,(X-3,Y2+(104-jw.height)//2)); im.alpha_composite(un,(X+jw.width+16,Y2))
    TOP=max(Y2+104,HY+S)+4
    for LH in range(33,29,-1):
        f,fb=F(SM,23),F(SB,23); C1=124; tx=70+C1+22; tw=1010-tx-20
        cats=[(k,st,wrap(d,txt,f,fb,tw)) for k,st,txt in D['cats']]; cats=[(k,st,ls,len(ls)*LH+15) for k,st,ls in cats]
        C2=112; tx2=70+C2+20; tw2=1010-tx2-20
        yrs=[(y,wrap(d,txt,f,fb,tw2)) for y,txt in D['years']]; yrs=[(y,ls,len(ls)*LH+13) for y,ls in yrs]
        SH=40; tot=sum(c[3] for c in cats)+SH+sum(y[2] for y in yrs)
        if TOP+tot+76<=1318: break
    else: print('OVERFLOW: 본문을 줄이세요',TOP+tot+76)
    box=(70,TOP,1010,TOP+tot); rr(im,box,22,(255,252,246,248))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle(box,22,fill=255); MM=np.array(m)
    def fill(rect,col):
        l=Image.new('L',(W,H),0); ImageDraw.Draw(l).rectangle(rect,fill=255)
        lay=Image.new('RGBA',(W,H),col+(255,)); lay.putalpha(Image.fromarray(np.minimum(MM,np.array(l)))); im.alpha_composite(lay)
    y=TOP; LC=(206,180,150); ys0=TOP+sum(c[3] for c in cats)
    fill((70,TOP,70+C1,ys0),(228,238,246)); fill((70,ys0,1010,ys0+SH),CACAO); fill((70,ys0+SH,70+C2,TOP+tot),(246,230,206))
    d=ImageDraw.Draw(im)
    for i,(k,st,ls,h) in enumerate(cats):
        fk=F(SK,27); cx=70+C1/2
        d.text((cx-d.textlength(k,font=fk)/2,y+h/2-34),k,font=fk,fill=(60,90,125))
        fst=F(SB,19); d.text((cx-d.textlength(st,font=fst)/2,y+h/2+4),st,font=fst,fill=(220,150,60))
        draw_lines(im,tx,y+8,ls,f,fb,LH); d=ImageDraw.Draw(im)
        if i: stitch_line(im,(70,y),(1010,y),col=LC)
        y+=h
    stitch_line(im,(70+C1,TOP),(70+C1,ys0),col=LC)
    ctext(d,y+6,f"생년별 {D['month']}월 운세",F(SK,25),(255,248,236)); y+=SH
    for i,(yy,ls,h) in enumerate(yrs):
        fy=F(SK,25); d.text((70+C2/2-d.textlength(yy,font=fy)/2,y+h/2-17),yy,font=fy,fill=(176,110,50))
        draw_lines(im,tx2,y+7,ls,f,fb,LH); d=ImageDraw.Draw(im)
        if i: stitch_line(im,(70,y),(1010,y),col=LC)
        y+=h
    stitch_line(im,(70+C2,ys0+SH),(70+C2,TOP+tot),col=LC); stitch_rect(im,box,22,col=(150,110,80))
    by=TOP+tot+14; rr(im,(70,by,1010,by+62),18,DAH+(255,)); d=ImageDraw.Draw(im)
    ctext(d,by+13,'나에게 보내시고 두고두고 보세요!',F(SK,30),(255,255,255))
    g=Image.open(os.path.join(M,'hams',D['animal']+'.gif')); fr=[q.convert('RGBA') for q in ImageSequence.Iterator(g)]
    dur=g.info.get('duration',180) or 180
    out=[]
    for q in fr:
        c=im.copy(); c.alpha_composite(q.resize((S,S),Image.LANCZOS),(HX,HY)); out.append(c.convert('RGB'))
    return out,dur
if __name__=='__main__':
    D=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
    out,dur=render(D)
    pal=out[0].quantize(colors=255,method=Image.Quantize.MEDIANCUT)
    qq=[o.quantize(palette=pal,dither=Image.Dither.FLOYDSTEINBERG) for o in out]
    qq[0].save(f'{O}/monthly.gif',save_all=True,append_images=qq[1:],duration=dur,loop=0,disposal=1)
    out[0].save(f'{O}/cover.jpg',quality=92)
    tmp=f'{O}/_fr'; os.makedirs(tmp,exist_ok=True)
    for i,o in enumerate(out): o.save(f'{tmp}/{i:02d}.png')
    loops=max(1,round(14400/(dur*len(out))))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-framerate',f'1000/{dur}','-stream_loop',str(loops-1),'-i',f'{tmp}/%02d.png',
        '-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-shortest','-movflags','+faststart',f'{O}/reel.mp4'],check=True)
    for fn in os.listdir(tmp): os.remove(f'{tmp}/{fn}')
    os.rmdir(tmp); print('OK')
