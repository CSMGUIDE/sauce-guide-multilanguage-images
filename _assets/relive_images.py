# fc 2장 + vod-to-live 17장. live_analysis_images.py의 도우미를 그대로 불러와 사용
# 사용: python3 relive_images.py fc | relive [번호...]   (12·13·17번은 relive_player.py, 14번은 live-showroom 2번에서 뱃지만 교체)
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(HERE+'/live_analysis_images.py').read().rsplit('\nrun(',1)[0])
AS=lambda f:'data:image/png;base64,'+base64.b64encode(open(HERE+'/relive/'+f,'rb').read()).decode()
RP=lambda f:'data:image/png;base64,'+base64.b64encode(open(HERE+'/../'+f,'rb').read()).decode()
CSS3=CSS2+'''
.fm{display:flex;border-bottom:1px solid #e6e6ec;padding:9px 0;min-height:56px}.fm>.lb{width:130px;flex:none;font-weight:700;padding-top:9px;font-size:13.5px;line-height:1.35}.fm>div{flex:1;min-width:0}
.rq{color:#e0312f;font-weight:700}.sc{color:#4478f0;font-weight:700;font-size:15.5px;margin:18px 0 6px}
.nt{background:#f2f7ff;border-radius:8px;padding:12px 14px;font-size:12px;color:#444;display:inline-flex;gap:7px;line-height:1.5;margin-top:8px}.nt>b{width:15px;height:15px;border-radius:50%;background:#5aa2f7;color:#fff;font:700 10px/15px Inter;text-align:center;flex:none;margin-top:1px}
.sg{display:inline-flex;align-items:center;background:#f1f1f4;border-radius:7px;padding:3px;color:#999;font-weight:600;font-size:13.5px;white-space:nowrap}.sg span{padding:7px 10px}.sg .on{background:#fff;color:#222;border-radius:5px;box-shadow:0 1px 3px rgba(0,0,0,.14)}
.b1{border:1px solid #cfd0d6;border-radius:6px;padding:8px 11px;font-weight:600;background:#fff;font-size:13.5px;white-space:nowrap;display:inline-flex;align-items:center;gap:5px;line-height:1.25}
.b2{background:#3479f6;border:1px solid #3479f6;color:#fff;border-radius:6px;padding:8px 14px;font-weight:700;font-size:13.5px;white-space:nowrap;display:inline-flex;align-items:center;line-height:1.25}
.pop{border:3px solid #0019FF!important;border-radius:9px!important;box-shadow:0 5px 14px rgba(0,25,255,.45)!important;background:#fff;color:#222;position:relative;z-index:4;white-space:nowrap;font-weight:600}
.pop.f{background:#3479f6;color:#fff}.hd2{position:absolute;height:46px;z-index:9;max-width:none}
.pin{position:absolute;z-index:7;width:34px;height:42px}.tb2{border-collapse:collapse;width:100%;table-layout:fixed}.tb2 th{border:0;border-top:1px solid #e2e2e8;border-bottom:1px solid #e2e2e8;background:#fafafa;text-align:center;padding:12px 4px;font-size:13px;white-space:normal;line-height:1.35}.tb2 td{text-align:center;padding:9px 6px;font-size:13.5px;white-space:normal;line-height:1.5}
.rd{width:20px;height:20px;border-radius:50%;border:1.5px solid #c4c4cb;display:inline-block;vertical-align:middle;background:#fff}.rd.on{border:6px solid #2f86e8}.rd.off{background:#eee;border-color:#ddd}
.bg{border-radius:12px;font-size:11px;font-weight:700;padding:1px 7px;display:inline-block;margin-right:4px}.bg.r{color:#12b886;background:#e9faf4}.bg.e{color:#f76707;background:#fff0e6}.bg.a{color:#9c36d6;background:#f7ebfc}
.pgn{display:flex;gap:6px;justify-content:center}.pgn span{min-width:31px;height:31px;border:1px solid #d5d5dc;border-radius:5px;display:flex;align-items:center;justify-content:center;font-weight:600;background:#fff}.pgn .on{background:#d5e6ff;color:#2f74f5;border-color:#d5e6ff}.pgn .n{border:0}
'''
HND=lambda x,y,h=46:f'<img class=hd2 src="{PTR}" style="left:{x}px;top:{y}px;height:{h}px">'
Y=lambda y,m,d:f'{y}.{m:02d}.{d:02d} ({W(datetime.date(y,m,d).weekday())})'
SEL=lambda v,w,ph=0,x='<span style="color:#888;font-size:11px">⌃⌄</span>':f'<span class=in style="width:{w}px;color:{"#aaa" if ph else "#222"};{"background:#fbfbfc" if ph else ""}">{v}{x}</span>'
LAB=lambda a,rq=0,q=0:f'<span class=lb>{a}{"<span class=rq>*</span>" if rq else ""}{Q if q else ""}</span>'
FM=lambda a,b,rq=0,q=0,c='':f'<div class=fm style="{c}">{LAB(a,rq,q)}<div>{b}</div></div>'
def SG(L,i):return '<span class=sg>'+''.join(f'<span {"class=on" if k==i else ""}>{x}</span>' for k,x in enumerate(L))+'</span>'
NT=lambda s,c='':f'<span class=nt style="{c}"><b>i</b><span>{s}</span></span>'
TT=lambda *a:'<h1 style="margin:0 0 20px;font-size:23px">'+'<i>›</i>'.join(a)+'</h1>'
SL=lambda:t('Scheduled Live','予定されたライブ')
def acct():return f'<div class=p style="padding:12px 20px;margin-bottom:18px"><div style="display:flex;align-items:center;gap:9px"><span class=lb style="width:121px;font-weight:700;font-size:13.5px">{t("Account","アカウント")}<span class=rq>*</span>{Q}</span>{SEL("test",300,0,"<span style=color:#888>✕</span>")}{SEL(t("Service Admin","サービス管理者"),300,1)}{SEL(t("Service Manager","サービスマネージャー"),300,1)}{SEL(t("Service Operator","サービスオペレーター"),300,1)}</div></div>'
FT=lambda i:'<div class=tabs style="font-size:16.5px;margin-bottom:4px"><span style="padding:7px 16px" '+('class=on' if i==0 else '')+f'>{t("Live Streaming","リアルタイムライブ")}</span><span style="padding:7px 16px" '+('class=on' if i else '')+f'>{t("VOD Live","VODライブ")}</span></div>'
def pin(n,x,y):return f'<svg class=pin style="left:{x-17}px;top:{y-40}px" viewBox="0 0 34 42"><path d="M17 41C12 33 2 28 2 16.500a15 15 0 0 1 30 0C32 28 22 33 17 41Z" fill="#0019FF"/><text x=17 y=23 text-anchor=middle font-size=17 font-weight=700 fill="#fff">{n}</text></svg>'
VN=lambda:t('You can select a VOD that has ended (replay) or an uploaded VOD.','終了したライブのVOD（見逃し配信）またはアップロードされたVODを選択できます。')
SN=lambda:t('Only live broadcasts with an approved status can be selected.','予定されたライブは承認完了の状態のみ選択可能です。')
def info(ended,img=164):
    g=lambda a,b:f'<div style="display:flex;margin-bottom:9px"><b style="width:122px">{a}</b><span id="{b[0]}">{b[1]}</span></div>'
    d=Y(2026,12,29);sec=t('Live Ended','ライブ終了') if ended else '00:00:00 ~ 00:54:10'
    return f'<div id=inf style="position:relative;display:inline-flex;gap:56px;padding:14px 16px"><img src="{AS("perfume_c.png")}" style="width:220px;height:{img}px;object-fit:cover;border-radius:5px"><div style="font-size:13.5px;padding-top:5px;width:560px">'+g(t('Title','タイトル'),('i1',TI[0]))+g(t('Live Date','ライブ日'),('i2',f'{d} 10:00 ~ {d} 10:54'))+g(t('Live Section','ライブ区間'),('i3',sec))+f'<div style="display:flex;gap:9px;margin-top:14px"><span class=b1 id=i5>{t("View Details","詳細情報を見る")}</span><span class=b1 id=i6>{t("Edit Section","区間修正")}</span></div></div></div>'
