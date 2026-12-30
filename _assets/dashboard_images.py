import html,os,math,base64,sys
from playwright.sync_api import sync_playwright
BL='#0019FF';B='#4478f0'
PTR='data:image/png;base64,'+base64.b64encode(open('/home/claude/repo/_assets/pointer.png','rb').read()).decode()
LG='en'
def t(e,j): return e if LG=='en' else j
n=lambda v:f'{v:,}'
def hms(s): s=int(s);return f'{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}'
def money(v): return t(f'${v:,}',f'¥{v*100:,}')
def mil(v): return t(f'{int(v/1e5)/10} million',f'{int(v/1e5)/10}百万') if v>=1e6 else n(v)
def dur(s):
    s=int(s);h,m,x=s//3600,s%3600//60,s%60
    return t(f'{h:,}h {m}m {x}s',f'{h:,}時間{m}分{x}秒')
UV=lambda:t('UV (Unique Viewers)','UV（ユニーク視聴者）');PV=lambda:t('PV (Page Views)','PV（ページビュー）')
TOT=lambda:t('Total','合計')
CSS='''*{box-sizing:border-box}body{margin:0;background:#fff;font-family:Inter,"Noto Sans CJK JP";color:#222;font-size:13px;line-height:1.35}
#r{width:1520px;padding:64px 40px;position:relative;background:#fff}
.fr{position:relative;background:#ebecf0;border:2px solid #d9daeb;border-radius:9px;box-shadow:0 2px 6px rgba(120,120,190,.12);padding:28px 34px;overflow:hidden}
.p{background:#fff;border-radius:16px;padding:24px;position:relative}
h2{margin:0;font-size:22px}h3{margin:0;font-size:17px}h1{margin:0 0 22px;font-size:23px}h1 i{font-style:normal;font-weight:400;color:#555;margin:0 10px}
.info{color:#555;font-size:12px;display:flex;align-items:center;gap:5px;margin:10px 0 14px}.info b{width:15px;height:15px;border-radius:50%;background:#5aa2f7;color:#fff;font-size:10px;display:inline-flex;align-items:center;justify-content:center}
.g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:13px}
.c{background:#fafafa;border:1px solid #e7e7ec;border-radius:11px;padding:15px 15px 16px;position:relative}
.c .h{color:#4478f0;font-weight:700;font-size:13.5px;border-bottom:1px solid #e9e9ee;padding-bottom:12px;margin-bottom:10px;white-space:nowrap;letter-spacing:-.1px}
.row{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:12.5px;color:#444;min-height:25px;white-space:nowrap}
.v{font-size:18px;font-weight:700;margin:3px 0 8px}.v:last-child{margin-bottom:0}
.q{display:inline-flex;width:14px;height:14px;border:1px solid #999;border-radius:50%;font-size:9px;align-items:center;justify-content:center;color:#888;margin-left:5px;font-weight:500;vertical-align:-1px}
.bd{border-radius:99px;font-size:11.5px;font-weight:700;padding:4px 9px;display:inline-block;line-height:1.2}
.up{background:#e4f7e6;color:#15892b}.dn{background:#fdeeee;color:#e0312f}.ze{background:#efeff1;color:#666}
.tabs{display:flex;gap:4px;border-bottom:2px solid #e2e3ea;font-weight:700;font-size:16px;color:#666}.tabs span{padding:7px 10px;margin-bottom:-2px;border-bottom:2px solid transparent}.tabs .on{color:#4478f0;border-color:#4478f0}
.seg{display:inline-flex;background:#f1f1f4;border-radius:7px;padding:4px;color:#999;font-weight:600;font-size:12.5px;white-space:nowrap}.seg span{padding:6px 10px}.seg .on{background:#fff;color:#222;border-radius:5px;box-shadow:0 1px 3px rgba(0,0,0,.14)}
.btn{border:1px solid #4478f0;color:#4478f0;border-radius:6px;padding:8px 11px;font-weight:600;background:#fff;font-size:13px;white-space:nowrap}
.in{border:1px solid #cfd0d6;border-radius:6px;height:36px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;background:#fff;font-size:13.5px}
.hl{border:5px solid #0019FF!important;border-radius:12px;box-shadow:0 6px 14px rgba(0,25,255,.4)!important;background:#fff}
.fl{display:flex;align-items:center;min-height:58px;border-bottom:1px solid #eeeef2}.fl>b{width:140px;padding-left:4px}
table{border-collapse:collapse;width:100%;font-size:13px}th{background:#f7f7f9;text-align:left;padding:13px 12px;font-weight:700;color:#444;white-space:nowrap}td{padding:12px;border-bottom:1px solid #ececf0;white-space:nowrap}td.s,th.s{background:#f8f8fa}th.s{background:#efeff1}.tr td{font-weight:700}.ar{color:#bbb;font-weight:400;margin-left:5px}.sub{color:#aaa;font-weight:400}
.pt{position:absolute;height:52px;z-index:9}
.tg{display:flex;justify-content:space-between;align-items:center;gap:20px;font-weight:600;font-size:14.5px;padding:9px 0;white-space:nowrap}.tg i{width:46px;height:24px;border-radius:99px;background:#3f78f3;position:relative;flex:none;color:#fff;font:700 8px/24px Inter;padding-left:7px}.tg i:after{content:"";position:absolute;right:2px;top:2px;width:20px;height:20px;border-radius:50%;background:#fff}.tg i.off{background:#d9d9de;color:#777;padding-left:25px}.tg i.off:after{left:2px;right:auto}
.cmp{display:flex;justify-content:flex-end;align-items:center;gap:5px;font-size:12.5px;white-space:nowrap}.cmp u{font-weight:600}
.set{width:34px;height:34px;background:#e8f0fe;border-radius:6px;display:inline-flex;align-items:center;justify-content:center;margin-left:6px}
svg text{font-family:Inter,"Noto Sans CJK JP"}'''
Q='<span class=q>?</span>'
SET=f'<span class=set><svg width=18 height=16 viewBox="0 0 18 16" stroke="{B}" stroke-width="1.6" fill="#e8f0fe"><path d="M0 3h18M0 8h18M0 13h18"/><circle cx=12 cy=3 r=2 /><circle cx=5 cy=8 r=2 /><circle cx=12 cy=13 r=2 /></svg></span>'
CMP=lambda:f'<span class=cmp><span class=q style="margin:0;border-color:#444;color:#444">i</span><b>2026-12-23~2026-12-30</b><span style="color:#999">vs</span><u>2026-12-15~2026-12-22</u>{SET}</span>'
def bd(r):
    if r=='new': return f'<span class="bd up">↑ {t("Newly Occurred","新規発生")}</span>'
    if r is None: return '<span class="bd ze" style="padding:4px 19px">-</span>'
    return f'<span class="bd {"up" if r>0 else "dn" if r<0 else "ze"}">{"↑ " if r>0 else "↓ " if r<0 else ""}{abs(r)}%</span>'
