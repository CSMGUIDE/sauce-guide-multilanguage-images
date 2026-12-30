# vod-analysis 9장 + live-analysis-intro 1장(움직이는 PNG). live_analysis_images.py의 도우미를 그대로 불러와 사용
# 사용: python3 vod_analysis_images.py [번호...|intro]   예시 VOD = 대시보드 VOD 상세 표의 첫 줄(UV 162 · PV 178 · 22:57:00 · $1,050)
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(HERE+'/live_analysis_images.py').read().rsplit('\nrun(',1)[0])
VU=[38,30,24,20,16,13,11,10];VP=[42,33,26,22,18,14,12,11]
VS_=[u*a for u,a in zip(VU,[520,515,510,505,505,500,500,500])];VS_[0]+=162*510-sum(VS_)
CK=dict(p=[11,8,6,5,4,4,3,2],b=[4,3,3,2,1,1,1,1],s=[2,1,1,0,1,0,0,0],l=[8,6,5,3,3,2,2,2],q=[9,7,5,4,3,3,2,2])
assert (sum(VU),sum(VP),sum(VS_))==(162,178,82620) and [sum(CK[k]) for k in 'pbslq']==[43,16,5,31,35]
def chart2(lab,u,p,w,mx,rmx,H0,wd=1340,vis=(1,1,1,1),tip=None,left=True):
    aw=[a/b for a,b in zip(w,u)];N_=len(lab);X0,X1,Y0=80,wd-92,48;Y1=Y0+H0;W_=(X1-X0)/N_;s='';cx=lambda i:X0+W_*(i+.5)
    for i in range(6):
        y=Y1-H0*i/5;s+=f'<path d="M{X0} {y}H{X1}" stroke="{"#777" if i==0 else "#e6e6ec"}"/><text x={X1+10} y={y+4} font-size=11.5 fill="#777">{hms(rmx*i/5)}</text>'
        if vis[0] or vis[1]:s+=f'<text x={X0-10} y={y+4} text-anchor=end font-size=11.5 fill="#777">{int(mx*i/5):,}</text>'
    for i in range(N_+1):s+=f'<path d="M{X0+W_*i} {Y0}V{Y1+4}" stroke="#e6e6ec"/>'
    for i in range(N_):s+=f'<text x={cx(i)} y={Y1+20} text-anchor=middle font-size=11.5 fill="#777">{lab[i]}</text>'
    on=[k for k in(0,1) if vis[k]]
    for j,k in enumerate(on):
        for i in range(N_):
            h=H0*(u,p)[k][i]/mx;b=.38 if len(on)==2 else .6;s+=f'<rect x={X0+W_*(i+(.13+.38*j if len(on)==2 else .2)):.1f} y={Y1-h:.1f} width={W_*(b-.04):.1f} height={h:.1f} fill="{["#6fa6fa","#f39c4a"][k]}"/>'
    def ln(v,c):
        q=[(cx(i),Y1-H0*x/rmx) for i,x in enumerate(v)];d=f'M{q[0][0]:.1f} {q[0][1]:.1f}'
        for a,b in zip(q,q[1:]):m_=(a[0]+b[0])/2;d+=f'C{m_:.1f} {a[1]:.1f} {m_:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}'
        return f'<path d="{d}" fill=none stroke="{c}" stroke-width=2 />'
    if vis[2]:s+=ln(w,B)
    if vis[3]:s+=ln(aw,'#f0763b')
    T_=''
    NM=[UV(),PV(),t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間')]
    if tip:
        i,mx_,my_=tip;s+=f'<path d="M{cx(i)} {Y0}V{Y1}" stroke="#aaa" stroke-dasharray="4 4"/><path d="M{X0} {my_}H{X1}" stroke="#aaa" stroke-dasharray="4 4"/><rect x={cx(i)-24} y={Y1+4} width=48 height=21 rx=3 fill="#6b6d78"/><text x={cx(i)} y={Y1+19} text-anchor=middle font-size=11.5 fill="#fff">{lab[i]}</text>'
        for v,c,o in((w,B,vis[2]),(aw,'#f0763b',vis[3])):
            if o:s+=f'<circle cx={cx(i)} cy={Y1-H0*v[i]/rmx} r=4 fill="#fff" stroke="{c}" stroke-width=2 />'
        rows=''.join(f'<div style="border-left:4px solid {c};padding-left:7px;margin:3px 0"><b>{hms(v[i])}</b> <span style="color:#666">{nm}</span></div>' for v,c,o,nm in((w,B,vis[2],NM[2]),(aw,'#f0763b',vis[3],NM[3])) if o)
        T_=f'<div style="position:absolute;left:{mx_+22}px;top:{my_+10}px;background:#fff;border-radius:7px;box-shadow:0 2px 12px rgba(0,0,0,.25);padding:8px 12px;font-size:12.5px;white-space:nowrap">{rows}</div>'
    C=[(1,'#6fa6fa'),(1,'#f39c4a'),(0,B),(0,'#f0763b')];lg=''
    for k,((sq,c),nm) in enumerate(zip(C,NM)):
        cc=c if vis[k] else '#ccc'
        lg+=f'<span id=lg{k} style="display:inline-flex;gap:6px;align-items:center;margin:0 6px;color:{"#444" if vis[k] else "#ccc"}">'+(f'<i style="width:13px;height:13px;border-radius:3px;background:{cc}"></i>' if sq else f'<i style="width:12px;height:12px;border-radius:50%;border:2.5px solid {cc}"></i>')+nm+'</span>'
    return f'<div id=box style="border:1px solid #cfd0dc;border-radius:16px;position:relative;margin-top:12px"><div style="position:absolute;left:0;right:0;top:14px;display:flex;justify-content:center;font-size:12px">{lg}</div><span style="position:absolute;right:92px;top:18px;font-size:12px;color:#777">hh:mm:ss</span><svg width={wd} height={Y1+36} style="display:block">{s}</svg>{T_}</div>'
G3=lambda i=0:'<div class=tabs style="font-size:17px">'+''.join(f'<span {"class=on" if k==i else ""}>{x}</span>' for k,x in enumerate([t('General','一般'),t('By Referrer','リファラー別'),t('By Channel (FC)','チャンネル（FC）別')]))+'</div>'
def vim(k):
    pay_=t('Payment Amount','決済金額');lk=t('Number of Likes','いいね数');pc,bc,sc=t('Product Clicks','商品クリック数'),t('Banner Clicks','バナークリック数'),t('Broadcast Share Clicks','配信共有クリック数')
    wt,at=t('Watch Time','視聴時間'),t('Average Watch Time','平均視聴時間');vw=t('Views / Watch Time','再生数／視聴時間')
    if k==1:
        seg=lambda L,i:'<span class=seg>'+''.join(f'<span {"class=on" if j==i else ""}>{x}</span>' for j,x in enumerate(L))+'</span>'
        f=f'''<div class=p style="padding:6px 20px 12px"><div class=fl><b>{t("Manager","担当者")}</b><span class=in style="width:236px;color:#aaa">{t("All","全体")}<span style="font-size:11px">⌃⌄</span></span></div><div class=fl><b>{t("Registration date","登録日")}</b><span class=in style="width:134px">2026-12-23{CAL}</span><span class=in style="width:134px;margin:0 8px">2026-12-30{CAL}</span>{seg([t("Today","今日"),t("1 week ago","1週間前"),t("1 month ago","1か月前"),t("1 year ago","1年前"),t("All","全体")],1)}</div><div class=fl><b>{t("VOD type","VODタイプ")}</b>{seg([t("All","全体"),t("Upload","アップロード"),t("Replay","見逃し配信")],0)}<b style="margin-left:{t(330,300)}px;width:90px">{t("Title","タイトル")}</b><span class=in style="width:300px;color:#aaa;font-size:12.5px">{t("Please enter the broadcast title.","配信タイトルを入力してください。")}</span></div><div style="display:flex;gap:16px;justify-content:flex-end;align-items:center;padding-top:12px;font-weight:600">{t("Reset","リセット")}<span class=btn>{t("Search","検索")}</span></div></div>'''
        H=[('<i class=ck></i>',4),(t('Number','番号'),5.5),(t('Type','タイプ'),7),(t('Live Preview Image','ライブ予告画像'),11),(t('Title','タイトル'),15),(t('Screen Ratio','画面比率'),7.5),(t('Partner','パートナー'),7),(t('Public start','公開開始'),13),(t('Public End','公開終了'),7),(t('Last modified date','最終修正日時'),13),(t('Views','閲覧数'),5),(t('Click Count','クリック数'),5+t(1,1))]
        R=''
        for i,(no,ti,im_,h_,v,c) in enumerate([(60,TI[0],'b1.png','18:30',178,43),(59,TI[1],'b2.png','15:09',163,38)]):
            d=f'2026.12.23 ({W(2)}) {h_}';ck='<i class=ck></i>'
            if i==0:ck=f'<span style="position:relative;display:inline-block"><span style="display:inline-flex;width:38px;height:38px;border-radius:10px;border:4px solid #0019FF;background:#4478f0;align-items:center;justify-content:center;box-shadow:0 5px 12px rgba(0,25,255,.4);margin:0 -8px"><svg width=20 height=16 viewBox="0 0 20 16" fill=none stroke="#fff" stroke-width=3><path d="M2 8l6 6L18 2"/></svg></span><img src="{PTR}" style="position:absolute;height:46px;left:4px;top:20px"></span>'
            tt=f'<b style="font-size:13.5px">{ti}</b><br><span class=bt style="padding:4px 8px;font-size:12px;margin-top:6px">{EXT}{t("View Details","詳細を見る")}</span>'
            R+='<tr>'+''.join(f'<td style="text-align:{"left" if j==4 else "center"};height:88px;padding:0 4px;overflow:visible">{x}</td>' for j,x in enumerate([ck,no,t('Replay','見逃し配信'),f'<img src="{IMG(im_)}" style="width:72px;height:72px;border-radius:4px;display:block;margin:auto">',tt,'9:16','test',d,'-',d,v,c]))+'</tr>'
        bs=f'<span class=o style="margin:-10px -6px">'+''.join(f'<span class=bt>{x}</span>' for x in[t('Public','公開'),t('Private','非公開'),t('VOD Download','VODダウンロード')])+'</span>'
        g=f'<div class=p style="padding:18px 20px;margin-top:16px"><div style="display:flex;justify-content:space-between;align-items:center;margin:0 0 18px 2px"><b style="font-size:15px">{t("All","全体")} 60</b>{bs}</div><table class=T style="width:100%"><tr>'+''.join(f'<th style="width:{w_}%;text-align:center;padding:0 2px;font-size:12.5px">{h}</th>' for h,w_ in H)+f'</tr>{R}</table></div>'
        return f'<div class=fr style="height:502px;padding:20px 28px 0"><div style="zoom:.89"><h1 style="margin:0 0 20px;display:flex;justify-content:space-between;align-items:center"><span>{t("Analysis","分析")}<i>›</i>VOD</span><span class=o style="margin:-10px 0"><span class=bt style="font-size:14px">{t("Data Download","データダウンロード")}</span></span></h1>{f}{g}</div></div>'
    if k==2:
        w=W(2);bt=lambda x,c='':f'<span class=bt style="font-size:15px;padding:11px 13px;{c}">{x}</span>'
        a=f'<div class=p style="padding:24px"><div style="display:flex;justify-content:space-between;align-items:flex-start"><div><span style="font-size:16px;color:#666">test</span><div style="display:flex;align-items:center;gap:12px;margin:5px 0 9px"><span style="font-size:25px;font-weight:700">{TI[0]}</span><span class=pl>{t("General / Main Broadcast","一般／本配信")}</span></div><div style="font-size:13px"><b>{t("Live Date","ライブ日")}</b> <span style="color:#666">2026.12.23 ({w}) 08:00 ~ 08:14</span></div></div><span class=o>{bt(t("Live Analysis","ライブ分析"))}{bt(t("Watch VOD","VODを見る"))}{bt(t("Private","非公開"),"color:#e0312f;border-color:#e0312f")}</span></div></div>'
        b=f'<div class=p style="padding:22px 24px;margin-top:20px;display:flex;align-items:center;gap:10px"><b style="width:118px;font-size:15px">{t("Query Period","照会期間")}</b><span class=in style="width:270px;height:40px">2026-12-23{CAL}</span><span class=in style="width:270px;height:40px">2026-12-30{CAL}</span><span class=seg style="font-size:14px"><span>{t("Today","今日")}</span><span class=on>{t("Direct input","直接入力")}</span></span><span class=btn style="width:42px;height:40px;padding:0;display:inline-flex;align-items:center;justify-content:center"><svg width=17 height=17 viewBox="0 0 17 17" fill=none stroke="{B}" stroke-width=1.7><circle cx=7 cy=7 r=5.3 /><path d="M11 11l5 5"/></svg></span></div>'
        return f'<div class=fr style="height:384px;padding:34px 36px 0"><h1 style="font-size:27px;margin-bottom:24px">{t("Analysis","分析")}<i>›</i>VOD<i>›</i>{t("Details","詳細")}</h1>{a}{b}</div>'
    if k==3:
        c=lambda h,v,d=0:f'<div class=k><b>{h}{Q}</b><div>{v}</div>{DLI if d else ""}</div>'
        return wrap(892,f'<h2 style="margin-bottom:16px;font-size:20px">{t("VOD Analysis","VOD分析")}</h2><div class=g>'+c(t('Watch Time (VH)','視聴時間（VH）'),dur(82620))+c(t('Average Watch Time (VH)','平均視聴時間（VH）'),t('8m 30s','8分30秒'))+c(UV(),162)+c(PV(),178)+c(pay_,money(1050))+c(pc,43,1)+c(lk,31)+c(bc,16)+c(sc,5,1)+'</div>',top=14,r='16px')
    if k==4:
        sg='<span class=seg style="font-size:12px;margin-top:14px">'+''.join(f'<span {"class=on" if j==0 else ""}>{x}</span>' for j,x in enumerate([vw,t('Click Event','クリックイベント'),lk,pay_]))+'</span>'
        return wrap(1196,H2(t('VOD Chart','VODチャート'))+G3()+sg+chart2(DAYS,VU,VP,VS_,50,6*3600+2400,186),top=12)
    if k==5:
        s=items([('#dcf8cb',vw,[[UV(),PV(),wt,at]]),('#fff0a3',t('Click Event','クリックイベント'),[[pc,bc,sc,'']]),('#bdf5de',lk,[[lk,'','','']]),('#bccfe9',pay_,[[t('Number of Orders','注文件数'),t('Product Quantity','商品数量'),pay_,'']])])
        a=s.index('<div style="background:#e2e0df');b=s.index('<div style="background:#dcf8cb');return s[:a]+s[b:]
    if k==6:
        H=[t('Publication date','公開日'),UV(),PV(),wt,at,pc,bc,sc,lk,t('Product Quantity','商品数量')]
        R=[[f'<span style="font-weight:400">{TOT()} <span style="color:{B}">8</span></span>','162','178','22:57:00','00:08:30',43,16,5,31,35]]
        for i in (7,6,5,4):R.append([f'2026-12-{23+i} ({W((2+i)%7)}) 00:00:00',VU[i],VP[i],hms(VS_[i]),hms(VS_[i]/VU[i])]+[CK[c][i] for c in 'pbslq'])
        tb=table(H,R,t([222,182,160,124,180,138,138,190,150,150],[222,190,180,115,145,150,165,180,115,130]),(1,2,3,4,8)).replace('↑','↓')
        return wrap(800,HB(t('Detailed Data','詳細データ'))+tb,top=0,r='0 0 0 0').replace('border-radius:0 0 0 0;height:100%','border-radius:0;height:100%')
    mem=65;os_=[('Android',73),('iOS',57),('Windows',19),('MacOS',13)];gen=[(t('Female','女性'),39),(t('Male','男性'),20),(t('Others','その他'),6)];age=[(t('30s','30代'),26),(t('40s','40代'),20),(t('20s','20代'),16),(t('Teens','10代'),3)]
    assert sum(v for _,v in os_)==162 and sum(v for _,v in gen)==sum(v for _,v in age)==mem
    if k==7:
        c=lambda h,v,d='':f'<div class=k style="height:86px"><b>{h}</b><div>{v:,}</div>{d}</div>';q=dict(h=262,R=80)
        return wrap(1408,H2(t('Viewer Analysis','視聴者分析'))+f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:14px">{c(UV(),162)}{c(t("Member","会員"),mem,DLI)}{c(t("Non-member","非会員"),162-mem)}</div>{G3()}<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:12px">{pie(t("OS Usage Ratio (Unique Viewers)","OS利用比率（ユニーク視聴者）"),os_,**q)}{pie(t("Gender Ratio (Members)","性別比率（会員）"),gen,**q)}{pie(t("Age Group Ratio (Members)","年齢層比率（会員）"),age,**q)}</div>',top=12)
    if k==8:
        H=[t('General','一般'),'Android','iOS','Mac OS','Windows','Etc',t('Male','男性'),t('Female','女性'),t('Others (Gender-neutral)','その他（性別問わず）'),t('Others (Non-members)','その他（非会員）'),t('Teens','10代'),t('20s','20代')]
        R=[[f'<span style="font-weight:400">{TOT()} -</span>',73,57,13,19,0,20,39,6,97,3,16]]
        return wrap(628,HB(t('Detailed Data','詳細データ'))+table(H,R,[128,98,98,98,98,82,96,100,192,178,86,86],(1,2,3,4,5,10,11),sortable=False)+scroll(0,900,2),top=0,r='0 0 16px 16px').replace('padding:26px 24px','padding:14px 24px 16px')
    if k==9:
        H=['',t('Product Name','商品名'),t('Product Code','商品コード'),t('Price','価格'),t('Discounted Price','割引販売価格'),pc,t('Product Click-Through Rate','商品クリック率')]
        im_=lambda f:f'<img src="{IMG(f)}" style="width:86px;height:86px;border-radius:7px;border:1px solid #ccc;display:block;margin:9px 0">'
        R=[[f'<span style="font-weight:400">{TOT()} <span style="color:{B}">2</span></span>','-','-','-','-','43','-'],[im_('table.png'),'item 1','12345ABCDDS',money(45),money(32),'25','58.1%'],[im_('chair.png'),'item 2','67890EFGHIJ',money(28),'-','18','41.9%']]
        return wrap(1276,HB(t('Product Details','商品別詳細'),t('Aggregated based on the products clicked by the user.','ユーザーがクリックした商品に基づいて集計されます。'),21)+table(H,R,[122,398,185,130,175,165,215],act=5,sortable=(2,5,6)),top=22,r='16px')
ARW='<svg width=20 height=26 viewBox="0 0 20 26" style="display:block"><path d="M2 1v20l5-4.5 3.4 7.5 3.4-1.5L10.4 15H17z" fill="#fff" stroke="#111" stroke-width=1.6 /></svg>'
def intro(pg,out):
    import io
    from PIL import Image
    lay=lambda vis,rmx,tip:f'<div style="width:1580px;height:466px;padding:12px 10px;background:#fff;position:relative;overflow:hidden" id=st>{H2(t("Live Chart","ライブチャート"))}{tabs(0)}<span class=seg style="font-size:12px;margin-top:10px">'+''.join(f'<span {"class=on" if j==0 else ""}>{x}</span>' for j,x in enumerate([t('Views / Watch Time','再生数／視聴時間'),t('Click Event','クリックイベント'),t('Chat Participation','チャット参加'),t('Event Participation','イベント参加'),t('Payment Amount','決済金額')]))+f'</span>{chart2(MIN,U,P,S,1000,rmx,218,1556,vis,tip)}<div id=cur style="position:absolute;z-index:9"></div></div>'
    fr=[];du=[];cur=[None]
    def setp(vis,rmx,tip=None):pg.set_content(f'<!DOCTYPE html><html lang={LG}><style>{CSS2}</style>{lay(vis,rmx,tip)}')
    def shot(x,y,hand,ms):
        pg.evaluate('([x,y,h])=>{const c=document.getElementById("cur");c.innerHTML=h;c.style.left=x+"px";c.style.top=y+"px"}',[x-(9 if hand else 2),y-2,f'<img src="{PTR}" style="height:30px;display:block">' if hand else ARW])
        fr.append(Image.open(io.BytesIO(pg.locator('#st').screenshot())).convert('RGB'));du.append(ms);cur[0]=(x,y)
    def leg(k):
        b=pg.locator(f'#lg{k}').bounding_box();return b['x']+b['width']/2+8,b['y']+b['height']/2
    def move(to,n_=6,hand_end=True,ms=55):
        x0,y0=cur[0]
        for i in range(1,n_+1):
            e=1-(1-i/n_)**2;shot(x0+(to[0]-x0)*e,y0+(to[1]-y0)*e,hand_end and i==n_,ms)
    h5,h6=5*3600,25
    setp((1,1,1,1),h5);pg.wait_for_timeout(250);cur[0]=(420,250);shot(420,250,False,900)
    move(leg(0));du[-1]=450;c=cur[0];setp((0,1,1,1),h5);shot(*c,True,900)
    move(leg(1),4);du[-1]=450;c=cur[0];setp((0,0,1,1),h5);shot(*c,True,800)
    oy=pg.locator('#box').bounding_box()['y'];ox=pg.locator('#box').bounding_box()['x'];cw=(1556-92-80)/14
    move((ox+80+cw*3.5,oy+190),6,False)
    for i,y in((3,190),(4,170),(6,180)):
        x=80+cw*(i+.5);setp((0,0,1,1),h5,(i,x,y));shot(ox+x,oy+y,False,1100)
    setp((0,0,1,1),h5);move(leg(2),7);du[-1]=450;c=cur[0];setp((0,0,0,1),h6);shot(*c,True,1700)
    pal=fr[0].quantize(200,method=Image.Quantize.MEDIANCUT)
    fr[0].save(out,format='PNG',save_all=True,append_images=fr[1:],duration=du,loop=0,optimize=True)
    print(out,len(fr),sum(du)/1000,os.path.getsize(out)//1024,'KB');return fr
def vrun(ks):
    global LG
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for lg in('en','ja'):
            globals()['LG']=lg
            if 'intro' in ks or not ks:
                d=W0+f'out/live-analysis-intro/{lg}';os.makedirs(d,exist_ok=True);pg=b.new_page(viewport={'width':1620,'height':500});fr=intro(pg,d+'/01.png');[fr[i].save(W0+f'intro_{lg}_{i:02d}.png') for i in range(len(fr))]
            pg=b.new_page(viewport={'width':1700,'height':1200},device_scale_factor=2);d=W0+f'out/vod-analysis/{lg}';os.makedirs(d,exist_ok=True)
            for k in([int(x) for x in ks if x!='intro'] if ks else range(1,10)):
                pg.set_content(f'<!DOCTYPE html><html lang={lg}><style>{CSS2}</style><div id=r>{vim(k)}</div>');pg.wait_for_timeout(120);pg.locator('#r').screenshot(path=f'{d}/{k:02d}.png')
vrun(sys.argv[1:])