def vsel(mode,btn,body='',hot=None):
    a=['VOD',SL()];seg='<span class=sg>'+''.join(f'<span class="{"on" if k==mode and hot is None else ""} {"pop" if hot==k else ""}" style="{"margin:-3px 0;padding:10px 14px;font-size:15px" if hot==k else ""}">{x}{HND(t(66,66) if k else 26,24) if hot==k else ""}</span>' for k,x in enumerate(a))+'</span>'
    return f'<div style="display:flex;gap:9px;align-items:center">{seg}<span class=b1 id=i4>{btn}</span></div><div>{NT("- "+(SN() if mode else VN()))}</div>{body}'
ADD=lambda:t('Add','追加');EDT=lambda:t('Edit','編集');CAN=lambda:t('Cancel','キャンセル');SAV=lambda:t('Save','保存');CNF=lambda:t('Confirm','確認')
def form(mode,hot=None,body='',btn=None):
    ap=FM(t('Approval Status','承認ステータス'),SEL(t('Pending Approval','承認待ち'),254))
    vs=FM(t('Select Video','動画を選択'),vsel(mode,btn or ADD(),body,hot),1)
    ft='' if body else f'<div style="display:flex;justify-content:flex-end;gap:9px;padding:22px 0 2px"><span class=b1 style="padding:11px 26px">{CAN()}</span><span class=b2 style="padding:11px 28px">{SAV()}</span></div>'
    return f'<div class=fr style="padding:24px 28px 28px">{TT("LIVE",SL(),t("Live Scheduling","ライブ編成"))}{acct()}<div class=p style="padding:20px">{FT(1)}<div class=sc>{t("Basic Information","基本情報")}</div><div class=sc>{t("Live Broadcast Settings","ライブ配信設定")}</div>{ap}{vs}{ft}</div></div>'
