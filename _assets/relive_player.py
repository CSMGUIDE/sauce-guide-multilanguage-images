# vod-to-live 12·13·17번: 원본 플레이어 사진에서 한글만 지우고 영어·일본어로 다시 씀 / 14번·8번 목록: EVENT 뱃지를 ReLive로 교체
# 원본 조각은 relive/p12.png, p13.png, p17.png (가이드 원본을 화면에서 나눠 캡처해 이어 붙인 것)
import os,sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));W='/home/claude/w/'
def F(l,s,b=1):
    if l=='en':return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%('Bold' if b==2 else 'SemiBold' if b else 'Regular'),round(s))
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'%('Bold' if b else 'Regular'),round(s))
def wipe(im,boxes,k=31,th=5,dil=7,r=5):
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);m=np.zeros(a.shape[:2],np.uint8);g=a.max(2).astype(np.int16)
    bg=cv2.morphologyEx(a.max(2),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k//2|1,k//2|1))).astype(np.int16)  # 가는 밝은 획(글자)만 고름
    for x0,y0,x1,y1 in boxes:m[y0:y1,x0:x1]=((g-bg)[y0:y1,x0:x1]>th)*255
    m=cv2.dilate(m,np.ones((dil,dil),np.uint8));k_=np.zeros_like(m)
    for x0,y0,x1,y1 in boxes:k_[y0:y1,x0:x1]=255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a,cv2.bitwise_and(m,k_),r,cv2.INPAINT_TELEA),cv2.COLOR_BGR2RGB))
def tx(im,x,y,s,l,size,col,b=1,a=255,anchor='lm',clip=None):
    o=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(o).text((x,y),s,font=F(l,size,b),fill=col+(a,),anchor=anchor)
    if clip:
        c=Image.new('RGBA',im.size,(0,0,0,0));c.paste(o.crop(clip),clip[:2]);o=c
    return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
C=dict(
 en=dict(join='Juliet and 1 other joined',c0='them to everyone and buy again!',c=[('Go*****','I trust this brand.'),('mobidoo','Purchase check: next 10 min!'),('Su***','Purchase verified!'),('GU***','Verified! So excited for this!')],pin='Large size is now sold out.',prod='New arrival! Size-up i...',price='$29',nt='Notice',msg='The live broadcast you are watching now is a rebroadcast. The prices and',ttl='Summer beauty picks',v='46K'),
 ja=dict(join='ジュリエットさん他1名が入場',c0='周りにもすすめて、また買います！',c=[('ゴグ*****','信頼して購入します。'),('mobidoo','今から10分間、購入認証スタート！'),('スンドゥ***','購入認証します！'),('GU***','購入認証します！楽しみです！')],pin='Lサイズは完売しました。',prod='新商品！サイズアップアイ…',price='¥2,900',nt='お知らせ',msg='今見ているライブは再放送です。',ttl='Summer beauty picks',v='4.6万'))
G=(150,148,146)
def chat(im,l,s,ox,oy,top):
    """s: 13번 원본 대비 배율, ox/oy: 13번 좌표 (0,0)의 위치"""
    d=C[l];X=lambda v:round(ox+v*s);Yy=lambda v:round(oy+v*s);bx=lambda *b:(X(b[0]),Yy(b[1]),X(b[2]),Yy(b[3]))
    k=23 if s==1 else 15
    im=wipe(im,[bx(118,494,784,690),bx(118,690,784,768),bx(784,560,830,612),bx(176,784,664,836)],k=k,th=12,dil=7 if s==1 else 5)
    im=wipe(im,[bx(118,384,784,472)],k=k,th=6,dil=7 if s==1 else 5)
    # 입장 알약
    a=im.load();p=a[X(135),Yy(348)];D=ImageDraw.Draw(im);f=F(l,33*s,0);w=D.textlength(d['join'],font=f)
    im=wipe(im,[bx(140,322,446,374)],k=k,th=6,dil=7 if s==1 else 5);D=ImageDraw.Draw(im)
    if 24*s*2+w>337*s:
        D.rounded_rectangle([X(124),Yy(318),X(124)+48*s+w,Yy(378)],30*s,fill=(62,58,104))
    im=tx(im,X(148),Yy(347),d['join'],l,33*s,G,0)
    im=tx(im,X(124),Yy(447),d['c0'],l,34*s,G,0,110)
    for i,(n,m) in enumerate(d['c']):
        y=Yy([521,590,660,735][i]);b=1 if i==1 else 0;c=(150,141,180) if i==1 else G;fz=(34 if l=='en' else 32)*s
        im=tx(im,X(124),y,n,l,fz,c,1);x=X(124)+ImageDraw.Draw(im).textlength(n,font=F(l,fz,1))
        if i==1:
            x+=12*s;r=17*s;D=ImageDraw.Draw(im);cx=x+r
            import math
            D.polygon([(cx+(r*(1.12 if q%2 else .96))*math.cos(math.pi*q/8),y+(r*(1.12 if q%2 else .96))*math.sin(math.pi*q/8)) for q in range(16)],fill=c)
            D.line([(cx-7*s,y),(cx-2*s,y+6*s),(cx+8*s,y-6*s)],fill=(50,45,70),width=max(2,round(4*s)));x=cx+r
        im=tx(im,x+(28 if i==1 else 34)*s,y,m,l,fz,c,b)
    im=tx(im,X(180),Yy(810),d['pin'],l,32*s,(150,146,40),1)
    # 상품 카드
    im=wipe(im,[bx(272,892,700,946),bx(362,948,560,992)],k=k,dil=7 if s==1 else 5)
    im=tx(im,X(279),Yy(913),d['prod'],l,(33 if l=='en' else 31)*s,G,0);im=tx(im,X(367),Yy(969),d['price'],l,36*s,(165,163,160),2)
    N=(120,1088,194,1130,157,258,1066,1072,1150,266,1109,1000,1) if s==1 else (36,1030,86,1056,59,124,1016,652,1068,129,1042,600,.61)
    x0,y0,x1,y1,cx,tx0,ty0,tx1,ty1,sx,cy,sr,q=N
    D=ImageDraw.Draw(im);D.rectangle([x0,y0,x1,y1],fill=(0,0,0))
    im=tx(im,cx,cy,d['nt'],l,(31 if l=='en' else 27)*q,(255,255,255),1,anchor='mm')
    im=wipe(im,[(tx0,ty0+14,tx1-2,ty1-12)],k=27 if s==1 else 19,th=16,dil=9 if s==1 else 7,r=6)
    w=round(40*q);e=1074 if s==1 else 651;A=np.array(im).astype(float);T_=slice(ty0+14,ty1-12);src=A[T_,e-3*w:e-w].copy();dst=A[T_,e-2*w:e].copy()
    src*=A[T_,e-2*w:e-w].mean((0,1))/src[:,:w].mean((0,1));al=np.clip(np.arange(2*w)/w,0,1)[None,:,None]
    A[T_,e-2*w:e]=dst*(1-al)+src*al;im=Image.fromarray(np.clip(A,0,255).astype(np.uint8))
    return tx(im,sx,cy,d['msg'],l,32*q,(255,255,255),1,clip=(tx0,ty0,e-1,ty1))
