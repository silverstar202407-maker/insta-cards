#!/usr/bin/env python3
"""띠 1개짜리 1월 길흉 달력 3장(달력/생년별/광고) -> neungpa-extra/cal01s_<영문키>/ 01~03.jpg + caption.txt"""
import os,sys,asyncio,shutil
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import neungpa_cal_gen as g
KEY={'子':'rat','丑':'ox','寅':'tiger','卯':'rabbit','辰':'dragon','巳':'snake','午':'horse','未':'sheep','申':'monkey','酉':'rooster','戌':'dog','亥':'pig'}
def cap(z,dg,dh):
    n=g.NM[z];ys=', '.join(map(str,g.YEARS[z]))
    L=[f'🍀{n} 1월 길흉 달력🍀','','✨️복채는 좋아요로 부탁드립니다.✨️','',f'{n} {ys}년생의 1월 길흉 달력과 생년별 1월 운세입니다.','1월 1~4일은 경자월(庚子月), 5일 소한부터 신축월(辛丑月)이 시작됩니다.','매일 바뀌는 일진이 내 띠와 합하는지, 충하는지에 따라 하루의 결이 달라집니다.','',
     '📅 대길 : '+', '.join(f'{d}일' for d in dg)+' (계약, 고백, 큰 부탁)','📅 대흉 : '+', '.join(f'{d}일' for d in dh)+' (다툼, 지출, 서명은 미루기)','',g.SAY[z],'','내 띠가 있다면 팔로우와 좋아요, 저장 해주세요.','','🙏 간절한 소원이 있다면 댓글에 남겨주세요.','#사주 #운세 #신년운세 #대박 #명언']
    return '\n'.join(L)+'\n'
for k,(sam,order,A,D,src) in g.G.items():
    for z in order:
        out=os.path.join(g.R,'cal01s_'+KEY[z]);os.makedirs(out,exist_ok=True)
        h,gl,dg,dh=g.calpage(k,z)
        asyncio.run(g.render([('01',h),('02',g.yrpage(k,z))],out))
        shutil.copy(os.path.join(g.R,src,'08.jpg'),os.path.join(out,'03.jpg'))
        open(os.path.join(out,'caption.txt'),'w').write(cap(z,dg,dh));print('ok',z)
