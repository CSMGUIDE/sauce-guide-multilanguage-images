# liveconsole-layout 8장 + liveconsole-intro 1장(한국어 포함, 2026-12-30 운영 화면 구성). 가이드 원본을 1520px 폭으로 나눠 캡처해 이어 붙인 조각(liveconsole/*.png)에서 글자만 영어·일본어로 교체
# 사용: python3 liveconsole_images.py <출력폴더>   (문구는 스테이지 라이브콘솔의 번역 기준)
import os,sys,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));A=HERE+'/liveconsole/';OUT=sys.argv[1] if len(sys.argv)>1 else '/home/claude/w/out'
L='en'
def t(e,j):return e if L=='en' else j
exec(open(HERE+'/relive_player.py').read().split('def tx(')[0].split('HERE=')[0]);
exec('def wipe('+open(HERE+'/relive_player.py').read().split('def wipe(')[1].split('def tx(')[0])
PR_=os.environ.get('PRETENDARD','/home/claude/w/node_modules/pretendard/dist/public/static/')  # 한국어 글꼴: npm i pretendard
def F(s,b=0):
    if L=='ko':return ImageFont.truetype(PR_+'Pretendard-%s.otf'%('Regular','Medium','SemiBold','Bold')[b],s)
    if L=='en':return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%('Regular','Medium','SemiBold','Bold')[b],s)
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'%('Regular','Medium','Bold','Bold')[b],s*.96)
def tw(s,z,b=0):return F(z,b).getlength(s)
def fit(s,z,b,w):
    while w and tw(s,z,b)>w:z-=.1
    return z
class C:
    def __init__(s,im):s.im=im.convert('RGB');s.d=ImageDraw.Draw(s.im)
    def bg(s,x):  # 상자 가장자리 색 = 배경색
        a=np.array(s.im.crop(tuple(round(v) for v in x)));f=np.concatenate([a[:2].reshape(-1,3),a[-2:].reshape(-1,3),a[:,:2].reshape(-1,3),a[:,-2:].reshape(-1,3)]);return tuple(int(v) for v in np.median(f,0))
    def er(s,*x,c=None):
        for b in x:s.d.rectangle([b[0],b[1],b[2]-1,b[3]-1],fill=c or s.bg(b))
    def tx(s,x,y,v,z,c,b=0,a='l',w=None):
        z=fit(v,z,b,w);s.d.text((x,y),v,font=F(z,b),fill=c,anchor=a+'m');W=tw(v,z,b);return x+W if a=='l' else x+W/2 if a=='m' else x-W
    def rr(s,x,r,fill=None,o=None,w=1):
        k=4;x0,y0,x1,y1=x;W,H=round(x1-x0),round(y1-y0);m=Image.new('RGBA',(W*k,H*k),(0,0,0,0));ImageDraw.Draw(m).rounded_rectangle([0,0,W*k-1,H*k-1],r*k,fill=fill,outline=o,width=round(w*k))
        m=m.resize((W,H),Image.LANCZOS);s.im.paste(m,(round(x0),round(y0)),m);s.d=ImageDraw.Draw(s.im)
    def cp(s,src,x,x0,yc):
        c=src.crop(x);s.im.paste(c,(round(x0),round(yc-c.height/2)));s.d=ImageDraw.Draw(s.im);return x0+c.width
    def sv(s,p,n):
        d=f'{OUT}/{p}/{L}/';os.makedirs(d,exist_ok=True);s.im.save(d+f'{n:02d}.png')
O=lambda n:Image.open(A+n+'.png').convert('RGB')
K=(26,26,26);G=(140,140,140);G2=(170,170,170);BL=(65,105,225);RD=(235,77,77);WH=(255,255,255)
def wrap(v,z,b,w):
    o=[];cur=''
    for x in (v.split(' ') if L=='en' else v):
        n=(cur+' '+x if cur and L=='en' else cur+x)
        if tw(n,z,b)>w and cur:o.append(cur);cur=x
        else:cur=n
    return o+[cur]
TTL='Summer beauty picks'
LIVE=lambda:t('Live','放送中');END=lambda:t('Live Ended','ライブ終了');SAVE=lambda:t('Save','保存');CAN=lambda:t('Cancel','キャンセル')
LI=lambda:t('Live Introduction','ライブ紹介');LB=lambda:t('Live Banner','ライブバナー')
def ext(c,x,y,s,col):  # 새 창 아이콘
    k=6;m=Image.new('RGBA',(12*k,12*k),(0,0,0,0));d=ImageDraw.Draw(m);p=lambda *a:[v*k for v in a]
    d.line(p(5.5,2.2,1.5,2.2,1.5,10.5,9.5,10.5,9.5,6.5),fill=col,width=k);d.line(p(7,1.2,10.8,1.2,10.8,5),fill=col,width=k);d.line(p(5,7,10.8,1.2),fill=col,width=k)
    m=m.resize((round(s),round(s)),Image.LANCZOS);c.im.paste(m,(round(x),round(y-s/2)),m);c.d=ImageDraw.Draw(c.im)