def pinned(ended):
    s=form(int(ended),None,'<div style="margin-top:14px">'+info(ended)+'</div>',EDT())
    return s
def kw():return f'<div class=p style="padding:18px 24px;margin-bottom:18px;display:flex;align-items:center"><b style="width:150px;padding-left:14px;font-size:13.5px">{t("Keyword","キーワード")}</b><span class=in style="width:640px"></span><span style="margin-left:auto;display:flex;gap:16px;align-items:center;font-weight:600">{t("Reset","リセット")}<span class=btn>{t("Search","検索")}</span></span></div>'
def msel(title,heads,rows,warn,last,cut=0):
    P_='<div class=pgn style="margin-top:20px"><span>«</span><span>‹</span><span class=on>1</span>'+''.join(f'<span>{x}</span>' for x in(2,3,4,5))+f'<span class=n>…</span><span>{last}</span><span>›</span><span>»</span></div>'
    h=''.join(f'<th style="width:{w}px">{a}</th>' for a,w in heads);b=''
    for i,r in enumerate(rows):
        c=f'<span class="rd {["on","off","off" if cut else "","" ][i]}"></span>'
        if i==0:c=f'<span class=pop style="display:inline-flex;width:46px;height:46px;align-items:center;justify-content:center">{c}{HND(12,24)}</span>'
        b+='<tr>'+''.join(f'<td style="{"text-align:left;padding-left:22px" if a==t("Title","タイトル") else ""}">{x}</td>' for (a,_),x in zip(heads,[c]+r))+'</tr>'
    tb=f'<table class=tb2><tr>{h}</tr>{b}</table>'
    if cut:tb=f'<div style="height:{cut}px;overflow:hidden;border-bottom:1px solid #dcdce2">{tb}</div>'
    wn=f'<div style="display:flex;justify-content:flex-end;gap:7px;color:#f04a4a;font-size:13px;margin:-4px 0 14px"><b style="width:16px;height:16px;border-radius:50%;background:#f04a4a;color:#fff;font:700 10px/16px Inter;text-align:center">i</b>{warn}</div>' if warn else ''
    return f'<div class=fr style="padding:20px 22px 24px"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px"><h3 style="font-size:20px">{title}</h3>{X()}</div>{kw()}<div class=p style="padding:22px 20px">{wn}{tb}{P_}<div style="display:flex;justify-content:flex-end;gap:12px;align-items:center;margin-top:26px"><span class=b1 style="padding:14px 34px;font-size:15px">{CAN()}</span><span class="pop f" style="padding:18px 38px;font-size:19px;margin-right:6px">{CNF()}{HND(t(66,40),34)}</span></div></div></div>'
