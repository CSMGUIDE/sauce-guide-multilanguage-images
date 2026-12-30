# live-analysis 페이지 이미지 18장. dashboard_images.py의 스타일·도우미를 그대로 불러와 사용
# 사용: python3 live_analysis_images.py [번호...]   예시 방송 = 대시보드 상세 표의 첫 줄(UV 7,410 · PV 8,818 · 39:06:30 · $5,200)
import os,sys,base64
HERE=os.path.dirname(os.path.abspath(__file__));W0='/home/claude/w/'
exec(open(HERE+'/dashboard_images.py').read().rsplit('\nmain(',1)[0])
IMG=lambda f:'data:image/png;base64,'+base64.b64encode(open(HERE+'/live-analysis/'+f,'rb').read()).decode()
O='#ff9933'
CSS2=CSS+'''
.o{border:4px solid #0019FF;border-radius:10px;padding:6px;margin:-10px;box-shadow:0 5px 12px rgba(0,25,255,.35);background:#fff;position:relative;display:inline-flex;gap:8px;align-items:center}
.co{position:absolute;background:#0019FF;color:#fff;font-weight:700;font-size:16px;border-radius:99px;padding:13px 22px;white-space:nowrap;z-index:8;line-height:1.2}
.co:after{content:"";position:absolute;border:9px solid transparent}
.co.l:after{left:-14px;top:50%;margin-top:-9px;border-right-color:#0019FF}.co.r:after{right:-14px;top:50%;margin-top:-9px;border-left-color:#0019FF}.co.d:after{bottom:-15px;left:50%;margin-left:-9px;border-top-color:#0019FF}
.ch{border:1px solid #cfd0d6;border-radius:99px;padding:8px 13px;font-weight:600;font-size:12.5px;white-space:nowrap;background:#fff;display:inline-block}.ch.on{background:#4478f0;border-color:#4478f0;color:#fff}
.k{background:#fafafa;border:1px solid #e3e3e9;border-radius:11px;padding:16px;position:relative;height:88px;white-space:nowrap}.k b{color:#555;font-size:13px}.k div{font-size:19px;font-weight:700;margin-top:7px}
.info b{line-height:1}.dl{width:26px;height:26px;border-radius:6px;background:#e2ecfe;display:inline-flex;align-items:center;justify-content:center}.k .dl{position:absolute;right:13px;top:12px;margin:0}
.bt{border:1px solid #cfd0d6;border-radius:6px;padding:8px 11px;font-weight:600;background:#fff;font-size:13px;white-space:nowrap;display:inline-flex;gap:5px;align-items:center}
.pl{border-radius:99px;border:1px solid #cfd0d6;color:#888;font-size:12px;font-weight:700;padding:4px 10px;white-space:nowrap}.pl.e{color:#e0312f;border-color:#f6a9a8;background:#fdeeee}
.T{border-collapse:collapse;table-layout:fixed}.T td,.T th{overflow:hidden;height:43px;padding:0 12px}.T .a{color:#4478f0;margin-left:5px;font-weight:700}
.M{background:#fff;border:1px solid #d6d6dc;border-radius:14px;position:relative;overflow:hidden}.M .hd{padding:20px 22px 14px}.M .bdy{background:#f0f0f1;padding:20px 16px}.M .bx{background:#fff;border-radius:12px}
.ck{width:16px;height:16px;border:1.5px solid #c4c4cb;border-radius:4px;display:inline-block;background:#fff;vertical-align:-3px}.ck.on{background:#2f74f5;border-color:#2f74f5;position:relative}.ck.on:after{content:"";position:absolute;left:4px;top:1px;width:4px;height:7px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.xl{display:inline-block;width:15px;height:14px;background:#1f8a4c;border-radius:2px;color:#fff;font:800 9px/14px Inter;text-align:center;margin-right:9px;vertical-align:-1px}
.z{position:absolute;border:3px solid #0019FF;border-radius:9px;z-index:5}.nm{position:absolute;z-index:6;width:24px;height:24px;border-radius:50%;background:#0019FF;color:#fff;font:700 13px/24px Inter;text-align:center}
.pg{display:flex;gap:6px;justify-content:center}.pg span{width:30px;height:30px;border:1px solid #e2e2e8;border-radius:5px;display:flex;align-items:center;justify-content:center;font-weight:600}.pg .on{background:#d5e6ff;color:#2f74f5;border-color:#d5e6ff}
'''
DLI=f'<span class=dl><svg width=16 height=16 viewBox="0 0 16 16" fill=none stroke="{B}" stroke-width=1.5><path d="M8 1.5v8.5M4.7 7 8 10.3 11.3 7M1.8 10.5v3.7h12.4v-3.7"/></svg></span>'
EXT='<svg width=13 height=13 viewBox="0 0 13 13" fill=none stroke=currentColor stroke-width=1.4><path d="M5 2H1.5v9.5H11V8M7.5 1.5h4v4M11.5 1.5 6 7"/></svg>'
CPY='<span style="border:1px solid #cfd0d6;border-radius:5px;width:26px;height:26px;display:inline-flex;align-items:center;justify-content:center;margin-left:8px;vertical-align:middle"><svg width=13 height=13 viewBox="0 0 13 13" fill=none stroke="#444" stroke-width=1.3><rect x=1 y=3 width=8 height=9 rx=1 /><path d="M4 3V1h8v9H9"/></svg></span>'
X=lambda s=17:f'<svg width={s} height={s} viewBox="0 0 17 17" stroke="#444" stroke-width=1.4><path d="M1 1 16 16M16 1 1 16"/></svg>'
# ---- 숫자 (분 단위 합계가 카드 값과 맞음)
U=[380,520,610,680,640,590,560,530,510,500,490,480,470,450]
P=[round(u*1.19) for u in U];P[-1]+=8818-sum(P)
S=[u*a for u,a in zip(U,[16,18,19,20,20,20,19,19,19,19,19,18,19,19])];S[-1]+=140790-sum(S)
assert sum(U)==7410
def part(sh):
    out=[]
    for i in range(14):
        r=[];
        for v in(U[i],P[i],S[i]):
            q=[round(v*x) for x in sh[:-1]];r.append(q+[v-sum(q)])
        out.append(r)
    return [[[out[i][m][g] for i in range(14)] for m in range(3)] for g in range(len(sh))]