def header(c,s,ox,oy,mx,btn):
    """s: 3번 기준 배율. (ox,oy)=타이틀 왼쪽·세로 중심, mx=오른쪽 한계"""
    c.er((ox-2,oy-13*s,ox+(200 if s==1 else 146),oy+12*s),(ox-2,oy+13.5*s,ox+(466 if s==1 else 268),oy+40*s),c=WH)
    c.tx(ox,oy,TTL,19*s,K,2);y=oy+26.5*s;a=t('Broadcast Date & Time','配信日時');b='2022-06-24 12:30~15:30' if s==1 else '2025-07-23 12:30~15:30'
    bt=[t('Live Analytics','ライブ分析'),t('Live Details','ライブ詳細')][:btn];m=t('Main Broadcast','本配信');z=13*s if s==1 else 10
    while 1:
        w=tw(a,z)+5*s+tw(b,z,2)+6*s+tw(m,z*.9,2)+16*s+sum(tw(q,z*.9)+34*s+4*s for q in bt)
        if ox+w<mx:break
        z-=.1
    x=c.tx(ox,y,a,z,G)+5*s;x=c.tx(x,y,b,z,K,2)+6*s;q=tw(m,z*.9,2)+16*s
    c.rr((x,y-12*s,x+q,y+12*s),12*s,(232,238,253),(150,175,240));c.tx(x+q/2,y,m,z*.9,BL,2,'m');x+=q+4*s
    for v in bt:
        q=tw(v,z*.9)+34*s;c.rr((x,y-12*s,x+q,y+12*s),3*s,WH,BL);ext(c,x+7*s,y,15*s,BL);c.tx(x+26*s,y,v,z*.9,BL);x+=q+4*s
def widgets(c,xs,y0,y1,z0,z1,w):
    for x,a,v in zip(xs,[t('Watch Time (VH)','視聴時間（VH）'),t('Average Watch Time (VH)','平均視聴時間（VH）'),t('PV (Views)','PV（照会）'),t('Product Clicks','商品クリック数')],[t('58m 30s','58分30秒'),t('13m','13分'),0,0]):
        c.er((x-2,y0-z0*.65,x+w,y0+z0*.65));c.tx(x,y0,a,z0,BL,2,w=w)
        if v:c.er((x-2,y1-z1*.62,x+w,y1+z1*.62));c.tx(x,y1,v,z1,K,2)
def player():
    im=O('player');bx=[(104,22,322,54),(231,54,280,76),(54,470,292,512),(52,518,392,640),(52,648,390,690),(122,712,322,734),(160,738,242,760),(98,790,312,803)]
    im=wipe(im,bx[:2],k=25,th=8,dil=7);im=wipe(im,bx[2:3],k=25,th=4,dil=7);im=wipe(im,bx[3:],k=25,th=8,dil=7)
    c=C(im);W=(240,238,245);N=(200,196,205)
    c.er((199,109,341,131));c.tx(203,120,t('Tap to unmute','タップして音声オン'),14,(225,222,220),w=135)
    c.tx(105,38,TTL,18.5,W,2);c.tx(231,64.5,t('46K','4.6万'),14.5,W)
    c.er((62,441,199,459));c.tx(65,450,t('Juliet and 1 other joined','ジュリエットさん他1名が入場'),13.5,W,w=134)
    M=[(531,'Go*****','ゴグ*****','I trust this brand.','信頼して購入します。'),(562,'mobidoo','mobidoo','Purchase check: next 10 min!','今から10分間、購入認証スタート！'),(593,'Su***','スンドゥ***','Purchase verified!','購入認証します！'),(626,'GU***','GU***','Verified! So excited for this!','購入認証します！楽しみです！')]
    for y,n,nj,m,mj in M:
        o=y==562;x=c.tx(55,y,t(n,nj),16,(200,190,255) if o else N,2 if o else 1)
        if o:
            x+=13;c.d.ellipse([x-7,y-7,x+7,y+7],fill=(175,165,250));c.d.line([(x-3.5,y),(x-1,y+3),(x+4,y-3)],fill=WH,width=2);x+=1
        c.tx(x+14,y,t(m,mj),16,(215,206,255) if o else W,2 if o else 0,w=392-x-14)
    for y,v in ((659,t('The pink lip tint is now sold out. Coral and red','ピンクのリップティントは完売。コーラル・レッドも')),(678,t('are almost gone. Check the shade number first.','残りわずかです。購入前に色番号をご確認ください。'))):c.tx(54,y,v,13.8,(245,235,70),2,w=332)
    c.tx(124,723,t('New arrival! Size-up i...','新商品！サイズアップ…'),15.5,W,w=195);c.tx(163,748,t('$29','¥2,900'),16.5,WH,2)
    c.er((99,784,312,818),c=c.bg((99,784,130,788)));c.tx(101,801,t('Buy new items, win gifts!','新作購入でプレゼント！'),16,WH,2,w=208)
    return c.im.crop((34,15,484,818))