IT=lambda f,s=88:f'<img src="{f}" style="width:{s}px;height:{s}px;object-fit:cover;border-radius:4px;display:block;margin:auto">'
GEAR='<svg width=15 height=15 viewBox="0 0 24 24" style="vertical-align:-3px;margin-left:8px"><path fill="#222" d="M19.4 13a7.600 7.600 0 0 0 0-2l2.100-1.600-2-3.500-2.500 1a7.300 7.300 0 0 0-1.700-1L15 3h-6l-.4 2.900a7.300 7.300 0 0 0-1.700 1l-2.500-1-2 3.500L4.600 11a7.600 7.600 0 0 0 0 2l-2.200 1.600 2 3.500 2.500-1c.5.4 1.100.7 1.700 1L9 21h6l.4-2.900c.6-.3 1.200-.6 1.700-1l2.500 1 2-3.500zM12 15.500a3.500 3.500 0 1 1 0-7 3.500 3.500 0 0 1 0 7z"/></svg>'
HL=lambda s,c='':f'<span class=pop style="{c}">{s}</span>'
def rim(k):
    if k==1:return form(1,1)
    if k==5:return form(0,0)
    if k==2:
        H=[(t('Select','選択'),80),(t('Number','番号'),90),(t('Live Date','ライブ日'),190),(t('Live Preview Image','ライブ予告画像'),170),(t('Title','タイトル'),430),(t('Aspect Ratio','画面比率'),120),(t('Number of Products','商品数'),130),(t('Curation','まとめて表示'),120)]
        pu,pr=t('Public','公開'),t('Private','非公開')
        R=[[no,f'{Y(2027,1,d)}<br>{a}',IT(AS(f)),ti,'9:16',q,v] for no,d,a,f,ti,q,v in[(1235,15,'10:00 ~ 11:00','t1.png',TI[0],2,pu),(1237,14,'14:00 ~ 15:00','t2.png',TI[5],10,pr),(1222,13,'11:00 ~ 12:00','t3.png',TI[2],8,pu),(1234,12,'19:00 ~ 20:00','t4.png',TI[1],1,pu)]]
        return msel(SL(),H,R,t('If the selected scheduled live is changed to pending approval, rejected, or deleted, the scheduled VOD live will be automatically canceled.','選択した予定ライブが承認待ち、却下、削除に変更された場合、編成されたVODライブは自動的にキャンセルされます。'),10)
    if k==6:
        H=[(t('Select','選択'),80),(t('Number','番号'),80),(t('Live Date','ライブ日'),160),(t('Live Preview Image','ライブ予告画像'),160),(t('Title','タイトル'),330),(t('Total Play Time','総再生時間'),130),(t('Number of Products','商品数'),130),(t('Display Status','表示状態'),130),(t('Replay','見逃し配信'),110)]
        pu,pr=t('Public','公開'),t('Private','非公開')
        R=[[no,f'{Y(2026,12,d)}<br>{a}',IT(AS(f)),ti,du,q,pr,'Y'] for no,d,a,f,ti,du,q in[(176,29,'10:00','t1.png',TI[0],'00:54:10',2),(175,28,'15:17','t2.png',TI[5],'00:01:09',4),(174,27,'16:30','t3.png',TI[2],'00:03:29',7),(173,26,'20:00','t4.png',TI[1],'00:42:15',1)]]
        return msel('VOD',H,R,'',9,cut=385)
    if k==3:return pinned(True)
    if k==7:return pinned(False)
    if k==4:
        pu,pr=t('Public','公開'),t('Private','非公開');bt=lambda x:f'<span class=b1>{x}</span>'
        f=f'''<div class=p style="padding:6px 20px 12px"><div class=fl><b>{t("Manager","担当者")}</b><span class=in style="width:236px;color:#aaa">{t("All","全体")}<span style="font-size:11px">⌃⌄</span></span></div><div class=fl><b>{t("Registration date","登録日")}</b><span class=in style="width:134px">2026-12-23{CAL}</span><span class=in style="width:134px;margin:0 8px">2026-12-30{CAL}</span>{SG([t("Today","今日"),t("1 week ago","1週間前"),t("1 month ago","1か月前"),t("1 year ago","1年前"),t("All","全体")],1)}</div><div class=fl><b>{t("Title","タイトル")}</b><span class=in style="width:300px;color:#aaa">{t("Please enter the broadcast title.","配信タイトルを入力してください。")}</span></div><div style="display:flex;justify-content:space-between;align-items:center;padding-top:12px;font-weight:600"><span style="padding-left:12px">☲ {t("Advanced Search","詳細検索")} ⌵</span><span style="display:flex;gap:16px;align-items:center">{t("Reset","リセット")}<span class=btn>{t("Search","検索")}</span></span></div></div>'''
        q=f'<div class=p style="padding:15px 20px;margin:16px 0;display:flex;align-items:center;gap:8px"><b style="width:132px;padding-left:4px">{t("Today&#39;s VOD","今日のVOD")}</b>'+''.join(f'<span class=ch>{x}</span>' for x in[t('Approved 1','承認完了 1件'),t('Pending Approval','承認待ち'),t('Rejected','差し戻し')])+'</div>'
        H=[('<i class=ck></i>',36),(t('Number','番号'),62),(t('Partner','パートナー'),76),(t('Registration date','登録日'),112),(t('Thumbnail','サムネイル'),104),(t('Title','タイトル'),t(236,220)),(t('Public start','公開開始'),112),(t('Public End','公開終了'),78),(t('Type','タイプ'),t(66,80)),(t('Status','状態'),84),(t('VOD release','VOD公開'),t(130,136)),(t('Showroom','ショールーム'),98),(t('Curation','まとめて表示'),98)]
        d=Y(2026,12,29)+'<br>10:58'
        tt=f'<div style="text-align:left"><b>{TI[0]}</b><div style="display:flex;gap:5px;align-items:center;margin-top:9px"><span class=bt style="padding:4px 7px;font-size:11.5px">{t("View Details","詳細を見る")}</span>'+HL(t('Live Scheduling','ライブ編成')+HND(t(74,48),20),'padding:7px 10px;font-size:13.5px')+'</div></div>'
        r=['<i class=ck></i>',80,'test',d,IT(AS('t1.png'),80),tt,d,'-',t('Replay','見逃し配信'),f'<b style="color:#12b886">{t("Approved","承認完了")}</b>',SG([pu,pr],0),f'<b>{pu}</b>{GEAR}',f'<b>{pu}</b>{GEAR}']
        g=f'<div class=p style="padding:18px 20px"><div style="display:flex;align-items:center;gap:8px;margin-bottom:16px"><b style="font-size:15px;margin-right:12px">{t("All","全体")} 80</b>{bt(t("Approved","承認完了"))}{bt(t("Pending Approval","承認待ち"))}{bt(t("Rejected","差し戻し"))}{bt(t("Delete","削除"))}<span class=b2 style="margin-left:auto">＋ {t("VOD Upload","VODアップロード")}</span></div><table class=tb2><tr>'+''.join(f'<th style="width:{w}px;font-size:12.5px">{h}</th>' for h,w in H)+'</tr><tr>'+''.join(f'<td style="font-size:12.8px;padding:9px 3px;overflow:visible">{x}</td>' for x in r)+'</tr></table></div>'
        return f'<div class=fr style="height:640px;padding:24px 28px 0">{TT("LIVE","VOD")}{f}{q}{g}</div>'
    if k==8:
        w,h=1908,736;Z=1360/1908
        ls=AS(f'list_{LG}.png')
        dt_=lambda v,c=0:f'<span class=in style="width:270px;height:42px;font-size:15px;color:{"#bbb" if c else "#222"};background:{"#fafafb" if c else "#fff"}">{v}{CAL}</span>'
        row=lambda a,b:f'<div style="display:flex;align-items:center;border-bottom:1px solid #e6e6ec;padding:11px 0"><b style="width:{t(172,152)}px;font-size:{t(14.5,15)}px;line-height:1.25">{a}</b>{b}</div>'
        pm=f'<span class=pop style="display:inline-flex;gap:10px;padding:7px;margin:-10px 0 -10px 4px;box-shadow:none!important"><span class=b1 style="width:40px;height:40px;justify-content:center;border-color:#f04a4a;color:#f04a4a;font-size:22px;font-weight:400">−</span><span class=b1 style="width:40px;height:40px;justify-content:center;border-color:#3479f6;color:#3479f6;font-size:22px;font-weight:400">+</span></span>'
        m=f'''<div style="position:absolute;left:300px;top:606px;width:1020px;background:#fff;border:1px solid #d6d6e4;border-radius:14px;box-shadow:0 6px 26px rgba(60,60,110,.3);padding:34px 56px 32px"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px"><h2 id=mt style="font-size:25px;white-space:nowrap">{t("Copy ReLive Schedule","ReLive スケジュールをコピー")}</h2>{X(20)}</div><div class=nt style="display:flex;font-size:14px;padding:16px 18px;margin:0 0 10px;color:#666"><b style="width:18px;height:18px;line-height:18px;font-size:12px">i</b><span><span style="color:#222;font-weight:700">{t("Please set the live type and schedule date.","ライブタイプとスケジュール日を設定してください。")}</span><br>{t("The copied schedule will be created in Pending Approval status.","コピーされたスケジュールは承認待ち状態で生成されます。")}</span></div>
{row(t("Live Type","ライブタイプ"),SG([t("General","一般"),t("Secret","シークレット")],0)+f'<i class=ck style="margin:0 8px 0 16px"></i>{t("Test","テスト")}')}{row(t("Collection View Visibility","まとめて見る公開"),SG([t("Private","非公開"),t("Public","公開")],1))}
{row(t("Live Date","ライブ日"),f'<div><div style="display:flex;gap:10px;margin-bottom:10px">{dt_("2027-01-15 17:22",1)}{dt_("2027-01-15 18:22",1)}</div><div style="display:flex;gap:10px;align-items:center">{dt_("2027-01-16 17:00")}{dt_("2027-01-16 18:00",1)}{pm}</div></div>')}{row(t("Title","タイトル"),f'<span class=in style="flex:1;height:42px;font-size:15px">{TI[0]}</span>')}
<div style="display:flex;justify-content:flex-end;gap:12px;margin-top:26px"><span class=b1 style="padding:14px 22px;font-size:16px">{t("Close","閉じる")}</span><span class=b2 style="padding:14px 22px;font-size:16px">{CNF()}</span></div></div>'''
        return f'<img id=ls src="{ls}" style="position:absolute;left:0;top:0;width:1360px">{m}<svg id=ar width=1360 height=1240 style="position:absolute;left:0;top:0;z-index:8"></svg>'
    if k==9:
        s=vsel(0,EDT(),'<div style="margin-top:14px">'+info(False,150).replace('gap:56px;padding:14px 16px','gap:30px;padding:0 0 4px')+'</div>')
        for a in(EDT(),t('View Details','詳細情報を見る'),t('Edit Section','区間修正')):
            import re;s=re.sub(r'<span class=b1( id=\w+)?>'+re.escape(a)+'</span>',lambda m_:f'<span class=pop style="padding:7px 11px;font-size:13.5px;margin:-2px">{a}</span>',s)
        return f'<div style="background:#fff;border:1px solid #cfcfdc;padding:16px 22px 18px;width:920px"><div class=fm style="border:0;padding:0">{LAB(t("Select Video","動画を選択"),1)}<div>{s}</div></div></div>'
    if k==10:
        nb=lambda v:f'<span class=in style="width:76px;height:40px;font-size:14.5px;padding:0 10px">{v}<span style="color:#888;font-size:10px">⌃⌄</span></span>'
        hs='<b>:</b>'.join(nb('00') for _ in'abc');he='<b>:</b>'.join(nb(v) for v in('00','54','10'))
        ph=AS('perfume.png')
        return f'''<div style="width:900px;margin:auto"><div class=fr style="padding:18px 18px"><div style="display:flex;justify-content:flex-end;margin-bottom:18px;padding-right:6px">{X()}</div><div class=p style="padding:20px 22px 24px"><div style="width:606px;height:398px;margin:0 auto 20px;position:relative;border-radius:8px;overflow:hidden"><img src="{ph}" style="width:606px;height:398px;object-fit:cover">
</div><div style="border-top:1px solid #e6e6ec;padding:18px 14px;display:flex;font-size:14.5px"><b style="width:150px">{t("Total Play Time","総再生時間")}</b>00:00:00 ~ 00:54:10</div><div class=pop style="display:flex;align-items:center;gap:5px;padding:12px 13px;margin:0 -2px;font-size:14.5px;border-width:4px!important"><b style="width:{t(140,136)}px;flex:none">{t("Highlight Section","ハイライト区間")}</b>{hs}<b>~</b>{he}<span class=b1 style="margin-left:4px;padding:10px 12px">{t("Reset","リセット")}</span></div><div class=info style="margin:16px 12px 26px"><b>i</b>{t("Section setting time: Minimum 5 minutes","区間設定可能時間：最低5分")}</div><div style="display:flex;justify-content:center;gap:10px"><span class=b1 style="padding:12px 30px;font-size:14.5px">{CAN()}</span><span class=b2 style="padding:12px 32px;font-size:14.5px">{SAV()}</span></div></div></div></div>'''
    if k==11:
        un,us=t('Do Not Use','使用しない'),t('Use','使用する');uu=SG([un,us],0)
        l=FT(0)+f'<div class=sc>{t("Basic Information","基本情報")}</div>'
        cnt='<span style="color:#aaa;font-size:12px">%d/30</span>'%len(t('NEW Arrivals Live','NEW 新作ライブ'))
        l+=FM(t('Title','タイトル'),SEL(t('NEW Arrivals Live','NEW 新作ライブ'),548,0,cnt),1)+FM(t('Category','カテゴリ'),SEL(t('Others','その他'),270)+' '+SEL(t('Others','その他'),270).replace('class=in style="','class=in style="margin-left:4px;') ,1).replace('<div><span class=in style="width:270px','<div style="display:flex;gap:4px"><span class=in style="width:270px')
        l+=FM(t('Live Type','ライブタイプ'),f'{SG([t("General","一般"),t("Secret","シークレット")],0)}<i class=ck style="margin:0 7px 0 14px"></i>{t("Test Broadcast","テスト配信")}')
        l+=f'<div class=sc style="margin-top:26px">{t("Live Broadcast Settings","ライブ配信設定")}</div>'+FM(t('Approval Status','承認ステータス'),SEL(t('Pending Approval','承認待ち'),254))
        l+=FM(t('Live Period','ライブ期間'),f'<div style="display:flex;align-items:center;gap:8px"><span class=in style="width:234px">2027-01-15 10:00{CAL}</span>~<span class=in style="width:234px">2027-01-15 11:00{CAL}</span></div>',1)
        l+=FM(t('Live notifications','ライブ通知'),SG([un,us],1))+FM(t('Aspect Ratio','画面比率'),SG(['9 : 16','16 : 9'],0)+'<br>'+NT(t('Screen ratio cannot be modified after the initial broadcast creation.','画面の比率は最初の放送作成後に修正できません。')),1,1)
        l+=FM(t('AI Chatbot','AIチャットボット'),uu,0,1)+FM(t('Admin Chat<br>Auto Repeat','管理者チャット<br>自動繰り返し'),uu)+FM(t('Share Live','ライブの共有'),SG([un,us],1),0,1)
        l+=FM(t('Hashtag','ハッシュタグ'),f'<span class=in style="color:#aaa;overflow:hidden;white-space:nowrap">{t("You can enter up to 15 characters, including Korean, English, numbers, and symbols.","ハングル、英字、数字、記号を含めて最大15文字まで入力可能です。")}</span>'+NT('- '+t('Enter each hashtag followed by pressing Enter.','それぞれのハッシュタグ入力後、Enterキーを押してください。')+'<br>- '+t('You can register up to 10 hashtags.','ハッシュタグは最大10個まで登録できます。')),0,1)
        l+=FM(t('LIVE Multi-Streaming<br>(0/4)','LIVE同時配信<br>(0/4)')+f'<br><span class=b1 style="margin-top:8px">{ADD()}</span>','',c='border:0')
        ds=t('The player template <span style="color:#4478f0">Extended type</span> is set to .','プレーヤーテンプレート <span style="color:#4478f0">拡張型</span>に設定されています。')
        r=f'<div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:16px">{t("Player Preview","プレイヤープレビュー")}</b><span class=b1>{t("Setting up the template","テンプレートの設定")}</span></div><div style="font-size:12.8px;margin:14px 0 10px;color:#444;white-space:nowrap">{ds}</div><img src="{AS(f"phone_{LG}.png")}" style="width:400px;display:block">{NT(t("Only the broadcast title, store information, product information, and template settings are reflected in the preview.<br>Template settings also include icon position and size.","プレビューには、放送タイトル、店舗情報、商品情報、テンプレート設定のみが反映されます。<br>テンプレート設定にはアイコンの位置とサイズも含まれます。"),"display:flex")}'
        return f'<div class=fr style="padding:28px 32px 32px">{TT("LIVE",SL(),t("Live Scheduling","ライブ編成"))}{acct()}<div style="display:flex;gap:20px;align-items:flex-start"><div class=p style="flex:1;padding:20px">{l}</div><div class=p style="width:440px;padding:20px">{r}</div></div></div>'
    if k==15:
        FI=f'<svg width=15 height=16 viewBox="0 0 15 16" fill="{B}"><path d="M2 1h7l4 4v10H2z"/></svg>'
        tb=lambda a,b:f'<div style="display:flex;align-items:center;min-height:52px;border-bottom:1px solid #e6e6ec;font-size:13.5px"><b style="width:130px">{a}</b>{b}</div>'
        ttl=f'<div style="display:flex;align-items:center;gap:12px;margin:0 0 22px"><h1 style="margin:0">LIVE<i>›</i>{SL()}<i>›</i>{t("Broadcast Operations Information","放送運営情報")}</h1><span class=btn style="display:inline-flex;gap:6px;align-items:center">{FI}{t("File Management","ファイル管理")}</span>{HL(t("Retrieve broadcast operation information","放送運営情報を読み込む")+HND(150,24),"padding:9px 13px;font-size:14.5px;color:#4478f0")}</div>'
        nt=f'<div class=info style="margin:-8px 0 16px"><b>i</b>{t("If staff information is available, a notification email will be sent to the relevant staff member.","スタッフ情報がある場合は、そのスタッフに案内メールが送信されます。")}</div>'
        b=f'<div class=p style="padding:20px"><div class=tabs style="font-size:16px"><span style="padding:7px 16px">{t("Live Information","ライブ情報")}</span><span class=on style="padding:7px 16px">{t("Broadcast Operations Information","放送運営情報")}</span></div><div class=sc>{t("Basic Information","基本情報")}</div>{tb(t("Live Date and Time","ライブ日時"),Y(2027,1,15)+" 12:10 ~ "+Y(2027,1,15)+" 13:04")}{tb(t("Title","タイトル"),"<b>"+TI[0]+"</b>")}{tb(t("Live Status","ライブ状態"),f"<b style=color:#12b886;margin-right:12px>{t('Approved','承認完了')}</b><span class=b1 style=margin-right:8px>{t('Chat Management','チャット管理')}</span><span class=b1>{t('Watch Broadcast','配信視聴')}</span>")}<div style="display:flex;align-items:center;margin-top:18px"><span class=sc style="margin:0">{t("Staff Information","スタッフ情報")} <span style="color:#888;font-weight:400;font-size:13px"><b style="color:#222">0</b>/100</span></span><span style="margin-left:auto;display:flex;gap:8px"><span class=btn>{t("Import Group","グループを呼び出す")}</span><span class=b2>＋ {t("Add group","グループを追加")}</span></span></div></div>'
        return f'<div class=fr style="padding:22px 28px 24px">{ttl}{nt}{b}</div>'
    if k==16:
        bt=lambda x:f'<span class=b1>{x}</span>'
        H=[('<i class=ck></i>',34),(t('Number','番号'),60),(t('Live Type','ライブタイプ'),t(108,100)),(t('Streaming mode','送出モード'),84),(t('Live Date','ライブ日'),t(140,126)),(t('Thumbnail image','予告画像'),100),(t('Title','タイトル'),208),(t('Aspect Ratio','画面比率'),72),(t('Partner','パートナー'),76),(t('Number of Products','商品数'),78),(t('Approval Status','承認ステータス')+Q,t(100,118)),(t('Showroom','ショールーム'),104)]
        R=''
        for no,h,f,ti,bs,q in[(413,'20:00 ~ 21:00','t4.png',TI[1],'e',3),(412,'18:30 ~ 19:30','t1.png',TI[0],'era',5)]:
            bd_=''.join({'e':'<span class="bg e">EVENT</span>','r':'<span class="bg r">ReLive</span>','a':f'<span class="bg a">{t("AI Chatbot","AIチャットボット")}</span>'}[x] for x in bs)
            c=['<i class=ck></i>',no,t('General / Main Broadcast','一般／本配信'),f'<span class=pl style="color:#444;font-weight:600">{t("Standard","標準")}</span>',Y(2027,1,14)+'<br>'+h,IT(AS(f),72),f'<div style="text-align:left;white-space:nowrap"><b>{ti}</b><div style="margin:5px 0">{bd_}</div><span class=bt style="padding:4px 8px;font-size:12px">{EXT}{t("View Details","詳細を見る")}</span></div>','9:16','test',q,f'<b style="color:#12b886">{t("Approved","承認完了")}</b>',f'<b>{t("Public","公開")}</b>{GEAR}']
            R+='<tr>'+''.join(f'<td style="font-size:12.8px;padding:8px 3px">{x}</td>' for x in c)+'</tr>'
        return f'<div style="padding:18px 20px 6px"><div style="display:flex;align-items:center;gap:8px;margin-bottom:16px"><b style="font-size:15px;margin-right:12px">{t("All","全体")} 413</b>{bt(t("Approved","承認完了"))}{bt(t("Pending Approval","承認待ち"))}{bt(t("Rejected","差し戻し"))}{bt(t("Delete","削除"))}</div><table class=tb2><tr>'+''.join(f'<th style="width:{w}px;font-size:12.5px;padding:10px 2px">{h}</th>' for h,w in H)+f'</tr>{R}</table></div>'
