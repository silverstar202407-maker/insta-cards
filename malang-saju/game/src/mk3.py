import cv2,numpy as np,subprocess,sys
g,P,N,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];C={}
def fr(f):
    w=f%26==13;k=f if w else f%P
    if k in C:return C[k]
    im=cv2.imread(f'f_{g}/{k:03d}.png')
    if im.shape[0]!=1920:im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.3),-.35,0)
    o=cv2.imread(f'tx/{g}_{k//26 if w else "L"}.png',-1).astype(np.float32);a=o[...,3:]/255;C[k]=np.uint8(np.clip(im*(1-a)+o[...,:3]*a,0,255));return C[k]
n=N*26
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',f'a_{g}.wav','-t',str(n/30),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
for f in range(n):p.stdin.write(cv2.cvtColor(fr(f),cv2.COLOR_BGR2RGB).tobytes())
p.stdin.close();print(p.wait())
t=lambda L:np.hstack([cv2.resize(fr(f),(270,480),interpolation=cv2.INTER_AREA) for f in L])
W=[13+26*k for k in range(N)][:12]+[12]*(12-N);cv2.imwrite(f'chk_{g}.png',np.vstack([t(W),t([0,3,6,9,11,12,14,16,20,24,30,37])]))