def border(im,c=(234,234,246),n=8):
    a=np.array(im).astype(int);bad=(a[...,1]>a[...,0]+4)&(a[...,1]>a[...,2]+1)
    e=np.zeros(bad.shape,bool);e[:n]=e[-n:]=True;e[:,:n]=e[:,-n:]=True;return Image.fromarray(np.where((bad&e)[...,None],c,a).astype(np.uint8))
def save(im,k,l):
    d=W+f'out/vod-to-live/{l}/';os.makedirs(d,exist_ok=True);im.save(d+f'{k}.png')
def badge(src,l,ring=False):
    im=Image.open(src).convert('RGB');a=np.array(im).astype(int);m=(a[...,0]>240)&(a[...,0]-a[...,2]>14)&(a[...,1]>120);m[:,:668]=0;m[:,770:]=0;m[:520]=0
    ys=np.where(m.sum(1)>22)[0];g=[];
    for y in ys:
        if g and y-g[-1][1]<6:g[-1][1]=y
        else:g.append([y,y])
    S=4;f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',11*S)
    for y0,y1 in g:
        if y1-y0<8:continue
        xs=np.where(m[y0:y1+1].any(0))[0];cx0=xs[0];cy=(y0+y1)/2;ImageDraw.Draw(im).rectangle([cx0-1,cy-11,xs[-1]+10,cy+11],fill='white')
        t=Image.new('RGB',(54*S,20*S),'white');D=ImageDraw.Draw(t);w=D.textlength('ReLive',font=f)+16*S;D.rounded_rectangle([0,0,w,20*S-1],10*S,fill=(233,250,244));D.text((8*S,10*S),'ReLive',font=f,fill=(18,184,134),anchor='lm')
        im.paste(t.resize((54,20),Image.LANCZOS),(int(cx0),round(cy-10)))
        if ring:ImageDraw.Draw(im).rounded_rectangle([cx0-5,cy-13,cx0+w/S+5,cy+13],8,outline=(0,0x19,255),width=3)
    print(src,len(g));return im
for l in('en','ja'):
    d=C[l]
    # 12
    im=border(Image.open(HERE+'/relive/p12.png').convert('RGB'));im=wipe(im,[(856,160,1244,240),(998,240,1090,278)],k=41,th=5,dil=9,r=7)
    im=tx(im,868,194,d['ttl'],l,35,(150,148,146),1);im=tx(im,1002,257,d['v'],l,34,(140,138,134),1);save(im.crop((14,14,1903,512)),12,l)
    # 13
    save(chat(border(Image.open(HERE+'/relive/p13.png').convert('RGB')),l,1,0,0,0),13,l)
    # 17 (13번의 0.5405배, 660x1142 조각을 1520x1142 바탕에 놓음)
    p=border(Image.open(HERE+'/relive/p17.png').convert('RGB'));p=wipe(p,[(140,78,468,108),(346,114,392,136)],k=25,th=5,dil=5)
    p=tx(p,144,93,d['ttl'],l,23,(150,148,146),1);p=tx(p,348,125,d['v'],l,18,(140,138,134),1)
    s=.5449;p=chat(p,l,s,84-124*s,632-347*s,0)
    c=Image.new('RGB',(1520,1142),(234,234,246));c.paste(p,(430,0));save(c,17,l)
    save(badge(HERE+f'/../live-showroom/{l}/02.png',l),14,l)
    badge(HERE+f'/../live-tips-schedule-copy/{l}/01.png',l,True).save(HERE+f'/relive/list_{l}.png')