def fcim(k):
    tb=lambda L:'<div class=tabs style="font-size:17px">'+''.join(f'<span>{x}</span>' if i<2 else f'<span class="pop" style="color:#4478f0;padding:9px 13px;margin:-9px 0 -5px;font-size:18px">{x}</span>' for i,x in enumerate(L))+'</div>'
    if k==1:
        g=FC['organic'];s=bar(2,0)
        dd=f'<div style="display:flex;justify-content:flex-end;margin-top:12px">{SEL("organic",310)}</div>'
        return wrap(1548,H2(t('Live Chart','ライブチャート'))+tb(T3())+s+dd+series(*g,600,3*3600-1800,H0=300),top=16)
    U_=[('organic',100),('summer_ad',41),('sns_event',21)];P_=[('organic',110),('summer_ad',45),('sns_event',23)]
    assert sum(v for _,v in U_)==162 and sum(v for _,v in P_)==178
    bx='border:1px solid #e6e6ec;height:432px'
    sg='<span class=seg style="font-size:12px;margin-top:14px">'+''.join(f'<span {"class=on" if j==0 else ""}>{x}</span>' for j,x in enumerate([t('Views / Watch Time','再生数／視聴時間'),t('Click Event','クリックイベント'),t('Number of Likes','いいね数'),t('Payment Amount','決済金額')]))+'</span>'
    e=lambda x:f'<div style="background:#fafafa;border:1px solid #e6e6ec;border-radius:12px;padding:20px;height:90px"><b style="color:#555;font-size:14px">{x}</b></div>'
    return wrap(1584,H2(t('VOD Chart','VODチャート'))+tb([t('General','一般'),t('By Referrer','リファラー別'),t('By Channel (FC)','チャンネル（FC）別')])+sg+'<div style="display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:14px">'+pie(UV(),U_,640,340,118,13,bx)+pie(PV(),P_,640,340,118,13,bx)+e(t('Watch Time','視聴時間'))+e(t('Average Watch Time','平均視聴時間'))+'</div>',top=16)