def help_(c,x,y,r,col=(175,175,175)):
    k=4;R=int(r*k);m=Image.new('RGBA',(2*R+4,2*R+4),(0,0,0,0));d=ImageDraw.Draw(m);d.ellipse([1,1,2*R+2,2*R+2],outline=col,width=max(4,int(r*.17*k)));d.text((R+2,R+2),'?',font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',r*1.35*k),fill=col,anchor='mm')
    m=m.resize((round(2*r+1),)*2,Image.LANCZOS);c.im.paste(m,(round(x-r),round(y-r)),m);c.d=ImageDraw.Draw(c.im);return x+r
def badge(c,x,y,v,z,h):
    w=tw(v,z,2)+h*.9;c.rr((x,y-h/2,x+w,y+h/2),h/2,(226,239,255));c.tx(x+w/2,y,v,z,(50,120,240),2,'m');return x+w
def btn(c,x1,y,v,z,h,col=K,o=(170,170,170),pad=7,icon=0):
    w=tw(v,z)+pad*2+icon;c.rr((x1-w,y-h/2,x1,y+h/2),3,WH,o);c.tx(x1-pad,y,v,z,col,0,'r')
    return x1-w
def im3(P,head=False):
    src=O('4' if head else '3');c=C(src);c.er((89,102,129,121));c.tx(109,111.5,LIVE(),12.5,WH,2,'m');header(c,1,158,99,724,2)
    widgets(c,(765,915,1066,1216),89,107.5,12,16.5,132);c.er((1374,103,1448,126),c=WH);c.tx(1411,114,END(),14,RD,2,'m',w=80)
    if head:return c.sv('liveconsole-layout',4)
    c.er((52,212,273,231),c=WH);d='2025-07-22 08:57:00~09:53:56';z=10.6;a=t('Actual Broadcast Time','実際の配信時間')
    while tw(a,z)+4+tw(d,z,2)>236:z-=.1
    c.tx(c.tx(54,221,a,z,G)+4,221,d,z,K,2)
    c.im.paste(P.resize((263,469),Image.LANCZOS),(55,243));c.d=ImageDraw.Draw(c.im)
    c.er((365,200,655,231),c=WH);c.d.rectangle([365,231,495,234],fill=(236,236,236));c.d.rectangle([365,231,495,232],fill=WH)
    x=c.tx(372,213,t('Chat Archive','チャットアーカイブ'),13,K,2);x=badge(c,x+6,213,'0',10,16);x=help_(c,x+15,213,7.5);c.d.rectangle([365,231,x+8,233],fill=K)
    x=c.tx(x+18,213,t('AI Chat Analysis','AIチャット分析'),13,G2,2);x=help_(c,x+14,213,7.5);c.tx(x+18,213,t('View Chart','チャートを見る'),13,G2,2)
    c.er((371,366,400,387));c.tx(373,376.5,t('Chat','チャット'),13,K,2);c.er((500,364,799,390),c=c.bg((450,364,560,390)))
    x=btn(c,797,376.5,t('Stop Scrolling','スクロール停止'),10,23);x=btn(c,x-3,376.5,t('Change Nickname','ニックネーム変更'),10,23,G2,(205,205,205));x0=x-3;x=btn(c,x0,376.5,t('Stop Chat','チャットを停止'),10,23,G2,(205,205,205),icon=17)
    c.d.ellipse([x+6,371,x+17,382],outline=G,width=1);c.d.rectangle([x+9.5,374.5,x+13.5,378.5],fill=G);help_(c,x-14,376.5,7.5)
    c.er((374,653,546,674),c=WH);c.tx(377,663.5,t('Chat is only available during the live broadcast.','チャットは配信中のみ参加可能です。'),10.5,G2)
    c.er((365,686,662,713),c=WH);v=t('Auto Repeat','自動繰り返し');w=tw(v,10.3)+12;c.rr((366,688,366+w,711),3,WH,(130,130,130));c.tx(372,699.5,v,10.3,K);x=366+w+7
    for b,v,q in (((418,692,432,707),t('Shortcut','ショートカット'),G2),((473,692,487,707),t('Chat Management','チャット管理'),K),((537,692,550,707),t('Notice Management','お知らせ管理'),K),((603,692,617,707),t('Reply Management','返信管理'),K)):
        x=c.cp(src,b,x,699.5);x=c.tx(x+3,699.5,v,t(9.9,10.3),q)+t(8,11)
    c.er((912,208,1010,230),(912,236,963,240),c=WH);c.d.line([(906,239),(1400,239)],fill=(233,233,233));x=c.tx(920,218.5,t('Event','イベント'),12.5,K,2);c.d.rectangle([913,237,x+7,239],fill=K);c.tx(x+15,218.5,t('Reward','リワード'),12.5,G2,2)
    c.er((1040,461,1266,491),c=WH);c.tx(1153,469,t('No registered events.','登録されたイベントがありません。'),10.3,(70,75,90),0,'m');c.tx(1153,484,t('Please add events on the scheduling screen before the broadcast starts.','配信開始前に編成画面でイベントを追加してください。'),10.3,(70,75,90),0,'m')
    c.sv('liveconsole-layout',3)
INFO=lambda:t('The live introduction area can be freely configured with the editor, and the edited content is displayed in the player as is.','ライブ紹介エリアはエディタで自由に設定でき、編集した内容がプレイヤーにそのまま公開されます。')
def phrase(c,src,x,y,z,q,seg,sel):
    """대표 문구 라벨 + ? + 사용 안함/사용함"""
    c.er((x-1,seg[1]-1,seg[2]+3,seg[3]+2),c=WH);e=c.tx(x,y,t('Representative phrase','代表フレーズ'),z,K,2);e=c.cp(src,q,e+4,y-1)+12*z/18
    a=[t('Disabled','無効'),t('Use','使用')];p=13*z/18;w=[tw(v,z,1)+2*p for v in a];h=seg[3]-seg[1];g=6*z/18
    c.rr((e,seg[1],e+sum(w)+2*g,seg[3]),9*z/18,(240,240,240));X=e+g
    for i,v in enumerate(a):
        if i==sel:c.rr((X,seg[1]+g,X+w[i],seg[3]-g),6*z/18,WH)
        c.tx(X+w[i]/2,y,v,z,K if i==sel else G2,1,'m');X+=w[i]
def note(c,src,box,ic,x,z,lh):
    f=c.bg((box[0]+20,box[1]+3,box[0]+200,box[1]+9));k=src.crop(ic);c.rr(box,8,f);c.im.paste(k,ic[:2]);c.d=ImageDraw.Draw(c.im);z=z if L=='en' else fit(INFO(),z,0,box[2]-x-12);R=wrap(INFO(),z,0,box[2]-x-11);m=(box[1]+box[3])/2
    for i,v in enumerate(R):c.tx(x,m+(i-(len(R)-1)/2)*lh,v,z,(95,95,100))
def im5():
    src=O('5');c=C(src);c.er((311,78,447,113),c=WH);c.tx(313,95,LI(),26,K,2);phrase(c,src,313,194,18.5,(391,178,415,204),(425,168,618,220),0)
    c.er((365,407,808,466),c=WH);a,b=t('Please write an introduction for the live stream.','ライブ紹介文を作成してください。'),t('The editor width is fixed based on the mobile screen.','エディタの幅はモバイル画面で固定されています。');z=fit(b,18.5,0,445)
    c.tx(368,421,a,z,G);c.tx(368,452,b,z,G);c.er((1050,1072,1112,1093),c=WH);c.tx(1110,1082,'0 Bytes / 30.00 KB',15.5,G,0,'r')
    note(c,src,(313,1115,1064,1175),(328,1132,354,1158),358,16,21)
    c.er((912,1243,957,1272),c=WH);c.tx(955,1257,CAN(),22,K,2,'r');c.er((1052,1243,1098,1272));c.tx(1075,1257,SAVE(),21.5,WH,2,'m');c.sv('liveconsole-layout',5)
HD=lambda:t('City Stay Live Special','シティステイ ライブ特集')
BODY=lambda:[(1,t('City Stay Live-Only Deals','シティステイ ライブ限定特価')),(0,t('Up to 76% off, from $160','最大76%オフ、¥16,000台から')),(0,t('- Broadcast: 2026.04.29 (Wed) 19:00 ~ 20:00','- 配信日時 2026.04.29(水) 19:00 ~ 20:00')),(0,t('- Sales: 2026.04.29 (Wed) ~ 2026.05.05 (Tue)','- 販売期間 2026.04.29(水) ~ 2026.05.05(火)')),(0,t('- Stay: 2026.04.29 (Wed) ~ 2026.08.31 (Mon)','- 宿泊期間 2026.04.29(水) ~ 2026.08.31(月)')),(0,t('*Varies by hotel','*ホテルにより異なります')),None,(1,t('Live-Day Special Offers','ライブ当日の特価商品')),(0,t('- Lowest weekday rates with the 10% live coupon','- ライブ10%クーポン適用で平日最安値')),(0,t('- See all packages on the product page','- 全パッケージは配信中の商品ページで確認可能')),None,(1,t('City Stay Downtown','シティステイ ダウンタウン')),(0,t('- Mon-Thu check-in: late checkout at 13:00','- 月~木チェックイン限定 13時レイトチェックアウト')),(0,t('- Standard → Superior Double/Twin: $902','- スタンダード → スーペリア ダブル/ツイン：¥90,200'))]
def im6():
    src=O('6');c=C(src);BP=(0,25,255)
    for x,y,v in((447,70,t('Live Console','ライブコンソール')),(1192,228.5,t('Player','プレイヤー'))):
        w=tw(v,24,2)/2+24;c.er((x-100,y-37,x+100,y+36.5),c=WH);c.rr((x-w,y-36,x+w,y+36),36,BP);c.tx(x,y,v,24,WH,2,'m')
    c.er((109,150,225,182),c=WH);c.tx(111,166,LI(),23,K,2);phrase(c,src,111,248.5,16.3,(176,234,197,257),(206,227,367,270),1)
    c.er((123,303,341,325),(580,303,627,323),c=WH);c.tx(125,313.5,HD(),16.3,K);c.tx(625,313.5,f'{len(HD())}/35',14.5,G2,0,'r')
    em=src.crop((129,804,147,823));c.er((127,800,780,1009),c=WH);tmp=C(c.im.copy())
    for i,b in enumerate(BODY()[:9]):
        if b:
            y=814+24.1*i;tmp.tx(147 if i==0 else 129,y,b[1],15.8,K,2 if b[0] else 0)
    c.er((124,1000,780,1009),c=WH);c.im.paste(tmp.im.crop((127,800,780,1006)),(127,800));C(c.im);ImageDraw.Draw(c.im).line([(124,1006),(781,1006)],fill=(218,218,218),width=2);c.im.paste(em,(129,804));c.d=ImageDraw.Draw(c.im)
    c.er((990,338,1150,368),c=WH);c.d.rectangle([985,369,1160,370],fill=(222,222,222));x=c.tx(992,349,t('Intro','紹介'),18,K,2);c.d.rectangle([992,369,x,371],fill=K);x=c.tx(x+26,349,t('Notice','お知らせ'),18,(110,110,110),1);c.tx(x+26,349,t('Reply','返信'),18,(110,110,110),1)
    c.er((989,398,1242,423),c=WH);c.tx(991,410.5,HD(),17.5,(65,84,235),2)
    em=src.crop((991,750,1009,768));c.er((989,744,1409,1046),c=WH)
    for i,b in enumerate(BODY()):
        if b:c.tx(1009 if i==0 else 991,760+21.15*i,b[1],15.6,K,2 if b[0] else 0,w=412)
    c.im.paste(em,(991,751));c.d=ImageDraw.Draw(c.im);note(c,src,(111,1020,740,1069),(126,1034,146,1056),149,13,18)
    c.er((611,1125,649,1150),c=WH);c.tx(648,1137,CAN(),18.5,K,2,'r');c.er((729,1125,767,1150));c.tx(748,1137,SAVE(),18,WH,2,'m');c.sv('liveconsole-layout',6)
def im7():
    c=C(O('7'));c.er((60,90,160,117),(60,147,315,168),(60,215,166,241),c=WH);c.tx(62,103.5,LB(),21,K,2);c.tx(62,157.5,t('Registered banners will be displayed at the bottom of the player.','登録されたバナーはプレーヤーの下部に露出されます。'),15,(60,62,80))
    badge(c,c.tx(62,227.5,t('Banner List','バナーリスト'),16.5,K,2)+10,227.5,'3',14,25);c.er((622,215,652,236),c=WH);c.tx(622,225.5,t('Add','追加'),14.5,K,w=33)
    for x,v in((116,t('Image','イメージ')),(364,t('Banner information','バナー情報')),(613,t('Management','管理'))):
        c.er((x-26,267,x+26,286));c.tx(x,276.5,v,12.5,(60,60,60),1,'m',w=82 if x!=364 else 200)
    cu=t('Connection URL','接続URL')+' : https://sauce.im';ph=t('Phone number','電話番号')+' : 0212345678'
    c.er((160,312,335,374),(160,403,315,447),(160,506,316,526),c=WH)
    c.tx(162,322,t('Tap to earn live points!','ライブでポイントを貯めよう！'),14.8,K);c.tx(162,345.5,cu,12.8,G);c.tx(162,365.5,t('Constant exposure','常時露出'),12.8,(55,150,230))
    c.tx(162,413,t('Talk to our support team','カスタマーサポートへご相談ください'),14.8,K);c.tx(162,436.5,ph,12.8,G);c.tx(162,516,cu,12.8,G)
    for y in(343.5,434.5,525):
        c.er((568,y-14,650,y+14),c=WH);x=646
        for v,k,o in((t('Delete','削除'),RD,(240,110,110)),(t('Edit','修正'),K,(140,140,140))):
            w=tw(v,12.5)+14;c.rr((x-w,y-13,x,y+13),3,WH,o);c.tx(x-w/2,y,v,12.5,k,0,'m');x-=w+4
    c.er((741,87,843,113),c=WH);c.tx(743,100,LB(),20,K,2);c.er((781,154,1322,192));R=[t('Only one permanent display banner can be registered.','常時露出のバナーは1つだけ登録可能です。')]+wrap(t('If you have registered a permanent display banner and multiple time-exposure banners, the permanent display banner will be displayed after the time-exposure banner.',''),11.2,0,548) if L=='en' else ['常時露出のバナーは1つだけ登録可能です。','常時露出バナーと多数の時間露出バナーを登録した場合、','時間露出バナーが表示された後、常時露出バナーが表示されます。']
    for i,v in enumerate(R):c.tx(784,173.5+(i-(len(R)-1)/2)*16,v,11.2,(80,85,110))
    for y,x1,v,s in((255.5,816,t('Banner types','バナーの種類'),1),(342.5,829,t('Banner image','バナー画像'),1),(439.5,772,t('Link','リンク'),0),(570.5,812,t('Exposure time','露出時間'),1)):
        c.er((741,y-11,x1,y+10),c=WH);x=c.tx(743,y,v,14.2,K,2)
        if s:c.tx(x+5,y-3,'*',13,RD,2)
    for x0,x1,xm,v in((823,866,910,t('Image','イメージ')),(994,1038,1082,t('Text','テキスト')),(1142,1234,1254,t('Image + Text','イメージ+テキスト'))):c.er((x0,283,x1,304));c.tx(x0+2,293.5,v,14,K,1,w=xm-x0-2)
    c.er((863,467,1036,488),c=WH);c.tx(866,477.5,t('Web URL to move to when product is clicked','商品クリック時に移動するWeb URL'),14,G2);c.er((1012,511,1078,532),c=WH);v=t('App Scheme','アプリスキーム');w=tw(v,14.2,1)+18;x=1044-w/2;c.d.line([(x,521.5),(x+13,521.5)],fill=K,width=2);c.d.line([(x+6.5,515),(x+6.5,528)],fill=K,width=2);c.tx(x+18,521.5,v,14.2,K,1)
    c.er((986,596,1042,617),(741,632,1095,653),c=WH);c.tx(988,607,t('Constant exposure','常時露出'),14.2,K);c.tx(743,642.5,t('If exposed from 10 minutes to 15 minutes after the start of the broadcast, 00:10:00 ~ 00:15:00','放送開始10分後から15分まで露出する場合、00:10:00～00:15:00'),12.5,G,1,w=596)
    c.er((1193,920,1225,944),c=WH);c.tx(1223,932.5,CAN(),14.5,K,1,'r');c.er((1298,920,1331,944));c.tx(1314,932.5,SAVE(),14.5,WH,2,'m');c.sv('liveconsole-layout',7)
def im8():
    c=C(O('8'));c.er((36,115,192,150),c=WH);c.tx(39,132.5,t('Layout Settings','レイアウト設定'),26,K,2);p,h,g,e=t(('Player','Chat','Product','Event'),('プレイヤー','チャット','商品','イベント'))
    for i,(x,v,o) in enumerate(((164,t('3-Column Default View','3段基本ビュー'),(p,h,g)),(428,t('3-Column Product View','3段商品ビュー'),(p,g,h)),(692.5,t('2-Column Chat View','2段チャットビュー'),(p,h)),(957,t('2-Column Product View','2段商品ビュー'),(p,g)),(1221,t('3-Column Event View','3段イベントビュー'),(p,h,e)))):
        q=K if i in(0,4) else (135,135,135);c.er((x-118,215,x+118,248),(x-118,464,x+118,514));c.tx(x,231.5,v,20,K,2,'m',w=232)
        r=('Displayed in the order of',', '.join(o)+'.') if L=='en' else ('、'.join(o[:2])+('、' if len(o)>2 else '順に'),(o[2]+'順に' if len(o)>2 else '')+'見えます。')
        c.tx(x,477.5,r[0],17.5,q,0,'m',w=230);c.tx(x,502,r[1],17.5,q,0,'m',w=230)
    c.er((1143,677,1186,705),c=WH);c.tx(1184,691,CAN(),20.5,K,2,'r');c.er((1278,677,1324,705));c.tx(1301,691,t('Edit','修正'),20,WH,2,'m');c.sv('liveconsole-layout',8)
def T3(k,e,j):return k if L=='ko' else e if L=='en' else j
def tog(c,x,y,on=1,w=27,h=14):
    c.rr((x,y-h/2+1.5,x+w,y+h/2-1.5),5.5,(66,104,241) if on else (200,200,200));q=x+w-h/2 if on else x+h/2
    c.rr((q-h/2,y-h/2,q+h/2,y+h/2),h/2,WH,(66,104,241) if on else (190,190,190))
    if on:c.d.line([(q-3,y),(q-.8,y+2.4),(q+3.4,y-2.4)],fill=(66,104,241),width=1)
def im9(P):
    """지금 운영 라이브콘솔 구성 (2026-12-30 확인). 한국어(ko)도 만듦"""
    src=O('9');s3=O('3');c=C(src);ko=L=='ko'
    if ko:
        c.er((168,138,438,158),c=WH);x=c.tx(170,148,'방송일시',9.8,G)+4;x=c.tx(x,148,'2025-07-23 12:30~15:30',10,K,2)+5
        q=tw('본방송',9,2)+13;c.rr((x,139,x+q,157),9,(232,238,253),(150,175,240));c.tx(x+q/2,148,'본방송',9,BL,2,'m');x+=q+4
        for v in('라이브 분석','라이브 상세'):q=tw(v,9)+25;c.rr((x,139,x+q,157),2,WH,BL);ext(c,x+5,148,11,BL);c.tx(x+19,148,v,9,BL);x+=q+4
        c.er((934,114,1000,127));c.tx(936,120.5,'시청시간(VH)',9.3,BL,2)
    else:
        c.er((122,130,153,146));c.tx(138,138,LIVE(),9.5,WH,2,'m');header(c,.74,170,128,900,2);widgets(c,(936,1042,1148,1254),120.5,133.5,9.3,12.5,97)
        c.er((1366,129,1417,147),c=WH);c.tx(1391,138,END(),10.2,RD,2,'m',w=58);c.er((109,199,320,218),c=WH);c.tx(c.tx(110,208.5,t('Actual Broadcast Time','実際の配信時間'),9.2,G)+4,208.5,'2025-06-24 01:19:13~01:50:55',9,K,2,w=346-114-tw(t('Actual Broadcast Time','実際の配信時間'),9.2))
        q=P.resize((261,466),Image.LANCZOS);c.im.paste(q.crop((0,4,261,466)),(111,231));c.d=ImageDraw.Draw(c.im)
    # 채팅 보관함
    c.er((398,192,848,230),(398,230,872,343),c=WH);c.d.line([(395,230),(883,230)],fill=(230,230,230));x=badge(c,c.tx(409,209,T3('채팅 보관함','Chat Archive','チャットアーカイブ'),13,K,2)+7,209,'4',10,17);x=help_(c,x+15,209,7.5);c.d.rectangle([402,229,x+7,230],fill=K)
    n1,n2,n3=T3(('맛있는순두부***','123456789012***','써니친구***'),('Tasty***','123456789012***','Sunny***'),('おいしい***','123456789012***','サニー***'))
    vc=T3('인증번호 1234','Verification code 1234','認証番号 1234');tr=T3('역시 믿고 사는 모비두','I always trust mobidoo.','やっぱり信頼のmobidooですね');M=T3('모비두','mobidoo','mobidoo')
    for y,n,v in((248,n1,vc),(271,n2,T3('배송은 언제될까요? 주말 전에 받아보고 싶어요. 정말 많이 기대하고','When will it be delivered? I hope to get it before','配送はいつですか？週末前に受け取りたいです。')),(286.5,'',T3('있습니다. 안전배송 바래요','the weekend. I\'m really looking forward to it.','とても楽しみにしています。')),(309.5,'me***',T3('구매인증합니다.1234567890','Purchase verified! 1234567890','購入認証します！1234567890')),(332,n3,tr)):
        x=c.tx(411,y,n,12.5,G)+7 if n else 411;c.tx(x,y,v,12.5,K,w=838-x)
    c.cp(src,(822,197,845,220),846,328)
    # 채팅
    cb=c.bg((560,356,640,374));c.er((398,350,872,757),c=cb);c.d=ImageDraw.Draw(c.im);c.tx(409,365,T3('채팅','Chat','チャット'),13,K,2)
    c.cp(src,(822,352,846,378),848,365);c.cp(src,(797,352,820,378),822,365);x=btn(c,819,364.5,T3('스크롤 중지','Stop Scrolling','スクロール停止'),9.8,22,pad=6);x=btn(c,x-3,364.5,T3('닉네임 변경','Change Nickname','ニックネーム変更'),9.8,22,pad=6);x=btn(c,x-3,364.5,T3('채팅 중지','Stop Chat','チャットを停止'),9.8,22,pad=6,icon=15)
    c.d.ellipse([x+5,359,x+16,370],outline=K,width=1);c.d.rectangle([x+8.5,362.5,x+12.5,366.5],fill=K);help_(c,x-13,364.5,7.5)
    y=388
    for m,n,ls in((1,M,[T3('맛있는 순두부님, 구매감사합니다.','Tasty, thank you for your purchase!','おいしいさん、ご購入ありがとうございます！')]),(0,n1,[vc]),(1,M,T3(['오늘 구매하시는 모든 분들께는 사은품으로 손수건도 함께 드리고 있어요.','구매하고 구매인증 이벤트도 참여해보세요.'],['Everyone who buys today also gets a free hand towel.','Buy now and join the purchase verification event too!'],['本日ご購入の方全員にハンドタオルをプレゼント中です。','購入認証イベントにもぜひご参加ください！'])),(0,'12387519566124123***',[T3('배송은 언제될까요? 주말 전에 받아보고 싶어요.','When will it be delivered? Before the weekend, please.','配送はいつですか？週末前に受け取りたいです。')]),(0,n3,[T3('재미있어요','This is fun!','おもしろいです')]),(0,n1,[vc]),(0,T3('참치사랑***','TunaLover***','ツナ大好き***'),T3(['전 정말 참치를 많이 먹는데요. 일어나서 한 캔,','연습 중에 한 캔, 대기실에서 한 캔을 먹는데요.'],['I eat a lot of tuna. One can when I wake up,','one while practicing and one in the waiting room.'],['ツナが大好きです。朝起きて1缶、','練習中に1缶、控室でも1缶食べます。'])),(0,n3,[tr]),(0,'me***',[T3('구매인증합니다! 1234','Purchase verified! 1234','購入認証します！1234')]),(1,M,[T3('안녕하세요. 모비두 입니다.','Hello, this is mobidoo.','こんにちは、mobidooです。')])):
        z=9.8;a=tw(n,z,1 if m else 0);h=26 if len(ls)==1 else 38;w=max(a+7+tw(ls[0],z),tw(ls[1],z) if len(ls)>1 else 0)+(26 if m else 22);X=422 if m else 419;yy=y+(13 if len(ls)==1 else 12.5)
        c.rr((409,y,409+w,y+h),9,(247,246,255) if m else WH,(205,203,232) if m else (212,215,220));c.tx(c.tx(X,yy,n,z,(110,105,230) if m else G,1 if m else 0)+7,yy,ls[0],z,K)
        if len(ls)>1:c.tx(X,y+25.5,ls[1],z,K)
        y+=h+8
    c.er((409,775,560,796),(398,807,881,831),c=WH);c.tx(412,785.5,T3("현재 사용 중인 닉네임 '모비두'","Currently Used Nickname 'mobidoo'","現在使用中のニックネーム 'mobidoo'"),10,G2)
    v=T3('자동반복','Auto Repeat','自動繰り返し');z=T3(9.8,9.3,9.6);w=tw(v,z)+11;c.rr((402,808,402+w,831),3,WH,(130,130,130));c.tx(407.5,819.5,v,z,K);x=402+w+7
    for im,b,v in((src,(407,812,420,827),T3('단축어','Shortcut','ショートカット')),(src,(460,812,474,827),T3('채팅관리','Chat Management','チャット管理')),(s3,(537,692,550,707),T3('공지 관리','Notice Management','お知らせ管理')),(s3,(603,692,617,707),T3('답글 관리','Reply Management','返信管理'))):x=c.tx(c.cp(im,b,x,819.5)+2,819.5,v,z,K)+T3(11,7,9)
    # 상품
    c.er((894,191,1382,603),c=WH);B2=(66,104,241);x=c.tx(909,206,T3('상품','goods','商品'),12.5,B2,2);c.d.rectangle([905,217,x+4,218],fill=B2)
    x=badge(c,c.tx(909,237,T3('총','Total','合計'),11.5,K,2)+6,237,'12',10,17)+8;v=T3('상품 연결','Link Product','商品をリンク');w=tw(v,9.8)+13;tl=1344;g=T3('그룹 노출 설정','Group exposure settings','グループインプレッションの設定');gz=fit(g,9.8,0,132);gx=tl-5-tw(g,gz);e=gx-8-w
    c.rr((x,226,e-4,248),3,WH,(190,190,190));c.tx(x+7,237,T3('상품명 검색','Search Product Name','商品名検索'),9.8,G2,w=e-4-x-30);c.cp(src,(1303,201,1317,215),e-22,237);btn(c,e+w,237,v,9.8,22,pad=6);c.tx(gx,237,g,gz,K);tog(c,tl,237,w=26)
    c.d.rectangle([894,255,1382,279],fill=(250,250,250));c.d.line([(894,254),(1382,254)],fill=(230,230,230));c.d.line([(894,280),(1382,280)],fill=(230,230,230))
    for a,w,v in((912,30,'NOW'),(951,46,T3('썸네일','Thumbnail','サムネイル')),(1040,80,T3('상품명','Product Name','商品名')),(1140,60,T3('가격','Price','価格')),(1193,44,T3('클릭수','Clicks','クリック数')),(1259,66,T3('판매 상태','Sales Status','販売状況')),(1343,68,T3('노출 여부','Exposure Status','表示可否'))):c.tx(a,267.5,v,9.2,(60,60,60),2,'m',w=w)
    crop=lambda n:src.crop((908,263+round(57.4*n),949,304+round(57.4*n)));R=[(crop(2),'MBD하우스','꽈배기 니트 스웨터',0,105.9,0,'8,906',1),(crop(3),'ABAB','실크스카프',30,125,180,'3,776',1),(crop(4),'MD몰','미닛 크로스백',44,99.9,180,'2,754',0),(crop(5),'MD몰','카세트 크로스백',0,206.05,0,'7,324',0),(Image.open(HERE+'/relive/t1.png'),'ABAB','데일리 향수',76,36,150,'4,632',0),(Image.open(HERE+'/relive/t3.png'),'ABAB','베리 팬케이크',94,17.9,298,'5,234',0)]
    f=lambda v:T3(f'{round(v*1000):,}원',f'${v:,.2f}',f'¥{round(v*100):,}')
    for i,(im,br,nm,o,a,b,cl,on) in enumerate(R):
        y=309+57.4*i
        if i==5:keep=c.im.crop((890,603,1390,640))
        c.rr((905,y-7,919,y+7),2,(66,104,241) if on else WH,(66,104,241) if on else (190,190,190))
        if on:c.d.line([(908.5,y),(911,y+3),(915.5,y-3)],fill=WH,width=2)
        im=im.convert('RGB');m=min(im.size);im=im.crop(((im.width-m)//2,(im.height-m)//2,(im.width+m)//2,(im.height+m)//2)).resize((42,42),Image.LANCZOS);c.im.paste(im,(930,round(y-21)),rmask4(42,4));c.d=ImageDraw.Draw(c.im)
        c.tx(986,y-8,br if ko else 'brand',9.8,G);c.tx(986,y+8,nm if ko else f'item {i+1}',10.5,K,1)
        if o:q=c.tx(1118,y-14,f(b),9.5,G);c.d.line([(1117,y-14),(q+1,y-14)],fill=G);c.tx(1118,y,f'{o}%',10.5,RD);c.tx(1118,y+14,f(a),10.8,K)
        else:c.tx(1118,y,f(a),10.8,K)
        c.tx(1193,y,cl,10,K,0,'m');u,v=T3('판매중','On Sale','販売中'),T3('품절','Sold Out','売り切れ');z=fit(u+v,9.2,0,64);w1,w2=tw(u,z,1)+11,tw(v,z)+11;X=1259-(w1+w2+4)/2;c.rr((X,y-12,X+w1+w2+4,y+12),5,(240,240,240));c.rr((X+2,y-10,X+2+w1,y+10),4,WH);c.tx(X+2+w1/2,y,u,z,K,1,'m');c.tx(X+2+w1+w2/2,y,v,z,G,0,'m')
        tog(c,1330,y,1 if i<4 else 0)
        if i<5:c.d.line([(894,y+28.5),(1382,y+28.5)],fill=(235,235,235))
    c.im.paste(keep,(890,603));c.d=ImageDraw.Draw(c.im)
    # 인서트
    c.er((905,624,992,645),c=WH);help_(c,badge(c,c.tx(907,634.5,T3('인서트','Insert','インサート'),13,K,2)+7,634.5,'12',10,17)+15,634.5,7)
    if not ko:
        D=c.d;c.er((909,664,997,797),(1107,663,1196,799),(1207,664,1294,823),c=(250,250,250));cx,cy=976,692;D.polygon([(cx+(17 if k%2 else 13)*math.cos(math.pi*k/12),cy+(17 if k%2 else 13)*math.sin(math.pi*k/12)) for k in range(24)],fill=(255,205,40),outline=K);c.tx(cx,cy,'SALE',9,K,3,'m')
        D.rounded_rectangle([1110,667,1192,712],5,fill=(22,170,150));c.tx(1151,682,t('LIVE DEAL','ライブ特価'),13,(255,225,70),3,'m',w=74);D.rounded_rectangle([1119,694,1183,706],6,fill=WH);c.tx(1151,700,t('Today only','本日限定'),8,K,2,'m')
        D.rounded_rectangle([1213,712,1288,794],6,fill=(255,244,214),outline=(225,95,60),width=2);c.tx(1250.5,728,'WELCOME',11.5,(225,95,60),3,'m');c.tx(1250.5,743,t('COUPON','クーポン'),11.5,(20,130,115),3,'m');D.line([(1219,755),(1282,755)],fill=(225,95,60));c.tx(1250.5,774,'30%',20,(225,95,60),3,'m')
        for x in(907,1006,1105,1205,1304):
            v=t('Image Show','イメージ 表示');s=C(c.im.copy());s.rr((x+13,799,x+79,817),3,WH,(190,190,190));s.tx(x+46,808.2,v,8.8,K,0,'m');r=min(x+80,1369);c.im.paste(s.im.crop((x+12,798,r,818)),(x+12,798));c.d=ImageDraw.Draw(c.im)
    c.sv('liveconsole-intro',1)
def rmask4(n,r):
    m=Image.new('L',(n*4,n*4),0);ImageDraw.Draw(m).rounded_rectangle([0,0,n*4-1,n*4-1],r*4,fill=255);return m.resize((n,n),Image.LANCZOS)
def im1():
    src=Image.open(HERE+f'/../live-tips-schedule-copy/{L}/01.png').convert('RGB');c=C(src);dy=t(0,-26);c.er((1385,612+dy,1836,704+dy),c=WH);c.im.paste(src.crop((1000,702+dy,1340,720+dy)),(1500,702+dy));c.d=ImageDraw.Draw(c.im)
    V=[t('Public','公開'),t('Private','非公開')];B=[t('Copy Schedule','編成表をコピー'),t('Live Console','ライブコンソール'),t('Prompter','プロンプター')];y=658+dy;x1=1817;z=13.5;xs=[]
    while 1:
        w=[tw(v,z,1)+17 for v in B];s=[tw(v,z,1)+20 for v in V]
        if sum(w)+sum(s)+4*4+12<x1-1385:break
        z-=.1
    x=x1-sum(w)-8;X=x-8-sum(s)-6;c.rr((X,y-16,X+sum(s)+6,y+16),5,(241,243,245));c.rr((X+3,y-13,X+3+s[0],y+13),4,WH);c.tx(X+3+s[0]/2,y,V[0],z,K,1,'m');c.tx(X+3+s[0]+s[1]/2,y,V[1],z,G,1,'m')
    for v,q in zip(B,w):c.rr((x,y-16,x+q,y+16),5,WH,(206,212,218));c.tx(x+q/2,y,v,z,K,1,'m');xs.append((x,q));x+=q+4
    sys.path.insert(0,HERE);import lib
    r=c.im.convert('RGBA');x,q=xs[1];lib.pop(r,c.im.copy(),(round(x)+1,y-15,round(q)-2,30),1.3);c.im=r.convert('RGB');c.sv('liveconsole-layout',1)
def im2():
    d=f'{OUT}/liveconsole-layout/{L}/';os.makedirs(d,exist_ok=True);Image.open(HERE+f'/../live-list-edit/{L}/03.png').save(d+'02.png')
if __name__=='__main__':
    for L in('en','ja'):P=player();im1();im2();im3(P);im3(P,True);im5();im6();im7();im8();im9(P)
    L='ko';im9(None)