AV=lambda:t('Average per broadcast','放送あたりの平均')
def card(h,a,b,r,day=False,extra='',cls=''):
    ws=' style="white-space:normal;line-height:1.2"' if r=='new' else ''
    z=lambda v:' style="color:#aaa"' if v=='0' else ''
    return f'<div class="c {cls}"><div class=h>{h}</div><div class=row><span>{TOT()}{Q}</span>{bd(r)}</div><div class=v{z(a)}>{a}</div><div class=row><span{ws}>{t("Daily average","日平均") if day else AV()}{Q}</span>{bd(r)}</div><div class=v{z(b)}>{b}</div>{extra}</div>'
PRE=[(UV,1964640,8186,12.4),(PV,2304000,9600,8.6),(lambda:t('<span style="font-size:12.6px;letter-spacing:-.3px">Receive notification click count</span>','<span style="font-size:12.6px">通知を受信するクリック数</span>'),8160,34,-3.2),(lambda:t('<span style="font-size:12.2px;letter-spacing:-.45px">Number of notification registrations</span>','通知登録数'),5040,21,5.1),(lambda:t('Product Clicks','商品クリック数'),9120,38,-12.4),(lambda:t('Broadcast Share Clicks','配信共有クリック数'),1920,8,'new')]
def pre(k=None,hi=None,tip='',full=False):
    f=n if full else mil
    return ''.join(card(h(),f(a),f(b),r,extra=tip if i==hi else '',cls='hl' if i==hi else '') for i,(h,a,b,r) in enumerate(PRE[:k]))