JP='''L=>{const r=document.getElementById('r'),o=r.getBoundingClientRect(),g=i=>{const b=document.getElementById(i).getBoundingClientRect();return{l:b.left-o.left,t:b.top-o.top,r:b.right-o.left,b:b.bottom-o.top}};
const a=g('inf'),d=document.createElement('div');d.style.cssText=`position:absolute;left:${a.l}px;top:${a.t}px;width:${a.r-a.l}px;height:${a.b-a.t}px;border:4px dashed #0019FF;z-index:5`;r.appendChild(d);
const P={1:[a.r,a.t],2:[g('i4').r+22,g('i4').t+32],3:[a.l+6,a.t+18],4:[g('i3').r+22,g('i3').t+24],5:[g('i5').l-20,g('i5').t+32],6:[g('i6').r+22,g('i6').t+32]};
for(const n in P){r.insertAdjacentHTML('beforeend',L.split('@@').join(n));const s=r.lastElementChild;s.style.left=(P[n][0]-17)+'px';s.style.top=(P[n][1]-34)+'px'}}'''
JA8='''()=>{const o=document.getElementById('r').getBoundingClientRect(),b=document.getElementById('mt').getBoundingClientRect();const x=1112,y0=492,y=b.top-o.top+b.height/2,x1=b.right-o.left+18;
document.getElementById('ar').innerHTML=`<path d="M${x} ${y0}V${y}H${x1+8}" fill="none" stroke="#0019FF" stroke-width="4" stroke-dasharray="4 5"/><path d="M${x1+13} ${y-10}L${x1} ${y}L${x1+13} ${y+10}" fill="none" stroke="#0019FF" stroke-width="4"/>`}'''
RS={8:'width:1360px;height:1240px;padding:0',9:'width:920px;padding:0',10:'padding:56px 0',16:'width:1200px;padding:0'}
def go(page,ks):
    global LG
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);pg=b.new_page(viewport={'width':1700,'height':1400},device_scale_factor=2)
        for l in('en','ja'):
            globals()['LG']=l;d=W0+f'out/{page}/{l}';os.makedirs(d,exist_ok=True)
            for k in ks:
                pg.set_content(f'<!DOCTYPE html><html lang={l}><style>{CSS3}</style><div id=r style="{RS.get(k,"") if page!="fc" else ""}">{(fcim if page=="fc" else rim)(k)}</div>');pg.wait_for_timeout(150)
                if page!='fc' and k in(3,7):pg.evaluate(JP,pin('@@',17,40))
                if page!='fc' and k==8:pg.evaluate(JA8)
                pg.locator('#r').screenshot(path=f'{d}/{k:02d}.png')
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='fc':go('fc',[1,2])
    else:go('vod-to-live',[int(x) for x in a[1:]] or [1,2,3,4,5,6,7,8,9,10,11,15,16])
