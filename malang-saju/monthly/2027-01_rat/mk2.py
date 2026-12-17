import sys; sys.path.insert(0,'/home/claude/malang/dongji')
from gen import *
from PIL import ImageSequence
import numpy as np
U='/mnt/user-data/uploads/'
im=base(); im.alpha_composite(Image.new('RGBA',(W,H),(232,240,248,70)))
d=ImageDraw.Draw(im); d.rectangle((0,0,W,17),fill=CACAO); d.rectangle((0,H-18,W,H),fill=CACAO)
lg=fit(LOGO,h=36); im.alpha_composite(lg,(70,38))
fm=F(SM,22); t="2027년 1월 띠별 월운"; d.text((1010-d.textlength(t,font=fm),44),t,font=fm,fill=(130,104,86))
d.line((70,88,1010,88),fill=(214,196,170),width=2)
y27=fit(Image.open('t_2027.png'),h=52); w1=fit(Image.open('t_1wol.png'),h=64)
jw=fit(Image.open('t_jwi.png'),h=104); un=fit(Image.open('t_unse.png'),h=104)
HX,HY,S=58,96,196
X=HX+S+16; Y=98
im.alpha_composite(y27,(X,Y+10)); im.alpha_composite(w1,(X+y27.width+10,Y))
px=X+y27.width+10+w1.width+22
Y2=Y+w1.height+6
im.alpha_composite(jw,(X-3,Y2)); im.alpha_composite(un,(X+jw.width+14,Y2))
TOP=max(Y2+jw.height,HY+S)+4
D=json.load(open('data.json'))
f,fb=F(SM,23),F(SB,23); LH=D.get('lh',33)
C1=124; tx=70+C1+22; tw=1010-tx-20
d=ImageDraw.Draw(im)
cats=[]
for k,st,txt in D['cats']:
    ls=wrap(d,txt,f,fb,tw); cats.append((k,st,ls,len(ls)*LH+15))
C2=112; tx2=70+C2+20; tw2=1010-tx2-20
yrs=[]
for y,txt in D['years']:
    ls=wrap(d,txt,f,fb,tw2); yrs.append((y,ls,len(ls)*LH+13))
SH=40
tot=sum(c[3] for c in cats)+SH+sum(y[2] for y in yrs)
print('table',TOP,TOP+tot)
box=(70,TOP,1010,TOP+tot); rr(im,box,22,(255,252,246,248))
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle(box,22,fill=255); M=np.array(m)
def fill(rect,col):
    l=Image.new('L',(W,H),0); ImageDraw.Draw(l).rectangle(rect,fill=255)
    lay=Image.new('RGBA',(W,H),col+(255,)); lay.putalpha(Image.fromarray(np.minimum(M,np.array(l)))); im.alpha_composite(lay)
y=TOP; LC=(206,180,150)
ys0=TOP+sum(c[3] for c in cats)
fill((70,TOP,70+C1,ys0),(228,238,246))
fill((70,ys0,1010,ys0+SH),(118,81,60))
fill((70,ys0+SH,70+C2,TOP+tot),(246,230,206))
d=ImageDraw.Draw(im)
for i,(k,st,ls,h) in enumerate(cats):
    fk=F(SK,27); cx=70+C1/2
    d.text((cx-d.textlength(k,font=fk)/2,y+h/2-34),k,font=fk,fill=(60,90,125))
    fst=F(SB,19); d.text((cx-d.textlength(st,font=fst)/2,y+h/2+4),st,font=fst,fill=(220,150,60))
    draw_lines(im,tx,y+8,ls,f,fb,LH); d=ImageDraw.Draw(im)
    if i: stitch_line(im,(70,y),(1010,y),col=LC)
    y+=h
stitch_line(im,(70+C1,TOP),(70+C1,ys0),col=LC)
ctext(d,y+6,"생년별 1월 운세",F(SK,25),(255,248,236)); y+=SH
for i,(yy,ls,h) in enumerate(yrs):
    fy=F(SK,25); d.text((70+C2/2-d.textlength(yy,font=fy)/2,y+h/2-17),yy,font=fy,fill=(176,110,50))
    draw_lines(im,tx2,y+7,ls,f,fb,LH); d=ImageDraw.Draw(im)
    if i: stitch_line(im,(70,y),(1010,y),col=LC)
    y+=h
stitch_line(im,(70+C2,ys0+SH),(70+C2,TOP+tot),col=LC)
stitch_rect(im,box,22,col=(150,110,80))
fn=F(SK,30); msg='나에게 보내시고 두고두고 보세요!'; by=TOP+tot+14
rr(im,(70,by,1010,by+62),18,DAH+(255,)); d=ImageDraw.Draw(im)
ctext(d,by+13,msg,fn,(255,255,255))
if TOP+tot+60>1312: print('OVERFLOW',TOP+tot)
g=Image.open(U+'39fc28ad-image.gif'); fr=[q.convert('RGBA') for q in ImageSequence.Iterator(g)]
out=[]
for q in fr:
    c=im.copy(); c.alpha_composite(q.resize((S,S),Image.LANCZOS),(HX,HY)); out.append(c.convert('RGB'))
pal=out[0].quantize(colors=255,method=Image.Quantize.MEDIANCUT)
qq=[o.quantize(palette=pal,dither=Image.Dither.FLOYDSTEINBERG) for o in out]
qq[0].save('rat_2027_01.gif',save_all=True,append_images=qq[1:],duration=180,loop=0,disposal=1)
out[0].save('frame0.jpg',quality=92)
import os; os.makedirs('frhq',exist_ok=True)
for i,o in enumerate(out): o.save(f'frhq/{i:02d}.png')