VH=9520*3600+40*60
def live():
    L=[(t('Number of Broadcasts','配信数'),n(240),n(30),0,1),(t('Watch Time (VH)','視聴時間（VH）'),dur(VH),dur(VH/240),6.3),(UV(),mil(1756800),n(7320),9.7),(PV(),mil(2092800),n(8720),7.5),(t('Payment Amount','決済金額'),money(1188000),money(4950),12.4),
    (t('Product Clicks','商品クリック数'),n(9600),n(40),4.8),(t('Number of Chat Messages','チャット数'),n(8880),n(37),-2.6),(t('Number of Likes','いいね数'),n(9840),n(41),3.9),(t('Banner Clicks','バナークリック数'),n(4560),n(19),0),(t('Slot banner clicks','スロットバナークリック数'),n(3120),n(13),'new'),
    (t('Broadcast Share Clicks','配信共有クリック数'),n(2160),n(9),-5.2),(t('Coupon Clicks','クーポンクリック数'),n(1440),n(6),2.1),(t('Event Participation','イベント参加'),n(1200),n(5),8.4),(t('Reward Participation','リワード参加'),n(720),n(3),-1.9)]
    return ''.join(card(x[0],x[1],x[2],x[3],len(x)>4) for x in L)
def vod():
    L=[(t('Number of Broadcasts','配信数'),n(60),'7.5',0,1),(t('Watch Time (VH)','視聴時間（VH）'),dur(1260*3600),dur(21*3600),33.3),(UV(),n(9000),n(150),40),(PV(),n(9900),n(165),25.1),(t('Payment Amount','決済金額'),money(54000),money(900),'new'),(t('Product Clicks','商品クリック数'),n(2400),n(40),12.4),(t('Number of Likes','いいね数'),n(1800),n(30),-8.7),(t('Banner Clicks','バナークリック数'),n(900),n(15),-12.4),(t('Broadcast Share Clicks','配信共有クリック数'),n(300),n(5),0)]
    return ''.join(card(x[0],x[1],x[2],x[3],len(x)>4) for x in L)
INFO=lambda s:f'<div class=info><b>i</b>{s}</div>'
RATE=lambda:INFO(t('The change rate is displayed to the first decimal place, and the second decimal place is truncated without rounding.','増減率は小数点第一位まで表示され、第二位以下は切り捨てられます。'))
CAL='<svg width=16 height=16 viewBox="0 0 16 16" fill=none stroke="#aaa"><rect x=1.5 y=2.5 width=13 height=12 rx=1.5 /><path d="M1.5 6h13M5 1v3M11 1v3M4 9h8M4 12h8"/></svg>'
def period(): return f'<b>{t("Query Period","照会期間")}</b><span class=in style="width:225px">2026-12-23{CAL}</span><span class=in style="width:225px;margin:0 10px">2026-12-30{CAL}</span><span class=seg><span>{t("Today","今日")}</span><span class=on>{t("1 week ago","1週間前")}</span><span>{t("1 month ago","1か月前")}</span><span>{t("3 months ago","3ヶ月前")}</span><span>{t("Direct selection","直接選択")}</span></span>'
def filt(hi=False,title=True):
    a=f'<div class=fl><b>{t("Manager","担当者")}</b><span class=in style="width:225px;color:#aaa">{t("All","全体")}<span>⌃⌄</span></span></div>'
    p=f'<div class="fl {"hl" if hi else ""}" {"id=per style=\'width:max-content;padding-right:14px;margin:4px 0 4px -5px\'" if hi else ""}>{period()}</div>'
    return (f'<h1>{t("Analysis","分析")}<i>›</i>{t("Dashboard","ダッシュボード")}</h1>' if title else '')+f'<div class=p style="padding:10px 24px 16px">{a}{p}<div style="display:flex;justify-content:flex-end;gap:18px;align-items:center;padding-top:14px;font-weight:600">{t("Reset","リセット")}<span class=btn>{t("Search","検索")}</span></div></div>'