REF=dict(zip(['shop.example.com','blog.example.com'],part([.6,.4])))
FC=dict(zip(['organic','summer_ad','sns_event'],part([.62,.25,.13])))
MIN=[f'00:{i:02d}' for i in range(14)]
# ---- 차트
def cum(v):
    r=[];s=0
    for x in v:s+=x;r.append(s)
    return r
def series(u,p,w,mx,rmx,acc=False,H0=300):
    if acc:u,p,w=cum(u),cum(p),cum(w);aw=[a/b for a,b in zip(w,u)]
    else:aw=[a/b for a,b in zip(w,u)]
    X0,X1,Y0=90,1252,48;Y1=Y0+H0;W_=(X1-X0)/14;s=''
    for i in range(6):
        y=Y1-H0*i/5;s+=f'<path d="M{X0} {y}H{X1}" stroke="{"#777" if i==0 else "#e6e6ec"}"/><text x={X0-10} y={y+4} text-anchor=end font-size=11.5 fill="#777">{int(mx*i/5):,}</text><text x={X1+10} y={y+4} font-size=11.5 fill="#777">{hms(rmx*i/5)}</text>'
    for i in range(15):s+=f'<path d="M{X0+W_*i} {Y0}V{Y1+4}" stroke="#e6e6ec"/>'
    for i in range(14):s+=f'<text x={X0+W_*(i+.5)} y={Y1+20} text-anchor=middle font-size=11.5 fill="#777">{MIN[i]}</text>'
    def ln(v,m,c):
        q=[(X0+W_*(i+.5),Y1-H0*x/m) for i,x in enumerate(v)];d=f'M{q[0][0]:.1f} {q[0][1]:.1f}'
        for a,b in zip(q,q[1:]):m_=(a[0]+b[0])/2;d+=f'C{m_:.1f} {a[1]:.1f} {m_:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}' if not acc else f'L{b[0]:.1f} {b[1]:.1f}'
        return f'<path d="{d}" fill=none stroke="{c}" stroke-width=2 />'
    if acc:s+=ln(u,mx,B)+ln(p,mx,'#f0763b')+ln(w,rmx,'#7cb93c')+ln(aw,rmx,'#444');C=[(0,B),(0,'#f0763b'),(0,'#7cb93c'),(0,'#444')]
    else:
        for i in range(14):
            x=X0+W_*i
            for k,(v,c) in enumerate([(u[i],'#6fa6fa'),(p[i],'#f39c4a')]):h=H0*v/mx;s+=f'<rect x={x+W_*(.13+.38*k):.1f} y={Y1-h:.1f} width={W_*.34:.1f} height={h:.1f} fill="{c}"/>'
        s+=ln(w,rmx,B)+ln(aw,rmx,'#f0763b');C=[(1,'#6fa6fa'),(1,'#f39c4a'),(0,B),(0,'#f0763b')]
    N=[UV(),PV(),t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間')]
    lg=''.join((f'<i style="width:13px;height:13px;border-radius:3px;background:{c}"></i>' if sq else f'<i style="width:12px;height:12px;border-radius:50%;border:2.5px solid {c}"></i>')+f'<span style="margin-right:12px">{nm}</span>' for (sq,c),nm in zip(C,N))
    return f'<div style="border:1px solid #cfd0dc;border-radius:16px;position:relative;margin-top:12px"><div style="position:absolute;left:0;right:0;top:14px;display:flex;justify-content:center;align-items:center;gap:6px;font-size:12px;color:#444">{lg}</div><span style="position:absolute;right:100px;top:18px;font-size:12px;color:#777">hh:mm:ss</span><svg width=1340 height={Y1+36} style="display:block">{s}</svg></div>'
T3=lambda:[t('General (By Time)','一般（時間別）'),t('By Referrer','リファラー別'),t('By Channel (FC)','チャンネル（FC）別')]
def tabs(i):return '<div class=tabs style="font-size:17px">'+''.join(f'<span {"class=on" if k==i else ""}>{x}</span>' for k,x in enumerate(T3()))+'</div>'
def bar(i,on,o1=False,o2=False,o3=False):
    sg='<span class=seg style="font-size:12px">'+''.join(f'<span {"class=on" if k==0 else ""}>{x}</span>' for k,x in enumerate([t('Views / Watch Time','再生数／視聴時間'),t('Click Event','クリックイベント'),t('Chat Participation','チャット参加'),t('Event Participation','イベント参加'),t('Payment Amount','決済金額')]))+'</span>'
    ty=[t('Time series 1 minute','時系列1分'),t('Time series accumulation','時系列累積')]+([] if i==0 else [t('Crossbar','横棒') if i==1 else t('Pie chart','円グラフ')])
    bs=[f'<span class="ch {"on" if k==on else ""}">{x}</span>' for k,x in enumerate(ty)]
    if o3:bs[on]=f'<span class=o>{bs[on]}</span>'
    b=''.join(bs)
    if o1:sg=f'<span class=o>{sg}<span class="co l" style="left:calc(100% + 24px)">{t("Select detailed data items","詳細データ項目を選択")}</span></span>'
    if o2:b=f'<span class=o>{b}'+(f'<span class="co d" style="bottom:calc(100% + 16px);right:{0 if i==0 else 40}px">{t("Select chart type","チャートの種類を選択")}</span>' if o2==1 else '')+'</span>'
    else:b=f'<span style="display:inline-flex;gap:8px;align-items:center">{b}</span>'
    return f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px;height:38px">{sg}{b}</div>'
def sel(v,lab):return f'<div style="display:flex;justify-content:flex-end;margin-top:20px;height:38px"><span class=o style="width:330px"><span class="co r" style="right:calc(100% + 24px)">{lab}</span><span class=in style="flex:1;height:36px">{v}<span style="color:#888;font-size:11px">⌃⌄</span></span></span></div>'
def wrap(H,body,top=18,m=64,r='16px 16px 0 0',ex=''):
    return f'<div class=fr style="height:{H/2-2*m:g}px;padding:{top}px 28px 0;margin-top:{m-64}px;margin-bottom:{m-64}px"><div class=p style="border-radius:{r};height:{"100%" if r[-1]=="0" else "auto"};padding:26px 24px">{body}</div>{ex}</div>'
H2=lambda s:f'<h2 style="font-size:19px;margin-bottom:12px">{s}</h2>'
def bars(title,d):
    mx=max(d.values());s=''
    for i in range(5):s+=f'<path d="M{36+140*i} 0V350" stroke="#dcdce3"/>'
    for i,(k,v) in enumerate(sorted(d.items(),key=lambda a:-a[1])):
        y=88+176*i;w=560*v/(5000 if mx<=5000 else 6000)
        s+=f'<text x=41 y={y-10} font-size=13 font-weight=500 fill="#555">{k}</text><rect x=36 y={y} width={w:.0f} height=20 fill="{[O,"#6fa6fa"][i]}"/><text x={28+w:.0f} y={y+14.5} text-anchor=end font-size=12 fill="#222">{v:,}</text>'
    return f'<div style="background:#fafafa;border:1px solid #cfd0dc;border-radius:12px;padding:18px 16px;height:470px"><b style="color:#555;font-size:14px">{title}</b><svg width=620 height=360 style="display:block;margin-top:46px">{s}</svg></div>'
def pie(title,its,w=424,h=380,R=92,fs=12.5,box=''):
    T=sum(v for _,v in its);cx,cy=w/2,h/2+8;s='';a=-math.pi/2;lg=''
    for i,(nm,v) in enumerate(its):
        p=v/T;b=a+2*math.pi*p;pt=lambda q,r:(cx+r*math.cos(q),cy+r*math.sin(q));(x1,y1),(x2,y2)=pt(a,R),pt(b,R);c=CO[i]
        s+=f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 {int(p>.5)} 1 {x2:.1f} {y2:.1f}Z" fill="{c}"/>'
        m=(a+b)/2;(x3,y3),(x4,y4)=pt(m,R),pt(m,R+18);d=1 if math.cos(m)>=0 else -1;pc=f'{p*100:.1f}'.replace('.0','')
        s+=f'<path d="M{x3:.1f} {y3:.1f}L{x4:.1f} {y4:.1f}h{8*d}" fill=none stroke="{c}"/>'
        two=f'<tspan x={x4+12*d:.1f}>{nm}: {v:,}</tspan><tspan x={x4+12*d:.1f} dy=15>({pc}%)</tspan>' if w<500 else f'{nm}: {v:,} ({pc}%)'
        s+=f'<text x={x4+12*d:.1f} y={y4-(3 if w<500 else -4):.1f} font-size={fs} fill="#444" text-anchor={"start" if d>0 else "end"}>{two}</text>'
        a=b;lg+=f'<span style="display:inline-flex;align-items:center;gap:6px"><i style="width:13px;height:13px;border-radius:3px;background:{c}"></i>{nm}</span>'
    s+=f'<circle cx={cx} cy={cy} r={R/2} fill="#fafafa"/><text x={cx} y={cy-5} text-anchor=middle font-weight=700 font-size=15>{TOT()}</text><text x={cx} y={cy+18} text-anchor=middle font-weight=700 font-size=15>{T:,}</text>'
    return f'<div style="background:#fafafa;border-radius:12px;padding:20px 0;{box}"><b style="padding-left:20px;color:#555;font-size:14px">{title}</b><svg width={w} height={h} style="display:block;margin:auto">{s}</svg><div style="display:flex;justify-content:center;gap:16px;font-size:13.5px">{lg}</div></div>'
# ---- 표
def table(heads,rows,wid,s=(),act=0,sortable=True):
    ar=lambda i:'' if not sortable or (sortable!=True and i not in sortable) else f'<span class=a>{"↑" if act==0 else "↓"}</span>' if i==act else AR
    h=''.join(f'<th class="{"s" if i in s else ""}" style="width:{wid[i]}px">{x}{ar(i)}</th>' for i,x in enumerate(heads))
    b=''.join(f'<tr class="{"tr" if k==0 else ""}">'+''.join(f'<td class="{"s" if i in s else ""}">{x}</td>' for i,x in enumerate(r))+'</tr>' for k,r in enumerate(rows))
    return f'<div style="overflow:hidden;position:relative"><table class=T style="width:{sum(wid)}px"><tr>{h}</tr>{b}</table></div>'
def spread(T,N,i):return (i+1)*T//N-i*T//N
CL=[41,20,14,6,9]
def dtab(first,groups,show,cnt):
    H=[first,t('Live Elapsed Time (minutes)','ライブ経過時間（分）'),UV(),PV(),t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間'),t('Product Clicks','商品クリック数'),t('Banner Clicks','バナークリック数'),t('Slot banner clicks','スロットバナークリック数'),t('Coupon Clicks','クーポンクリック数'),t('Broadcast Share Clicks','配信共有クリック数')]
    N=14*len(groups);R=[[f'<span style="font-weight:400">{TOT()} <span style="color:{B}">{N}</span></span>','-','7,410','8,818',hms(140790),'00:00:19']+CL]
    for i in range(cnt):
        g=groups[show];R.append([show,MIN[i],n(g[0][i]),n(g[1][i]),hms(g[2][i]),hms(g[2][i]/g[0][i])]+[spread(c,N,(i*5+3+k*4)%N) for k,c in enumerate(CL)])
    return table(H,R,t([165,225,180,162,125,180,142,160,155,130,190],[175,195,195,185,115,145,155,165,205,175,190]),(2,3,4,5))
HB=lambda title,info='',sz=17:f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px"><div><h3 style="font-size:{sz}px">{title}</h3>{INFO(info).replace("margin","x") if info else ""}{"<div style=height:0></div>"}</div>{DL()}</div>'
def scroll(l,w,top=8):return f'<div style="height:12px;position:relative;margin-top:{top}px"><div style="position:absolute;left:{l}px;width:{w}px;height:11px;border-radius:9px;background:#dadade"></div></div>'
VS=lambda top,h:f'<div style="position:absolute;right:26px;top:{top}px;width:11px;height:{h}px;background:#d6d6da;border-radius:5px"></div>'
# ---- 라이브 목록
def lst(rows,dlb=False,hi=False,hdr=False):
    w=lambda i,ph=True:f'<span class=in style="width:{i[1]}px;color:{"#aaa" if ph else "#222"}">{i[0]}{i[2]}</span>'
    b=t('Download','ダウンロード');ic=f'<svg width=17 height=17 viewBox="0 0 16 16" fill=none stroke="{B}" stroke-width=1.6><path d="M8 1.5v8.5M4.7 7 8 10.3 11.3 7M1.8 10.5v3.7h12.4v-3.7"/></svg>'
    d=f'<span class=o style="margin:-10px 0 -10px 8px"><span class=btn style="font-size:18px;padding:8px 13px;display:inline-flex;gap:6px;align-items:center">{ic}{b}</span></span>' if dlb else ''
    top=f'<div style="background:#fff;height:46px;margin:-22px -24px 26px;display:flex;justify-content:flex-end;align-items:center;gap:14px;padding:0 24px;font-size:13px"><b>test</b><span>{t("Master Admin","マスター管理者")} | <b>test user</b> ⌵</span><svg width=20 height=20 viewBox="0 0 20 20" fill=none stroke="#333" stroke-width=1.4><circle cx=10 cy=10 r=8.5 /><ellipse cx=10 cy=10 rx=4 ry=8.5 /><path d="M2 7h16M2 13h16"/></svg><span class=q style="width:19px;height:19px;border-color:#333;color:#333;font-size:12px;margin:0">?</span></div>' if hdr else ''
    seg=''.join(f'<span {"class=on" if i==1 else ""}>{x}</span>' for i,x in enumerate([t("Today","今日"),t("1 week ago","1週間前"),t("1 month ago","1か月前"),t("1 year ago","1年前"),t("All","全体")]))
    D=('2026-12-04','2026-12-11') if hdr else ('2026-12-23','2026-12-30')
    f=f'''<div class=p style="padding:6px 20px 12px"><div class=fl><b>{t("Manager","担当者")}</b><span class=in style="width:236px;color:#aaa">{t("All","全体")}<span style="font-size:11px">⌃⌄</span></span></div><div class=fl><b>{t("Live Period","ライブ期間")}</b><span class=in style="width:134px">{D[0]}{CAL}</span><span class=in style="width:134px;margin:0 8px">{D[1]}{CAL}</span><span class=seg>{seg}</span></div><div class=fl><b>{t("Title","タイトル")}</b><span class=in style="width:300px;color:#aaa;font-size:12.5px">{t("Please enter the broadcast title.","配信タイトルを入力してください。")}</span></div><div style="display:flex;justify-content:space-between;align-items:center;padding-top:12px;font-weight:600"><span style="padding-left:12px">☲ {t("Advanced Search","詳細検索")} ⌵</span><span style="display:flex;gap:16px;align-items:center">{t("Reset","リセット")}<span class=btn>{t("Search","検索")}</span></span></div></div>'''
    q=f'<div class=p style="padding:15px 20px;margin:16px 0;display:flex;align-items:center;gap:8px"><b style="width:132px;padding-left:4px">{t("Today&#39;s Live","本日のライブ")}</b>'+''.join(f'<span class=ch>{x}</span>' for x in [t('Scheduled to Start','開始予定'),t('Live On Air','ライブ配信中'),t('Live Ended','ライブ終了'),t('Warning','警告')])+'</div>'
    HD=[(t('Number','番号'),4),(t('Live Type','ライブタイプ'),t(12.2,10.6)),(t('Streaming mode','送出モード'),8.4),(t('Live Date','ライブ日'),9.6),(t('Thumbnail image','予告画像'),8),(t('Title','タイトル'),14),(t('Aspect Ratio','画面比率'),6.8),(t('Partner','パートナー'),5.4),(t('Number of Products','商品数'),10.4),(t('Live Status','ライブ状態')+Q,t(8.6,8)),('',t(12.6,14.2))]
    R=''
    for i,(no,ty,day,tm,im_,ti,st) in enumerate(rows):
        tt=f'<b style="font-size:13.5px">{ti}</b><br><span class=bt style="padding:4px 8px;font-size:12px;margin-top:6px">{EXT}{t("View Details","詳細を見る")}</span>'
        if hi and i==0:tt=f'<span class=hl style="display:inline-block;padding:13px 16px;margin:-10px -12px;position:relative">{tt}<img src="{PTR}" style="position:absolute;height:46px;left:136px;top:40px"></span>'
        c=[no,ty,f'<span class=pl style="color:#444;font-weight:600">{t("standard","標準")}</span>',day+'<br>'+tm,f'<img src="{IMG(im_)}" style="width:72px;height:72px;border-radius:4px;display:block;margin:auto">',tt,'9:16','test','4',f'<span style="color:#999">{st}</span>',f'<span class=bt style="padding:7px {t(7,6)}px;font-size:{t(12,11)}px">{t("Live Console","ライブコンソール")}</span> <span class=bt style="padding:7px {t(7,6)}px;font-size:{t(12,11)}px">{t("Prompter","プロンプター")}</span>']
        R+='<tr>'+''.join(f'<td style="text-align:{"left" if k==5 else "center"};height:86px;padding:0 4px;overflow:visible">{x}</td>' for k,x in enumerate(c))+'</tr>'
    g=f'<div class=p style="padding:18px 20px"><b style="font-size:15px;display:block;margin:2px 0 14px 2px">{t("All","全体")} {rows[0][0]}</b><table class=T style="width:100%"><tr>'+''.join(f'<th style="width:{w_}%;text-align:center;padding:0 2px;font-size:12.5px">{h}</th>' for h,w_ in HD)+f'</tr>{R}</table></div>'
    return top+f'<h1 style="margin:0 0 20px;display:flex;align-items:center"><span>{t("Analysis","分析")}<i>›</i>{t("Live","ライブ")}</span>{d}</h1>'+f+q+g
def rowd(no,d,h1,h2,im_,ti,st,test=False):
    x=datetime.date(2026,12,d);return(no,(t('General / Test','一般／テスト') if test else t('General / Main Broadcast','一般／本配信')),f'2026.12.{d:02d} ({W(x.weekday())})',f'{h1} ~ {h2}',im_,ti,st)
# ---- 다운로드 창
FN=['2026112818_Living week special','2026112813_Encore live','2026112712_Encore live','2026112618_Home appliance festa','2026112612_Fashion live']
def modal(w,sel_):
    al=t('All','全体');cnt=lambda v:f'<span style="background:#e2ecfe;color:#2f74f5;border-radius:5px;font-size:12px;font-weight:700;padding:2px 6px;margin-left:8px">{v}</span>'
    side=''.join(f'<div style="padding:10px 12px;border-radius:5px;font-weight:{700 if i==0 else 500};{"background:#eef4ff" if i==0 else "color:#555"}">{m}{cnt(c)}</div>' for i,(m,c) in enumerate([('202611',67),('202610',0),('202609',54)]))
    bg='background:#f1f6ff;' if sel_ else '';ck=f'<i class="ck {"on" if sel_ else ""}"></i>'
    row=''.join(f'<div style="display:flex;align-items:center;height:50px;border-top:1px solid #dfe4ee;{bg}padding:0 20px"><span style="width:38px">{ck}</span><span style="flex:1;white-space:nowrap"><i class=xl style="font-style:normal">X</i>{f}.xlsx</span><span style="width:150px;text-align:center;color:#888">-</span></div>' for f in FN)
    info=t('Live analysis files can be received starting at 8:00 AM the day after the broadcast.','ライブ分析ファイルは放送の翌日午前8時から受け取ることができます。')
    act=f'<span style="font-size:14px"><span style="color:{"#f04141" if sel_ else "#2f74f5"}">{20 if sel_ else 0}</span>/20</span><span class=bt style="font-size:12.5px;padding:7px 10px;{"" if sel_ else "color:#bbb"}">{t("View selected files","選択ファイルを見る")}</span>'
    if sel_:act+=f'<u style="font-size:12px;color:#555;white-space:nowrap">{t("Deselect all","全選択解除")}</u><span style="color:#f04141;font-size:12px;white-space:nowrap">{t("You have selected up to 20 items.","20個まで選択しました。")}</span>'
    fl=t('67 files','ファイル67個')
    return f'''<div class=M style="width:{w}px;height:714px"><div class=hd><div style="display:flex;justify-content:space-between"><h3>{t("Download Live Analysis","ライブ分析のダウンロード")}</h3>{X()}</div><div class=info style="margin:8px 0 0">{info.join(["<b>i</b>",""])}</div></div>
<div class=bdy style="height:572px"><div class=bx id=z1 style="padding:16px 18px;display:flex;align-items:center;gap:16px"><span class=in style="flex:1;color:#aaa;font-size:13px;height:34px">{t("Please enter a filename. (e.g., 202611)","ファイル名を入力してください。（例：202611）")}</span><b style="font-size:13px">{t("Reset","リセット")}</b><span class=btn>{t("Search","検索")}</span></div>
<div style="display:flex;gap:18px;margin-top:20px;align-items:flex-start"><div class=bx id=z2 style="width:168px;padding:20px 11px"><b style="padding:0 12px;display:block;margin-bottom:10px;font-size:14px">{al}</b>{side}</div>
<div class=bx style="flex:1;min-width:0;padding:16px 16px 0;height:446px"><span id=z3 style="display:inline-block;font-size:17px;font-weight:700">{al}<span style="font-weight:400;margin:0 10px">›</span>202611{cnt(fl)}</span><br><span id=z4 style="display:inline-flex;gap:9px;align-items:center;margin:10px 0 9px">{act}</span>
<div id=z5><div id=z6 style="position:relative;height:290px;overflow:hidden;padding-right:12px"><div style="display:flex;align-items:center;height:43px;background:#f8f8fa;padding:0 20px;font-weight:600"><span style="width:38px">{ck}</span><span style="flex:1;text-align:center">{t("File Name","ファイル名")}</span><span style="width:150px;text-align:center">{t("Download date","ダウンロード日")}</span></div>{row}<div style="position:absolute;right:1px;top:16px;width:7px;height:70px;border-radius:5px;background:#8b8b8f"></div></div>
<div class=pg style="padding:14px 0"><span>‹</span><span class=on>1</span><span>2</span><span>3</span><span>4</span><span>›</span></div></div></div></div></div>
<div style="display:flex;justify-content:flex-end;padding:15px 22px"><span id=z7 class=btn style="font-size:14px;padding:11px 15px;{"background:#2f74f5;color:#fff" if sel_ else "background:#e9e9ec;color:#b3b3b8;border-color:#e0e0e4"}">{t("Download","ダウンロード")}</span></div></div>'''
JS='''L=>{const r=document.getElementById('r'),o=r.getBoundingClientRect();for(const [id,num,p,sd] of L){const b=document.getElementById(id).getBoundingClientRect();const d=document.createElement('div');d.className='z';d.style.cssText=`left:${b.left-o.left-p}px;top:${b.top-o.top-p}px;width:${b.width+2*p}px;height:${b.height+2*p}px`;r.appendChild(d);if(num){const m=document.createElement('div');m.className='nm';m.textContent=num;m.style.cssText=`left:${b.left-o.left-p-(sd?30:12)}px;top:${b.top-o.top-p+(sd==2?14:sd?b.height/2+p-12:-12)}px`;r.appendChild(m)}}}'''
def im(k):
    if k==1:return f'<div class=fr style="height:594px;padding:18px 28px 0"><div style="zoom:.92">'+lst([rowd(2,23,'08:00','08:20','city.png',TI[0],t('Live On Air','ライブ配信中')),rowd(1,23,'08:20','08:40','b1.png',TI[1],t('Scheduled to Start','開始予定'))],hi=True)+'</div></div>'
    if k==2:
        L=lambda a,v:f'<div style="margin:6px 0;font-size:15px;color:#555">{a} : <span style="color:#222">{v}</span>{CPY}</div>'
        w=W(datetime.date(2026,12,23).weekday());g=lambda a,v:f'<b>{a}</b> <span style="color:#666;margin-right:16px">{v}</span>'
        a=f'<div class=p style="padding:24px"><div style="display:flex;justify-content:space-between;align-items:flex-start"><div><span style="font-size:16px;color:#666">test</span><div style="display:flex;align-items:center;gap:8px;margin:5px 0 9px"><span style="font-size:25px;font-weight:700;margin-right:4px">{TI[0]}</span><span class=pl>{t("General / Main Broadcast","一般／本配信")}</span><span class="pl e">{t("Live Ended","ライブ終了")}</span></div><div style="font-size:13px">{g(t("Actual Live Time","実際のライブ時間"),f"2026.12.23 ({w}) 08:00 ~ 08:14")}{g(t("Scheduled Live Time","ライブ予定時間"),f"2026.12.23 ({w}) 08:00 ~ 08:20")}{g(t("Current Time","現在時刻"),"18:34:12")}</div></div><span class=bt style="font-size:15px;padding:11px 13px">{t("VOD Analysis","VOD分析")}</span></div></div>'
        bt=lambda x,c='',e=True:f'<span class=bt style="font-size:15px;padding:11px 12px;{c}">{EXT if e else ""}{x}</span>'
        b=f'<div class=p style="padding:24px;margin-top:22px"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px"><h2 style="font-size:21px">{t("Streaming Info","配信情報")}</h2><span style="display:flex;gap:9px">{bt(t("Live Console","ライブコンソール"),f"color:{B};border-color:{B}")}{bt(t("Prompter","プロンプター"))}{bt(t("Live Information","ライブ情報"),"",False)}</span></div>'+L(t('Live ID','ライブID'),'test-7ec0a37006734abd98171cfbef8cb803')+L(t('Live URL','ライブURL'),'https://example.com/live/abcd123')+L(t('Stream URL','ストリームURL'),'rtmp://203.0.113.10:1935/sn-example-stream-id')+L(t('Stream Key','ストリームキー'),'sk-example-stream-key')+L(t('Channel ID','チャンネルID'),'1234567')+'</div>'
        return f'<div class=fr style="height:594px;padding:38px 36px 0"><h1 style="font-size:27px;margin-bottom:26px">{t("Analysis","分析")}<i>›</i>{t("Live","ライブ")}<i>›</i>{t("Details","詳細")}</h1>{a}{b}</div>'
    if k==3:
        c=lambda h,v,d=0:f'<div class=k><b style="{"letter-spacing:-.5px;font-size:11.3px" if len(h)>30 and LG=="en" else ""}">{h}{Q}</b><div>{v}</div>{DLI if d else ""}</div>'
        A=[(UV(),'8,240'),(PV(),'9,680'),(t('Receive notification click count','通知を受信するクリック数'),36,1),(t('Number of notification registrations','通知登録数'),22,1),(t('Product Clicks','商品クリック数'),39,1),(t('Broadcast Share Clicks','配信共有クリック数'),8,1)]
        Z=[(t('Watch Time (VH)','視聴時間（VH）'),dur(140790)),(t('Average Watch Time (VH)','平均視聴時間（VH）'),t('19s','19秒')),(UV(),'7,410'),(PV(),'8,818'),(t('Payment Amount','決済金額'),money(5200)),(t('Product Clicks','商品クリック数'),41,1),(t('Number of Chat Messages','チャット数'),38,1),(t('Number of Likes','いいね数'),42),(t('Banner Clicks','バナークリック数'),20),(t('Slot banner clicks','スロットバナークリック数'),14),(t('Broadcast Share Clicks','配信共有クリック数'),9,1),(t('Coupon Clicks','クーポンクリック数'),6),(t('Event Participation','イベント参加'),5,1),(t('Reward Participation','リワード参加'),3,1)]
        g=lambda L:'<div class=g>'+''.join(c(*x) for x in L)+'</div>'
        return wrap(1656,f'<h2 style="margin-bottom:16px">{t("Live Analysis","ライブ分析")}</h2>'+SH(t('Live Preview','ライブ予告')+Q)+g(A)+'<div style="height:34px"></div>'+SH(t('Live','ライブ'))+g(Z)+'<style>.k{height:102px;padding-top:20px}.g{gap:15px 13px}</style>',top=14,m=24,r='16px')
    LC=lambda i,on,**o:H2(t('Live Chart','ライブチャート'))+tabs(i)+bar(i,on,**o)
    if k==4:return wrap(1484,LC(0,0)+series(U,P,S,1000,5*3600),top=16)
    if k==5:
        cl=[t('Product Clicks','商品クリック数'),t('Banner Clicks','バナークリック数'),t('Slot banner clicks','スロットバナークリック数'),t('Coupon Clicks','クーポンクリック数'),t('Broadcast Share Clicks','配信共有クリック数')]
        R=[('#dcf8cb',t('Views / Watch Time','再生数／視聴時間'),[[UV(),PV(),t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間'),'']]),('#fff0a3',t('Click Event','クリックイベント'),[cl]),('#f9dfd2',t('Chat Participation','チャット参加'),[[t('Number of Chat Messages','チャット数'),t('Number of Likes','いいね数'),'','','']]),('#bdf5de',t('Event Participation','イベント参加'),[[t('Event Participation','イベント参加'),t('Reward Participation','リワード参加'),'','','']]),('#bccfe9',t('Payment Amount','決済金額'),[[t('Number of Orders','注文件数'),t('Product Quantity','商品数量'),t('Payment Amount','決済金額'),'','']])]
        return items(R)
    if k==6:return wrap(1484,LC(0,1,o1=True,o2=1)+series(U,P,S,10000,50*3600,acc=True),top=16)
    if k==7:g=REF['shop.example.com'];return wrap(1544,LC(1,0,o1=True,o2=1)+sel('shop.example.com',t('Select referrer','リファラーを選択'))+series(*g,500,3*3600-1800,H0=270),top=16)
    if k==8:return wrap(1644,LC(1,2,o3=True)+'<div style="display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:14px">'+bars(UV(),{a:sum(b[0]) for a,b in REF.items()})+bars(PV(),{a:sum(b[1]) for a,b in REF.items()})+'</div>',top=16)
    DT=lambda:t('Detailed Data','詳細データ')
    if k==9:g=FC['organic'];return wrap(1972,LC(2,0,o1=True,o2=1)+sel('organic',t('Select channel (FC)','チャンネル（FC）を選択'))+series(*g,600,3*3600-1800,H0=270)+'<div style="height:20px"></div>'+HB(DT())+dtab(t('Channel (FC)','チャンネル（FC）'),FC,'organic',4)+VS(778,60),top=16)
    if k==10:
        bx='border:1px solid #cfd0dc;height:462px';q=lambda m:sorted([(a,sum(b[m])) for a,b in FC.items()],key=lambda a:-a[1])
        return wrap(1624,LC(2,2,o2=2)+'<div style="display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:20px">'+pie(UV(),q(0),640,356,122,13,bx)+pie(PV(),q(1),640,356,122,13,bx)+'</div>',top=16)
    if k==11:return wrap(1520,HB(DT(),t('For direct traffic, data from short URLs is included.','Direct流入には、ショートURLからのデータも含まれます。'))+dtab(t('Referrer','リファラー（Referrer）'),REF,'blog.example.com',10)+scroll(190,660,6)+VS(170,150)+'<style>.T td,.T th{height:40px;padding-top:0;padding-bottom:0}</style>',top=0,r='0 0 16px 16px')
    mem=2964;gen=[(t('Female','女性'),1778),(t('Male','男性'),889),(t('Others','その他'),297)];age=[(t('30s','30代'),1186),(t('40s','40代'),889),(t('20s','20代'),741),(t('Teens','10代'),148)];os_=[('Android',3335),('iOS',2593),('Windows',889),('MacOS',593)]
    assert sum(v for _,v in gen)==sum(v for _,v in age)==mem and sum(v for _,v in os_)==7410
    if k==12:
        c=lambda h,v,d='':f'<div class=k style="height:94px"><b>{h}</b><div>{v:,}</div>{d}</div>'
        d=f'<span class=o style="position:absolute;right:16px;top:8px;padding:9px;margin:0">{DLI.replace("class=dl","class=dl style=position:static;width:32px;height:32px")}</span>'
        return wrap(1656,H2(t('Viewer Analysis','視聴者分析'))+f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:18px">{c(UV(),7410)}{c(t("Member","会員"),mem,d)}{c(t("Non-member","非会員"),7410-mem)}</div>{tabs(0)}<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:14px">{pie(t("OS Usage Ratio (Unique Viewers)","OS利用比率（ユニーク視聴者）"),os_,h=340)}{pie(t("Gender Ratio (Members)","性別比率（会員）"),gen,h=340)}{pie(t("Age Group Ratio (Members)","年齢層比率（会員）"),age,h=340)}</div>',top=16)
    if k==13:
        H=[t('General','一般'),'Android','iOS','Mac OS','Windows','Etc',t('Male','男性'),t('Female','女性'),t('Others (Gender-neutral)','その他（性別問わず）'),t('Others (Non-members)','その他（非会員）'),t('Teens','10代'),t('20s','20代')]
        R=[[f'<span style="font-weight:400">{TOT()} -</span>','3,335','2,593','593','889','0','889','1,778','297','4,446','148','741']]
        return wrap(624,HB(DT())+table(H,R,[128,98,98,98,98,82,96,100,192,178,86,86],(1,2,3,4,5,10,11),sortable=False)+scroll(128,790,2),top=0,r='0 0 16px 16px').replace('padding:26px 24px','padding:14px 24px 16px')
    if k==14:
        H=['',t('Product Name','商品名'),t('Product Code','商品コード'),t('Price','価格'),t('Discounted Price','割引販売価格'),t('Product Clicks','商品クリック数'),t('Product Click-Through Rate','商品クリック率')]
        im_=lambda f:f'<img src="{IMG(f)}" style="width:86px;height:86px;border-radius:7px;border:1px solid #ccc;display:block;margin:9px 0">'
        R=[[f'<span style="font-weight:400">{TOT()} <span style="color:{B}">2</span></span>','-','-','-','-','41','-'],[im_('table.png'),'item 1','12345ABCDDS',money(45),money(32),'23','56.1%'],[im_('chair.png'),'item 2','67890EFGHIJ',money(28),'-','18','43.9%']]
        return wrap(1276,HB(t('Product Details','商品別詳細'),t('Based on products featured in the live broadcast.','ライブ配信で紹介された商品を基準に集計されます。'),21)+table(H,R,[122,398,185,130,175,165,215],act=5,sortable=(2,5,6)).replace('class=T','class=T id=pt'),top=22,r='16px')
    if k==15:return f'<div style="background:#ebecf0;width:1673px;height:711px;padding:22px 24px;overflow:hidden;border:1px solid #d6d6dc;border-radius:12px">'+lst([rowd(6,10,'14:30','15:30','b1.png','Live 1',t('Live Ended','ライブ終了')),rowd(5,9,'16:17','17:17','b2.png','Live 2',t('Live Canceled','ライブキャンセル'),True)],dlb=True,hdr=True)+'</div>'
    if k==16:return modal(843,True)
    if k==17:
        i_=lambda a:f'<div class=in style="height:44px;border-radius:7px;color:#999;font-size:{t(12.5,13)}px;margin:9px 0 16px;white-space:nowrap;display:block;line-height:42px;overflow:hidden;text-overflow:ellipsis">{a}</div>'
        pw=f'''<div style="position:absolute;inset:0;background:rgba(0,0,0,.36);border-radius:14px;z-index:3"></div><div style="position:absolute;left:{t(164,164)}px;top:{t(108,118)}px;width:520px;background:#fff;border-radius:14px;z-index:4;padding:26px"><div style="display:flex;justify-content:space-between;align-items:center"><h3 style="font-size:{t(16.5,17)}px">{t("Download files containing personal information","個人情報を含むファイルをダウンロード")}</h3>{X()}</div><div style="background:#fdeeee;color:#f04141;border-radius:6px;padding:12px 15px;margin:18px 0 12px;font-size:13px;line-height:1.5">🚨 {t("Please keep downloaded files safe and manage or delete them appropriately when necessary.","ダウンロードしたファイルは安全に保管し、必要に応じて適切に管理または削除してください。")}</div><div style="font-size:12.5px;line-height:1.55;color:#444;margin-bottom:20px">{t("To keep your personal information safe, you can only download it after setting a password for the file. Please set a password to use when opening the downloaded Excel file.","個人情報を安全に保管するために、ファイルにパスワードを設定した後にのみダウンロードできます。ダウンロードしたExcelファイルを開くときに使用するパスワードを設定してください。")}</div><div id=z1b><b>{t("Password","パスワード")}</b>{i_(t("Please enter 8 to 20 characters including English letters, numbers, and special characters.","英文、数字、特殊文字を含む8～20文字を入力してください。"))}<b>{t("Confirm Password","パスワード確認")}</b>{i_(t("Please re-enter your password.","パスワードを再入力してください。")).replace("0 16px","0 0")}</div><div style="background:#f1f1f2;border-radius:6px;padding:13px 15px;margin:18px 0 20px;font-size:12px;line-height:1.6;color:#444"><b>{t("Password Setting Rules","パスワード設定ルール")}</b><br>- {t("Please set it to between 8 and 20 characters, including English letters, numbers, and special characters.","英文、数字、特殊文字をすべて含めて8～20文字の間に設定してください。")}<br>- {t("Spaces, Korean characters, consecutive or repeated numbers are not allowed.","空白、ハングル、連続または繰り返しの数字は使用できません。")}</div><div style="display:flex;justify-content:flex-end;gap:16px"><span class=bt style="padding:11px 14px">{t("Close","閉じる")}</span><span id=z2b class=btn style="padding:11px 15px;background:#e9e9ec;color:#b3b3b8;border-color:#e0e0e4">{t("Download","ダウンロード")}</span></div></div>'''
        return modal(846,True).replace('height:714px','height:724px').replace('id=z','id=y')+pw
    if k==18:return modal(842,False)
BOX={16:[('z6',0,2,0),('z7',0,5,0)],17:[('z1b',0,9,0),('z2b',0,5,0)],18:[('z1',1,3,0),('z2',2,3,0),('z3',3,5,1),('z4',4,4,1),('z5',5,2,2),('z7',6,5,0)]}
ST_={5:'padding:64px 40px',15:'width:1673px;padding:0',16:'width:843px;height:716px;padding:0',17:'width:846px;height:726px;padding:0;overflow:hidden',18:'width:882px;height:762px;padding:24px 20px'}
def run(ks):
    global LG
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1700,'height':1200},device_scale_factor=2)
        for LG in('en','ja'):
            d=W0+f'out/live-analysis/{LG}';os.makedirs(d,exist_ok=True)
            for k in ks:
                globals()['LG']=LG
                pg.set_content(f'<!DOCTYPE html><html lang={LG}><style>{CSS2}</style><div id=r style="{ST_.get(k,"")}">{im(k)}</div>');pg.wait_for_timeout(120)
                if k in BOX:pg.evaluate(JS,BOX[k])
                pg.locator('#r').screenshot(path=f'{d}/{k:02d}.png')
run([int(x) for x in sys.argv[1:]] or range(1,19))