def lv(i): return f'<div class=tabs style="margin:22px 0 14px;font-size:18px"><span {"class=on" if i==0 else ""}>{t("Live","ライブ")}</span><span {"class=on" if i==1 else ""}>VOD</span></div>'
def tog(on2=True,one=False): return f'<div class=tg>{t("Comparison between peers","同期の比較")}<i>ON</i></div><div style="border-top:1px solid #eee"></div><div class=tg>{t("Number abbreviation","数字の省略表記")}<i class="{"" if on2 else "off"}">{"ON" if on2 else "OFF"}</i></div>'
HEAD=lambda s,right=True:f'<div style="display:flex;justify-content:space-between;align-items:center"><h2>{s}</h2>{CMP() if right else ""}</div>'
def ptr(x,y): return f'<img class=pt src="{PTR}" style="left:{x}px;top:{y}px">'
DAYS=['2026-12-%d'%d for d in range(23,31)]
def chart(v,mx,step,avg):
    X0,X1,Y0,Y1=104,1290,42,330;H=Y1-Y0;W=(X1-X0)/8;s=''
    for i in range(6):
        y=Y1-H*i/5;s+=f'<path d="M{X0} {y}H{X1}" stroke="{"#777" if i==0 else "#e6e6ec"}"/><text x={X0-10} y={y+4} text-anchor=end font-size=11.5 fill="#777">{int(step*i):02d}:00:00</text>'
    for i in range(9): s+=f'<path d="M{X0+W*i} {Y0}V{Y1}" stroke="#e6e6ec"/>'
    for i,a in enumerate(v):
        h=H*a/mx;x=X0+W*i;s+=f'<rect x={x+W*.15} y={Y1-h} width={W*.7} height={h} fill="#6fa6fa"/><text x={x+W/2} y={Y1+20} text-anchor=middle font-size=11.5 fill="#777">{DAYS[i]}</text>'
    s+=f'<path d="M{X0+W/2} {Y1-3} '+' '.join(f'L{X0+W*(i+.5)} {Y1-3-(i%3)}' for i in range(1,8))+f'" fill=none stroke="{B}" stroke-width=2 />'
    a,b=t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間')
    s+=f'<text x={X0-10} y=22 text-anchor=end font-size=11.5 fill="#777">hh:mm:ss</text><rect x=555 y=10 width=13 height=13 rx=3 fill="#6fa6fa"/><text x=574 y=21 font-size=12.5 fill="#555">{a}</text><circle cx=672 cy=16.5 r=5.5 fill="#fff" stroke="{B}" stroke-width=2 /><text x=683 y=21 font-size=12.5 fill="#555">{b}</text>'
    return f'<div style="border:1px solid #dedfe6;border-radius:16px;padding:12px 6px 4px"><svg width=1306 height=364>{s}</svg></div>'
GT=lambda:f'<div class=tabs><span class=on>{t("General","一般")}</span><span>{t("By Referrer","リファラー別")}</span><span>{t("By Channel (FC)","チャンネル（FC）別")}</span></div>'
def chartimg(v,mx,step,isv):
    seg=[t('Watch Time','視聴時間'),t('UV (Unique Viewers) / PV (Page Views)','UV（ユニーク視聴者）/ PV（ページビュー）'),t('Click Event','クリックイベント')]+([t('Like','いいね')] if isv else [t('Chat Participation','チャット参加'),t('Event Participation','イベント参加')])+[t('Payment Amount','決済金額')]
    S='<span class=seg>'+''.join(f'<span {"class=on" if i==0 else ""}>{x}</span>' for i,x in enumerate(seg))+'</span>'
    return f'<div class=fr style="padding-top:18px;padding-bottom:0"><div class=p style="border-radius:16px 16px 0 0;padding-bottom:22px"><div style="position:absolute;left:24px;right:24px;top:103px;border-top:2px solid #e2e3ea"></div><div class=hl style="width:max-content;padding:15px 18px 15px;margin:-10px 0 20px -18px;position:relative"><h2 style="font-size:20px;margin-bottom:8px">{t("VOD Chart","VODチャート") if isv else t("Live Chart","ライブチャート")}</h2>{GT()}<div style="height:12px"></div>{S}</div>{chart(v,mx,step,0)}</div></div>'
W=lambda i:t(['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][i],'月火水木金土日'[i])
import datetime
def dt(d,h,m,s=0): x=datetime.date(2026,12,d);return f'2026-12-{d} ({W(x.weekday())}) {h:02d}:{m:02d}:{s:02d}'
TI=['Summer beauty picks','Winter skincare special','Holiday gift guide','Cozy home essentials','New arrivals preview','Weekend kitchen deals','One-day flash sale']
ST=[(23,8,0),(23,8,20),(23,8,40),(23,9,0),(23,9,20),(23,9,40),(23,10,0)]
UVS=[7410,6980,8120,7265,7730,6845,7520];SEC=[19,21,18,20,22,17,19]
VUV=[162,148,175,139,156,151];VSEC=[510,486,528,497,515,502]
AR='<span class=ar>⇅</span>';DL=lambda:f'<span class=btn>{t("Download","ダウンロード")}</span>'
def tbl(heads,rows,s=(),wid=None,hl0=None):
    h=''.join(f'<th class="{"s" if i in s else ""}" {f"style=width:{wid[i]}px" if wid else ""}>{x}{AR}</th>' for i,x in enumerate(heads))
    b=''.join(f'<tr class="{"tr" if k==0 else ""}">'+''.join(f'<td class="{"s" if i in s else ""}">{x}</td>' for i,x in enumerate(r))+'</tr>' for k,r in enumerate(rows))
    return f'<table style="table-layout:fixed"><tr>{h}</tr>{b}</table>'
def tframe(title,body,h,info='',dl=True):
    return f'<div class=fr style="padding-top:0;padding-bottom:0;height:{h}px"><div class=p style="border-radius:0;height:100%;overflow:hidden"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px"><h3>{title}</h3>{DL()}</div>{info}<div style="overflow:hidden">{body}</div><div style="position:absolute;right:24px;top:{190 if info else 160}px;width:12px;height:78px;background:#d8d8dc;border-radius:4px"></div></div></div>'
LT=lambda:f'{t("Broadcast Start Time","配信開始時間")} <span class=sub>{t("Live Date and Time","ライブ日時")}</span>'
def lrow(i):
    a=ST[i];return f'{dt(a[0],a[1],a[2],7+i*3)}<br><span class=sub>{dt(*a)}</span>'
VD=[(23,18,30,12),(23,15,9,41),(22,19,0,25),(21,16,5,3),(19,11,20,48),(18,20,40,17)]
def split(u,p):
    r=[round(u*x/100) for x in p[:-1]];return r+[u-sum(r)]
def det(isv):
    H=[t('Release Date and Time','公開日時') if isv else LT(),t('Title','タイトル'),t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間'),UV(),PV(),t('Product Clicks','商品クリック数'),t('Banner Clicks','バナークリック数')]
    T=lambda c:f'{TOT()} <span style="color:{B}">{c}</span>'
    if isv:
        R=[[T(60),'-',hms(1260*3600),'00:08:24','9,000','9,900','2,400','900']]+[[dt(*VD[i]),TI[i],hms(VUV[i]*VSEC[i]),hms(VSEC[i]),VUV[i],round(VUV[i]*1.1),[43,38,47,36,41,39][i],[16,14,17,13,15,15][i]] for i in range(6)]
    else:
        R=[[T(240),'-',hms(VH),'00:00:19','1,756,800','2,092,800','9,600','4,560']]+[[lrow(i),TI[i],hms(UVS[i]*SEC[i]),hms(SEC[i]),n(UVS[i]),n(round(UVS[i]*1.19)),[41,38,45,39,43,36,40][i],[20,18,22,18,20,17,19][i]] for i in range(7)]
    return tbl(H,R,(2,3,6,7),[t(285,245),t(180,190),t(125,130),t(180,150),t(170,195),t(152,180),t(140,140),180])
def det2(isv):
    H=[t('Release Date and Time','公開日時') if isv else LT(),t('Title','タイトル'),'Android','iOS','Mac OS','Windows','Etc',t('Male','男性'),t('Female','女性'),t('Others (Gender-neutral)','その他（性別問わず）')]
    T=lambda c:f'{TOT()} <span style="color:{B}">{c}</span>'
    if isv: R=[[T(60),'-','3,600','3,240','900','1,260','0','1,890','2,970','540']]
    else: R=[[T(240),'-','790,560','614,880','140,544','210,816','0','210,816','421,632','70,272']]
    for i in range(6 if isv else 5):
        u=(VUV if isv else UVS)[i];o=split(u,[40,36,10,14] if isv else [45,35,8,12]);m=round(u*(.6 if isv else .4));g=split(m,[35,55,10] if isv else [30,60,10])
        R.append([dt(*VD[i]) if isv else lrow(i),TI[i]]+[n(x) for x in o]+['0']+[n(x) for x in g])
    return tbl(H,R,(2,3,4,5,6),[t(285,250),t(180,190),t(98,105),t(98,105),t(100,105),t(108,110),t(76,80),t(88,95),t(92,95),t(205,210)])
def pay(isv):
    H=[t('Release Date and Time','公開日時') if isv else LT(),t('Title','タイトル'),t('Product Quantity','商品数量'),t('Number of Orders','注文件数'),t('Payment Amount','決済金額')]
    T=lambda c:f'{TOT()} <span style="color:{B}">{c}</span>'
    o=[21,17,24,15,19,18] if isv else [104,92,113,97,101,95]
    R=[[T(60 if isv else 240),'-']+(['1,800','1,080',money(54000)] if isv else ['39,600','23,760',money(1188000)])]
    R+=[[dt(*VD[i]) if isv else lrow(i),TI[i],round(o[i]*5/3),o[i],money(o[i]*50)] for i in range(6 if isv else 5)]
    return tbl(H,R,(),[320,440,185,190,185])
CO=['#6fa6fa','#f39c4a','#a3d94e','#9cc3fb']
def donut(title,items,total,tip=None):
    cx,cy,R=205,195,100;s='';a=-math.pi/2;lg=''
    for i,(nm,p,v) in enumerate(items):
        b=a+2*math.pi*p/100;big=int(p>50);r=R
        P=lambda q,rr:(cx+rr*math.cos(q),cy+rr*math.sin(q))
        (x1,y1),(x2,y2)=P(a,r),P(b,r)
        s+=f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {big} 1 {x2:.1f} {y2:.1f}Z" fill="{CO[i]}"/>'
        m=(a+b)/2;(x3,y3),(x4,y4)=P(m,R),P(m,R+16);d=1 if math.cos(m)>=0 else -1
        s+=f'<path d="M{x3:.1f} {y3:.1f}L{x4:.1f} {y4:.1f}h{8*d}" fill=none stroke="{CO[i]}"/>'
        X=x4+11*d
        s+=f'<text x={X:.1f} y={y4-3:.1f} font-size=11 fill="#444" text-anchor={"start" if d>0 else "end"}>{nm} ({p}%)</text><text x={X:.1f} y={y4+11:.1f} font-size=11 fill="#444" text-anchor={"start" if d>0 else "end"}>{v:,}</text>'
        a=b;lg+=f'<span style="display:inline-flex;align-items:center;gap:5px"><i style="width:12px;height:12px;border-radius:3px;background:{CO[i]}"></i>{nm}</span>'
    s+=f'<circle cx={cx} cy={cy} r=52 fill="#fafafa"/><text x={cx} y={cy-5} text-anchor=middle font-weight=700 font-size=14>{TOT()}</text><text x={cx} y={cy+17} text-anchor=middle font-weight=700 font-size=14>{total:,}</text>'
    return f'<div style="background:#fafafa;border-radius:12px;padding:18px 8px;position:relative"><b style="padding-left:12px;color:#444">{title}</b><svg width=412 height=380 style="display:block;margin:auto">{s}</svg><div style="display:flex;justify-content:center;gap:14px;font-size:13px">{lg}</div>{tip or ""}</div>'
def viewer(isv):
    if isv: u,m=9000,5400;o=[('Android',40),('iOS',36),('Windows',14),('MacOS',10)];g=[55,35,10];ag=[25,35,25,15]
    else: u,m=1756800,702720;o=[('Android',45),('iOS',35),('Windows',12),('MacOS',8)];g=[60,30,10];ag=[20,35,30,15]
    pc=lambda T,p:round(T*p/100)
    ot=t('OS Usage Ratio (Unique Viewers)','OS利用比率（ユニーク視聴者）')
    tip=f'<div style="position:absolute;left:120px;top:262px;background:#fff;border-radius:8px;box-shadow:0 2px 12px rgba(0,0,0,.25);padding:9px 12px;font-size:12.5px;white-space:nowrap"><b>{ot}</b><br><span style="border-left:4px solid {CO[1]};padding-left:7px">36% 3,240 <span style="color:#999">iOS</span></span></div>' if isv else None
    c=lambda h,v:f'<div style="border:1px solid #e7e7ec;background:#fafafa;border-radius:11px;padding:16px"><b style="color:#555">{h}</b><div style="font-size:19px;font-weight:700;margin-top:7px">{v:,}</div></div>'
    G=[(t('Female','女性'),g[0]),(t('Male','男性'),g[1]),(t('Others','その他'),g[2])];A=[(t('20s','20代'),ag[0]),(t('30s','30代'),ag[1]),(t('40s','40代'),ag[2]),(t('Others','その他'),ag[3])]
    f=lambda L,T:[(a,p,pc(T,p)) for a,p in L]
    return f'<div class=fr style="padding-top:18px;padding-bottom:0"><div class=p style="border-radius:16px 16px 0 0"><h2 style="font-size:20px;margin-bottom:16px">{t("Viewer Analysis","視聴者分析")}</h2><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:20px">{c(UV(),u)}{c(t("Member","会員"),m)}{c(t("Non-member","非会員"),u-m)}</div>{GT()}<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:14px">{donut(ot,f(o,u),u,tip)}{donut(t("Gender Ratio (Members)","性別比率（会員）"),f(G,m),m)}{donut(t("Age Group Ratio (Members)","年齢層比率（会員）"),f(A,m),m)}</div></div></div>'
def items(rows):
    c=lambda b,x,al='center',fs=19:f'<div style="background:{b};border-radius:9px;display:flex;align-items:center;justify-content:{al};font-weight:700;font-size:{fs}px;padding:11px 24px;min-height:52px;white-space:nowrap">{x}</div>'
    fs=t(16.5,16)
    s=c('#e2e0df',t('Item','項目'))+c('#e2e0df',t('Detailed Data Items','詳細データ項目'))
    for (b,h,L) in rows:
        k=5 if max(map(len,L))>4 else 4 if len(L[0])!=3 else 3
        s+=c(b,h,fs=fs)+f'<div style="background:{b};border-radius:9px;padding:12px 24px;display:grid;grid-template-columns:repeat({k},1fr);gap:8px 14px;align-items:center;font-weight:700;font-size:{t(15,14.5) if k<5 else t(13.6,13)}px;line-height:1.3">'+''.join(f'<span>{x}</span>' for l in L for x in l+['']*(k-len(l)))+'</div>'
    return f'<div style="display:grid;grid-template-columns:{t(300,290)}px 1fr;gap:9px;width:1500px;margin:-52px -30px">{s}</div>'
def it(isv):
    bs,p,bn,sb,cp=[t(a,b) for a,b in(('Broadcast Share Clicks','配信共有クリック数'),('Product Clicks','商品クリック数'),('Banner Clicks','バナークリック数'),('Slot banner clicks','スロットバナークリック数'),('Coupon Clicks','クーポンクリック数'))]
    av=lambda x:t('Average '+x,'平均'+x)
    pp=(t('Payment Amount','決済金額'));wt=t('Watch Time','視聴時間')
    R=[('#dcf8cb',wt,[[wt,t('Average Watch Time','平均視聴時間')]]),('#d6e8f3',t('UV (Unique Viewers) / PV (Page Views)','<span style="font-size:13px">UV（ユニーク視聴者）/ PV（ページビュー）</span>') if LG=='ja' else '<span style="text-align:center;line-height:1.3">UV (Unique Viewers) /<br>PV (Page Views)</span>',[['UV',t('Average UV','平均UV'),'PV',t('Average PV','平均PV')]])]
    ck=[bs,p,bn] if isv else [bs,p,bn,sb,cp]
    R.append(('#fff0a3',t('Click Event','クリックイベント'),[ck,[av(x) for x in ck]]))
    lk=t('Number of Likes','いいね数');ch=t('Number of Chat Messages','チャット数');ev=t('Event Participation','イベント参加');rw=t('Reward Participation','リワード参加')
    if isv: R.append(('#bdf5de',t('Like','いいね'),[[lk,av(lk)]]))
    else: R+= [('#f9dfd2',t('Chat Participation','チャット参加'),[[ch,av(ch),lk,av(lk)]]),('#bdf5de',ev,[[ev,av(ev),rw,av(rw)]])]
    R.append(('#bccfe9',pp,[[pp,av(pp)]]))
    return items(R)
SH=lambda s:f'<h3 style="margin:0 0 12px">{s}</h3>'
LP=lambda:t('Live Preview','ライブ予告')
def pop(style,on2=True,hand='',hdr=True):
    return f'<div class=hl style="position:absolute;z-index:5;padding:10px 14px;{style}">{f"<div style=text-align:right>{CMP()}</div>" if hdr else ""}<div style="margin-left:auto;width:max-content;box-shadow:0 2px 10px rgba(0,0,0,.14);border-radius:10px;padding:5px 14px;margin-top:8px">{tog(on2)}</div>{hand}</div>'
def im(k):
    if k==1: return f'<div class=fr>{filt()}</div>'
    if k==2:
        two=lambda full:SH(LP())+f'<div class=g style="grid-template-columns:250px 250px">{pre(2,full=full)}</div>'
        tg=lambda on,y:f'<div style="position:absolute;right:46px;top:{y}px;width:{t(300,250)}px;background:#fff;border-radius:12px;box-shadow:0 2px 12px rgba(0,0,0,.16);padding:6px 16px 12px;z-index:6"><div class=tg>{t("Comparison between peers","同期の比較")}<i>ON</i></div><div class="tg hl" style="padding:6px 11px;margin:0 -14px;border-width:4px!important">{t("Number abbreviation","数字の省略表記")}<i class="{"" if on else "off"}">{"ON" if on else "OFF"}</i></div></div>'
        return f'<div class=fr style="height:905px">{filt()}{lv(0)}<div class=p>{HEAD(t("Live Analysis","ライブ分析"))}{RATE()}{SH(LP())}<div class=g>{pre(5)}</div></div><div class=hl style="position:absolute;left:500px;top:305px;padding:16px;z-index:6">{two(False)}</div><div class=hl style="position:absolute;left:500px;top:605px;padding:16px;z-index:6">{two(True)}</div>{tg(1,465)}{tg(0,655)}{ptr(1345,394)}</div>'
    if k==3:
        tip='<div style="position:absolute;left:4px;top:36px;background:#333;color:#fff;border-radius:7px;padding:8px 13px;font-size:14px;z-index:3">2,304,000<i style="position:absolute;left:34px;bottom:-6px;border:6px solid transparent;border-bottom:0;border-top-color:#333"></i></div>'
        return f'<div class=fr style="padding-top:6px">{lv(0)}<div class=p>{HEAD(t("Live Analysis","ライブ分析"))}{RATE()}{SH(LP())}<div class=g>{pre(None,1,tip)}</div><div style="height:26px"></div>{SH(t("Live","ライブ"))}<div class=g>{live()}</div><div style="position:absolute;right:24px;top:64px;background:#fff;border-radius:10px;box-shadow:0 2px 10px rgba(0,0,0,.14);padding:0 14px;z-index:4;zoom:.86">{tog()}</div></div></div>'
    if k==4:
        ex=f'<div class=hl style="position:absolute;right:120px;top:640px;z-index:7;padding:14px 18px;text-align:center;line-height:2.5">{bd("new")} &nbsp;{bd(None)}<br>{bd(12.4)} &nbsp;{bd(0)} &nbsp;{bd(-12.4)}</div>'
        return f'<div class=fr style="padding-top:22px;padding-bottom:0">{filt(True,False)}{lv(0)}<div class=p style="border-radius:16px 16px 0 0;padding-bottom:20px">{HEAD(t("Live Analysis","ライブ分析"))}{RATE()}{SH(LP())}<div class=g>{pre()}</div></div><div style="position:absolute;left:{t(1000,900)}px;top:151px;width:5px;height:150px;background:linear-gradient({BL},{BL}88)"></div>{pop("right:24px;top:300px;width:"+t("560","540")+"px")}{ptr(1362,384)}{ptr(1362,427)}{ex}</div>'
    if k==5: return chartimg([1120,1240,980,1310,1405,1290,1085,1090.667],1500,300,False)
    if k==6: return it(False)
    if k==7: return tframe(t('Detailed Data','詳細データ'),det(False),610)
    if k==8: return viewer(False)
    if k==9: return tframe(t('Detailed Data','詳細データ'),det2(False),300)
    P=INFO(t('The payment history is aggregated based on the products purchased by the user.','決済履歴は、ユーザーが購入した商品を基に集計されます。'))
    if k==10: return tframe(t('Payment History','決済履歴'),pay(False),530,P)
    if k==11: return f'<div class=fr style="padding-top:6px">{lv(1)}<div class=p>{HEAD(t("VOD Analysis","VOD分析"))}{RATE()}<div class=g>{vod()}</div></div>{pop("right:44px;top:72px;width:"+t("540","520")+"px")}{ptr(1343,106)}</div>'
    if k==12: return chartimg([140,165,120,180,210,190,130,125],250,50,True)
    if k==13: return it(True)
    if k==14: return tframe(t('Detailed Data','詳細データ'),det(True),345)
    if k==15: return viewer(True)
    if k==16: return tframe(t('Detailed Data','詳細データ'),det2(True),345)
    if k==17: return tframe(t('Payment History','決済履歴'),pay(True),400,P)
def main(ks):
    global LG
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1520,'height':1200},device_scale_factor=2)
        for LG in('en','ja'):
            os.makedirs(f'/home/claude/w/out/live_dashboard/{LG}',exist_ok=True)
            for k in ks:
                pg.set_content(f'<!DOCTYPE html><html lang={LG}><style>{CSS}</style><div id=r>{im(k)}</div>');pg.wait_for_timeout(80)
                pg.locator('#r').screenshot(path=f'/home/claude/w/out/live_dashboard/{LG}/{k:02d}.png')
main([int(x) for x in sys.argv[1:]] or range(1,18))
