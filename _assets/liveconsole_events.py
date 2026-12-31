# liveconsole-prompter 7장, liveconsole-events 37장 (2026-12-31)
# 라이브콘솔 이벤트 창과 프롬프터를 HTML에 새로 그려 캡처. 방송 전 화면은 직접 보고, 진행중·마감·추첨·종료 화면은 콘솔 코드의 상태별 규칙으로 그린 뒤 2026-12-31 실제 테스트 방송에서 대조함. 플레이어 사진은 live-scheduling-event 5·25번 완성본, 그림 조각은 liveconsole-events/
# 사용: python3 liveconsole_events.py <출력폴더> [p1,p2,e1,e12 …] [en,ja]   (playwright + chromium 필요)
import os,sys,io,base64,re
from PIL import Image,ImageDraw,ImageFilter
from playwright.sync_api import sync_playwright
import liveconsole_panels as P
from liveconsole_panels import ic,sy,bx,tg,H,X,CK,EXT,XL,panel,box,sidebar,data
HERE=os.path.dirname(os.path.abspath(__file__));R=HERE+'/../';AS=HERE+'/liveconsole-events/';OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/w/out'
from liveconsole_events_ko import KO,PAT
# 플레이어 화면의 실제 문구 (2026-12-31 운영 플레이어 번역표에서 확인). 뜻이 틀린 번역은 넣지 않고 바른 문구를 유지
PLY={'Join':'Join Now','Joined':'Participation Complete','Results':'View Results','Join again':'Additional participation',"You've won the event":'You have won the event','Look forward to the next event':'Please look forward to the next event','Submit answer':'Submit Answer','Please wait for the answer.':'Please wait for the answer announcement.','Please wait for the winners.':'Please wait for the announcement of the winner.','Your quiz answer is in.':'Quiz participation completed.','Your vote is in.':'Voting participation has been completed.','Here&#39;s the answer!':'The answer is!','Lottery Entry Complete!':'Lucky Lottery Entry Complete!','Results can be checked after the announcement.':'You can check the winning results after the announcement.','Your lucky ticket is here!':'Lucky Lottery Arrival','Scratch the ticket to check your luck!':'Scratch the lottery ticket and check your luck!','Enter once for each purchase!':'You can enter once for every purchase!','Join once for each purchase!':'You can participate once for every purchase!','Event Information':'Event Guide','Verified purchasers only':'Purchase Verification Only',
'また次の機会に':'次の機会に','次のイベントもお楽しみに':'次のイベントも楽しみにしてください','回答を提出する':'正解を提出する','クイズへの参加が完了しました。':'クイズ参加が完了しました。','投票が完了しました。':'投票参加が完了しました。','正解はこちら！':'正解は！','ラッキー宝くじ応募完了！':'幸運宝くじ応募完了！','ラッキー宝くじに応募しました！':'幸運宝くじに応募しました！','ラッキー宝くじ到着':'幸運宝くじ到着','当選結果は発表後に確認できます。':'当選結果は発表後確認できます。','認証情報の編集':'認証情報の変更','編集する認証情報':'変更する認証情報','参加回数は変わりません。':'参加回数は維持されます。','別の購入の認証情報を入力してください。':'他の購入件の認証情報を入力してください。','購入1件ごとに1回参加できます！':'購入件ごとに1度ずつ参加できます！','購入1件ごとに1回応募できます！':'購入件ごとに1回ずつ応募できますよ！','編集':'修正'}
def t(e,j):  # 한국어는 KO 표(문구)나 PAT(숫자가 든 문구)에서 찾고, 크기 값은 일본어와 같은 값 사용
    if P.L!='ko':r=e if P.L=='en' else j;return PLY.get(r,r) if isinstance(r,str) else r
    if isinstance(e,list):return KO[e[0]] if e[0] in KO and isinstance(KO[e[0]],list) else [t(a,b) for a,b in zip(e,j)]
    if not isinstance(e,str):return j
    if (e,j) in KO:return KO[(e,j)]
    if e in KO:return KO[e]
    if e in P.KO:return P.KO[e]
    for a,b in PAT:
        if re.fullmatch(a,e):return re.sub(a,b,e)
    P.MISS.add(e);return e
def intro():return Image.open(AS+'ko/intro.png' if P.L=='ko' else R+f'liveconsole-intro/{P.L}/01.png').convert('RGB')
UP='<path d="M5 15L12 8L19 15"/>';DN='<path d="M5 9L12 16L19 9"/>';SR='<path d="M10.500 4A6.500 6.500 0 1 0 10.500 17A6.500 6.500 0 1 0 10.500 4M15.500 15.500L21 21"/>'
TM='<circle cx="12" cy="13.500" r="8"/><path d="M12 9V13.500L15 15.500M9.500 2H14.500M12 2V5.500"/>'
UD='<svg width="11" height="15" viewBox="0 0 12 18" fill="none" stroke="#444" stroke-width="1.600" style="flex:none;margin-left:3px"><path d="M2.500 5L6 1.500L9.500 5M6 2V16M2.500 13L6 16.500L9.500 13"/></svg>'
CSS2='''.ltb .tr{font-size:11.300px!important}.ltb .tr.h{font-size:11px!important}.ltb .b3.s{padding:0 6px;font-size:11px}.lb{position:absolute;background:#0019ff;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;white-space:nowrap;transform:translate(-50%,-50%);z-index:8}
.fr{position:absolute;background:#eef2f7;border:2px solid #d5dae2;border-radius:14px;overflow:hidden}
.tabs{height:62px;border-bottom:1px solid #e6e6e6;padding:0 10px;display:flex;font-size:19px;font-weight:700;position:relative;line-height:60px}
.st{border-radius:20px;height:39px;padding:0 15px;display:inline-flex;align-items:center;gap:9px;color:#fff;font-weight:700;font-size:13.500px;background:#1a1a1a;margin:14px 0 12px}.st i{width:8px;height:8px;border-radius:4px}
.ec{background:#fafafa;border:1px solid #e4e4e4;border-radius:7px;padding:9px 10px 10px;position:relative}.et{display:flex;align-items:center;gap:8px;min-height:32px;white-space:nowrap}.et b{font-size:13.500px;white-space:normal;line-height:17px;word-break:keep-all;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ex2{display:inline-flex;background:#efefef;border-radius:6px;padding:3px;font-size:11.500px;flex:none}.ex2 span{padding:0 7px;line-height:25px;border-radius:5px;color:#777}.ex2 .o{background:#fff;color:#111;font-weight:700;box-shadow:0 1px 2px #0002}.off .ex2 span{color:#bbb}.off .ex2 .o{color:#999}
.bg2{border-radius:14px;height:25px;line-height:23px;padding:0 9px;font-size:11.500px;font-weight:700;border:1px solid;display:inline-flex;align-items:center;gap:4px;flex:none}
.ef{display:flex;align-items:center;margin-top:14px;font-size:13px}.b3{height:33px;border:1px solid #999;border-radius:4px;padding:0 9px;display:inline-flex;align-items:center;background:#fff;font-size:12.800px;white-space:nowrap;flex:none}.b3.d{color:#aaa;border-color:#ccc}.b3.p{background:#4169f0;border-color:#2c4fc4;color:#fff;font-weight:600;margin-left:auto}.b3.p.d{background:#b0c0f9;border-color:#a5b5ee;color:#fff}
.b3.s{height:27px;font-size:12px;padding:0 8px}.dw{background:#fff;border:1px solid #e2e2e2;border-radius:6px;margin-top:9px;padding:13px 13px 13px}
.rd{width:18px;height:18px;border-radius:10px;border:1px solid #888;background:#fff;display:inline-block;flex:none}.rd.on{border:5.500px solid #4169e1;box-shadow:0 0 0 .5px #2c4fc4}
.nb{border:1px solid #999;border-radius:5px;width:46px;height:31px;display:inline-flex;align-items:center;justify-content:center;background:#fff;flex:none}
.tb{border:1px solid #bbb;border-radius:5px;background:#fff;font-size:12.500px;overflow:hidden}.tr{display:flex;align-items:center;min-height:38px;padding:0 10px;white-space:nowrap;border-top:1px solid #eee}.tr.h{background:#f7f8fa;font-weight:600;font-size:12px;min-height:34px}.tr>*{flex:none}.tr.g{color:#bbb}.tr.g .b3{color:#ccc;border-color:#ddd}
.ck{width:16px;height:16px;border:1px solid #aaa;border-radius:3px;background:#fff;display:inline-flex;align-items:center;justify-content:center}.ck.on{background:#4169e1;border-color:#4169e1}.g .ck{border-color:#ddd}
.sch{display:flex;gap:7px;padding:9px 9px}.sch .i2{flex:1;border:1px solid #999;border-radius:4px;height:33px;padding:0 10px;display:flex;align-items:center;color:#999;font-size:12.500px;background:#fff}
.ph{position:absolute;color:#fff;border-radius:14px;overflow:hidden;background:#fff}.ph .bgi{position:absolute;left:0;top:0;width:100%;display:block}.ph{color:#222}
.pp{position:absolute;left:17px;width:308px;background:#fff;border-radius:12px;text-align:center;color:#222;box-shadow:0 2px 10px #0003}.pp .x{position:absolute;right:16px;top:16px}
.sht{position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:12px 12px 0 0}.it{display:flex;align-items:center;height:76px;padding:0 14px 0 14px}.it img{width:58px;height:auto;margin-right:10px;flex:none}.it .m{flex:1;min-width:0;font-size:11.500px;color:#555;line-height:18px;white-space:nowrap}.it .m>*{overflow:hidden;text-overflow:ellipsis}.it .m b{display:block;color:#222;font-size:14px;line-height:21px}.it .m i{display:block;font-style:normal;color:#6468d0;font-weight:700;font-size:11px;line-height:15px}.it .j{background:#6468d0;color:#fff;border-radius:16px;font-weight:700;font-size:11px;line-height:31px;padding:0 9px;margin-left:6px;flex:none;min-width:52px;text-align:center}.it.w .j{background:#afb1ea}.it.z .m,.it.z img{opacity:.45}
.fld{border:1px solid #ddd;border-radius:8px;height:41px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;font-size:13px;text-align:left}.xx{width:14px;height:14px;border-radius:7px;background:#c4c4c4;color:#fff;font:700 10px/13px Inter;text-align:center}
.lt{position:absolute;background:#f6f7ff;border:1.500px solid #4a5af0;border-radius:22px}
.md{background:#fff;border-radius:12px;position:absolute}.md h3{font-size:20px}
.ct{position:absolute;background:#fff;border-radius:8px;overflow:hidden}.cb{background:#fff;border:1px solid #dfe3e8;border-radius:9px;padding:5px 9px;font-size:12px;display:inline-block;line-height:17px;white-space:nowrap}.cb u{text-decoration:none;color:#777;margin-right:7px}.cb.m u{color:#5b62d8}
'''
# ---------- 공용 ----------
def lb(v,x,y,z=22,h=58,pad=34):return f'<div class="lb" style="left:{x}px;top:{y}px;font-size:{z}px;height:{h}px;padding:0 {pad}px;border-radius:{h}px">{v}</div>'
LC=lambda x,y,**k:lb(t('Live Console','ライブコンソール'),x,y,**k);PL=lambda x,y,**k:lb(t('Player','プレイヤー'),x,y,**k)
KIND={'buy':(('Purchase Verification','購入認証'),'#f26a1b','#fff1e8'),'lot':(('Lottery','宝くじ'),'#46a016','#eefbe6'),'quiz':(('Quiz','クイズ'),'#2f6fe8','#e8f1ff'),'tquiz':(('Time Quiz','タイムクイズ'),'#2f6fe8','#e8f1ff'),'msg':(('Message','メッセージ'),'#5b4de0','#eeecff'),'tvote':(('Time Voting','タイム投票'),'#1fa53a','#e6faea')}
def bdg(k):n,c,b=KIND[k];return f'<span class="bg2" style="color:{c};background:{b};border-color:{c}55">{ic(TM,13,c,2.4) if k[0]=="t" else ""}{t(*n)}</span>'
Q=lambda:t("You can get daily allowance with 'Daily Pocket Money'.",'「毎日おこづかい」でデイリーおこづかいがもらえる。')
B1=lambda:t('Free gift with purchase','購入認証でプレゼント')+' 🎁';B2=lambda n:t(f'Purchase Verification #{n}',f'購入認証{n}回目')+' 🎁'
LT=lambda:t('Lucky Lottery','ラッキー宝くじに挑戦！')+' 🍀';TU=lambda:t('Today is Tuesday.','今日は火曜日です。')
S=dict(start=('Event Start','イベント開始'),close=('Event Participation Closed','イベント参加締切'),ans=('Correct Answer Announcement','正解発表'),win=('Winner Announcement','当選者発表'),end=('Event End','イベント終了'),res=('Results announcement','結果発表'))
def card(k,title,btn,on=1,up=0,body='',ans=None,msg='',stop=1,exp=1,c='',chev=1):
    stop=1 if btn=='start' else -1
    if not msg:msg=EM() if btn=='ans' or btn=='win' and k in('buy','lot','msg') else ''
    e=f'<span class="ex2"><span class="{"o" if exp else ""}">{t("Exposure","露出")}</span><span class="{"" if exp else "o"}">{t("Non-exposure","非露出")}</span></span>'
    lp=f'<span style="font-size:11px;color:#555;border-right:1px solid #aaa;padding-right:6px;line-height:13px">{t("Participate in<br>purchase verification","購入認証に参加")}</span>' if k=='lot' else ''
    a=f'<div class="r" style="font-size:13px;margin:10px 9px -2px;gap:16px;font-weight:600">{t("Correct Answer","正解")}<span>{ans}</span></div>' if ans else ''
    b=f'<span class="b3 p pb {"" if on else "d"}">{t(*S[btn])}</span>' if btn else ''
    return f'<div class="ec {c} {"off" if stop<0 else ""}"><div class="et">{e}{bdg(k)}{lp}<b style="flex:1">{title}</b>{f"<span class=ch style=display:flex>{ic(UP if up else DN,18,chr(35)+str(333),2)}</span>" if chev else ""}</div>{a}{body}<div class="ef"><span class="b3 {"" if stop>0 else "d"}">{t("Event Stop","イベント中断")}</span><span style="color:#f04438;margin:0 8px;flex:1;font-size:{t(11.6,12.2)}px;line-height:15px">{msg}</span>{b}</div></div>'
def stt(k,n):
    v,d,b=dict(on=(('In Progress','進行中'),'#ff2b2b','#1a1a1a'),wait=(('Waiting','待機中'),'#52e000','#808080'),end=(('Ended','終了しました'),'','#1a1a1a'))[k]
    return f'<div><span class="st s_{k}" style="background:{b}">{f"<i style=background:{d}></i>" if d else ""}{t(*v)}<span>{n}</span></span></div>'
def tabs():return f'<div class="tabs"><span style="padding:0 20px;border-bottom:2.500px solid #1a1a1a">{t("Event","イベント")}</span><span style="padding:0 20px;color:#aaa">{t("Reward","リワード")}</span><span style="position:absolute;right:20px;top:4px">{ic(X,18,"#222")}</span></div>'
def dl(gap=0):return f'<div class="r" style="justify-content:flex-end;gap:7px;padding-top:15px;margin-bottom:{gap}px"><span class="b3 dlb" style="gap:6px">{XL}{t("Participant Download","参加者のダウンロード")}</span><span class="b3" style="gap:6px">{ic(EXT,14,"#222")}{t("Operation Guide","操作ガイド")}</span></div>'
def evp(b):return tabs()+f'<div style="padding:0 19px">{dl()}{b}</div>'
def three(a,b,c):
    o=''
    for k,v in(('on',a),('wait',b),('end',c)):
        if v:o+=stt(k,1)+v
    return o
SRCH=lambda b='',v='':f'<div class="sch"><span class="i2" style="{"color:#222" if v else ""}">{v or t("Please enter your nickname.","ニックネームを入力してください。")}</span><span class="b3">{t("Confirm","確認")}</span>{b}</div>'
N3=lambda:(t('Kindapple','やさしいりんご'),t('Applelover','りんご好き'),t('Peach','もも'))
PR=lambda:[(N3()[0],3,'10234567'),(N3()[0],3,'10987654'),(N3()[0],3,'11002233'),(N3()[1],1,'10555555'),(N3()[2],2,'10777777'),(N3()[2],2,'10888888')]
tm=lambda n:t(f'{n} time' if n==1 else f'{n} times',f'{n}回')
W=lambda w,v,s='':f'<span style="width:{w}px;{s}">{v}</span>'
WN=lambda:f'<span class="b3 s wb" style="margin-left:auto">{t("Winner","当選")}</span>'
SEL=lambda on=0,c='':f'<span class="b3 slw {c} {"" if on else "d"}" style="{"color:#4169e1;border-color:#4169e1;font-weight:600" if on else ""}">{t("Select Win","選択当選")}</span>'
def ptab(rows,gray=(),ck=(),sel=0,sc='',h=0):
    o=f'<div class="tr h hh">{W(26,"<span class=ck></span>")}{W(118,t("Nickname","ニックネーム"))}<span class="r" style="width:{t(168,100)}px">{t("Number of participations","参加回数")}{UD}</span>{t("Purchase verification information","購入認証情報")}</div>'
    for i,(n,c,k) in enumerate(rows):
        on=i in ck;o+=f'<div class="tr {"g" if i in gray else ""}">{W(26,f"<span class=~ck {chr(111)+chr(110) if on else str()}~>{ic(CK,12,chr(35)+str(chr(102)*3),3) if on else str()}</span>".replace("~",chr(34)))}{W(118,n)}{W(t(168,100),tm(c))}KR261126-{k}{WN()}</div>'
    return f'<div class="tb pt" style="margin-top:8px;{f"height:{h}px" if h else ""}">{SRCH(SEL(sel,sc))}{o}</div>'
MAN=lambda:f'<span class="man" style="color:#4169e1;font-weight:600;margin-left:5px;font-size:12px">{t("Manual","手動")}</span>'
CD=lambda cp=1:'<span class="r" style="margin-left:auto;gap:5px">'+(f'<span class="b3 s">{t("Copy","コピー")}</span>' if cp else '')+f'<span class="b3 s">{t("Delete","削除")}</span></span>'
def wtab(rows,lot=0,h=0,srch=1,empty=''):  # rows: 이름,횟수,번호,결과,수동
    a=t(112,122) if lot else t(130,140);b=t(98 if lot else 162,80);c=t(84,78)
    o=f'<div class="tr h">{W(a,t("Nickname","ニックネーム"))}<span class="r" style="width:{b}px">{t("Participations" if lot else "Number of participations","参加回数")}{UD}</span>{W(c,t("Lottery results","宝くじ結果")) if lot else ""}{t("Verification info" if lot else "Purchase verification information","購入認証情報")}</div>'
    for n,k,v,r,m in rows:o+=f'<div class="tr">{W(a,n+(MAN() if m else ""))}{W(b,tm(k))}{W(c,r) if lot else ""}KR261126-{v}{CD()}</div>'
    if empty:o+=f'<div style="text-align:center;color:#999;padding:28px 0;font-size:12.500px;border-top:1px solid #eee">{empty}</div>'
    return f'<div class="tb wt {"ltb" if lot else ""}" style="{f"height:{h}px" if h else ""}">{SRCH() if srch else ""}{o}</div>'
def whead(cp=1,m=14):return f'<div class="r" style="margin:{m}px 0 8px;gap:6px"><b style="font-size:13.500px">{t("Winner List","当選者リスト")}</b>{H(16)}<span style="flex:1"></span>'+(f'<span class="b3">{t("Copy All","フルコピー")}</span>' if cp else '')+f'<span class="b3">{t("Reset","初期化")}</span></div>'
def draw(n=3,cnt=3,ent=6,op=1,tail='',lot=None,dr=1,pt=''):
    f=t(11,12.8);z=f'font-size:{f}px;gap:{t(4.5,6)}px;white-space:nowrap'
    top=f'<div class="r" style="gap:6px"><b style="font-size:13.500px">{t("Winner Draw","当選者抽選")}</b>{H(16)}<span style="margin-left:auto;font-size:11.500px;color:#555">*{t("Exclude Previous Winners","以前の当選者を除外")}</span></div><div style="font-size:{t(10.6,11.4) if not lot else 11.4}px;color:#555;margin:9px 0 11px;white-space:nowrap">'
    if lot:
        top+=t('The number of winners can be freely changed until the winners are announced.','当選者発表まで、当選者は自由に変更することができます。')+f'</div><div class="r" style="{z}">{t("Lottery method","抽選方式")}<span class="rd on"></span>{t("Random","ランダム")}<span class="b3" style="margin-left:auto">{t("Save","保存")}</span></div>'
        w=t(76,54);top+=f'<div class="tb lt2" style="margin-top:9px"><div class="tr h">{W(w,t("Category","区分"))}<span style="flex:1">{t("Guide Title","ガイドタイトル")}</span>{W(128,t("Number of winners","当選者"))}</div>'+''.join(f'<div class="tr" style="min-height:43px">{W(w,a)}<span style="flex:1">🎉 {b}</span><span class="r" style="width:128px;gap:6px"><span class="nb">{c}</span>{t("Persons","名")}</span></div>' for a,b,c in lot)+'</div>'
    else:top+=t('The number of winners and the drawing method can be freely changed before the winners are announced.','当選者発表まで、当選者と抽選方式を自由に変更できます。')+f'</div><div class="r" style="{z}">{t("Number of winners","当選者数")}<span class="rd"></span>{t("All","全体")}<span class="rd on" style="margin-left:4px"></span>{t("Random","ランダム")}<span class="nb">{n}</span>{t("Persons","名")}<span class="rd" style="margin-left:4px"></span>{t("First Come, First Served","先着順")}<span class="b3 svb" style="margin-left:auto">{t("Save","保存")}</span></div>'
    e=f'<span style="color:#777;font-size:11.500px">{t(f"(Entry Count {ent})",f"（参加{ent}件）")}</span>' if ent else ''
    pr=f'<div class="r prow" style="margin-top:12px;gap:7px"><div class="r evr" style="flex:1;background:#fafafa;border:1px solid #e0e0e0;border-radius:5px;height:35px;padding:0 9px;gap:6px;font-size:12.800px;white-space:nowrap">{t("Event Participant","イベント参加者")}{H(16)}<span class="bdg" style="font-size:12.500px">{t(f"{cnt} people",f"{cnt}人") if ent else cnt}</span>{e}<span style="margin-left:auto;display:flex">{ic(UP if op else DN,17,"#333",2)}</span></div><span class="b3 dbtn {"" if dr else "d"}" style="height:35px">{t("Winner Draw","当選者抽選")}</span></div>'
    return f'<div class="dw"><div class="dtop">{top}{pr}</div>{pt}{tail}</div>'
E5=lambda n,k=None:''.join(f'<div class="tr">{W(200,a)}{b}{WN()}</div>' for a,b in n)
def stab(rows,h=0,v='',w=1):  # 퀴즈·투표처럼 닉네임만 있는 목록. w=1 참여자, 0 당첨자
    cb=W(26,'<span class="ck"></span>') if w else ''
    o=f'<div class="tr h hh">{cb}{W(210,t("Nickname","ニックネーム"))}</div>'
    for r in rows:o+=f'<div class="tr {r[2] if len(r)>2 else ""}">{cb}{W(210,r[0]+(MAN() if r[1] else ""))}{WN() if w else CD()}</div>'
    return f'<div class="tb {"pt" if w else "wt"}" style="margin-top:8px;{f"height:{h}px" if h else ""}">{SRCH(SEL() if w else "",v)}{o}</div>'
VW=lambda n:[(t(f'Viewer {i}',f'参加者{i}'),0) for i in range(1,n+1)]
# ---------- 플레이어 ----------
IC=lambda n:'file://'+AS+n+'.png'
def green(ico='',dim=0):
    if P.L=='ko':im=Image.open(AS+'ko/green.png').convert('RGB').resize((512,910),Image.LANCZOS);p=im.load()
    else:
        im=Image.open(R+f'live-scheduling-event/{P.L}/25.png').convert('RGB').crop((150,64,662,974));p=im.load()
        for y in range(116,138):
            for x in range(484,512):p[x,y]=p[x,y-22]
    if ico:
        k=Image.open(AS+f'p_{ico}.png');k=k.resize((round(k.width*1.04),round(k.height*1.04)),Image.LANCZOS)
        q=im.crop((398,72,512,176)).resize((114,104));u=im.crop((300,72,414,176)).filter(ImageFilter.GaussianBlur(6))
        for yy in range(104):  # 선물 아이콘 자리를 양옆 색으로 이어 그림
            a,b=p[400,72+yy],p[508,72+yy]
            for xx in range(400,508):f=(xx-400)/108;p[xx,72+yy]=tuple(round(a[i]*(1-f)+b[i]*f) for i in range(3))
        m=Image.new('L',k.size,0);ImageDraw.Draw(m).rectangle([9,9,k.width-10,k.height-10],fill=255);im.paste(k,(407,80),m.filter(ImageFilter.GaussianBlur(5)))
    return data(im,94)
def face(i=0):
    if P.L=='ko':return data(Image.open(AS+'ko/face.png'),94)
    x=(51,586,1120)[i];im=Image.open(R+f'live-scheduling-event/{P.L}/05.png').convert('RGB').crop((x+1,102,x+349,858));return data(im,94)
def ph(k,x,y,w,inner='',dim=0,ico='',c=''):
    hh=608 if k=='g' else 743;s=green(ico) if k=='g' else face(2 if k=='s' else 0);bd='' if k=='g' and not dim else 'box-shadow:0 0 0 1.500px #d5d8de;'
    return f'<div class="a {c}" style="left:{x}px;top:{y}px"><div class="ph" style="position:relative;width:342px;height:{hh}px;zoom:{w/342};border-radius:{14 if k=="g" else 26}px;{bd}"><img class="bgi" src="{s}">{"<div class=a style=inset:0;background:#0008></div>" if dim else ""}{inner}</div></div>'
def it(im,tag,n,d,j,f='',c=''):return f'<div class="it {f} {c}"><img src="{IC("t_"+im) if im!="lucky" else IC("lucky")}"><div class="m"><i>{tag}</i><b{' style="white-space:normal;line-height:16px;font-size:'+('11.6' if 'Cheer' in n else '13')+'px;margin:1px 0"' if P.L=='en' and len(j)>10 else ''}>{n}</b><div>{d}</div></div><span class="j">{j}</span></div>'
def sht(top,items,big=0,info=0):
    inf=f'<div class="r" style="margin:10px 14px 2px;background:#f4f4f4;border-radius:7px;height:36px;padding:0 11px;justify-content:space-between;font-weight:700;font-size:12px">{t("Event Information","イベント案内")}{ic("<path d=~M9 5L16 12L9 19~/>".replace("~",chr(34)),14,"#444",2)}</div>' if info else ''
    return f'<div class="a" style="left:50%;margin-left:-24px;top:{top-13}px;width:48px;height:5px;border-radius:3px;background:#eee"></div><div class="sht" style="top:{top}px"><div class="r" style="height:47px;border-bottom:1px solid #e8e8e8;padding:0 17px;justify-content:space-between;font-weight:700;font-size:14.500px">{t("Live Event","ライブイベント")}{ic(X,15,"#333",1.600)}</div>{inf}<div style="padding-top:8px">{items}</div></div>'
wn=lambda n:t(f'{n} winners',f'抽選{n}名')
JN=lambda:t('Join','参加する');JD=lambda:t('Joined','参加完了');CL=lambda:t('Closed','参加締切');RS=lambda:t('Results','結果を見る');AG=lambda:t('Join again','追加参加')
CF=lambda:t('Free coffee coupon','コーヒークーポン贈呈')
IQ=lambda n,j,f='',c='':it('quiz',wn(5),f'QUIZ TIME #{n}',CF(),j,f,c)
IB=lambda n,j,f='',c='':it('buy',wn(5),t(f'Purchase Verification #{n}',f'購入認証イベント{n}回目'),CF(),j,f,c)
XB=f'<span class="x">{ic(X,14,"#444",1.700)}</span>'
def pp(top,b,foot='',x=XB,c='',st=''):
    f=''.join(f'<span style="flex:1">{v}</span>' for v in foot) if foot else ''
    return f'<div class="pp {c}" style="top:{top}px;{st}">{x}{b}'+(f'<div style="display:flex;border-top:1px solid #e6e6e6;line-height:51px;font-weight:700;font-size:13.500px">{f}</div>' if foot else '')+'</div>'
def res(win,top=207,code=0):
    a,b,c=(('🎉 '+t('Congratulations!','おめでとうございます！')),t("You've won the event",'イベントに当選しました')+' 🎁',t('Confirm','確認')) if win else (('😢 '+t('Better luck next time','また次の機会に')),t('Look forward to the next event','次のイベントもお楽しみに')+' 🎈',t('Close','閉じる'))
    k=f'<div style="background:#f5f5f5;border-radius:7px;margin:18px 16px 0;padding:9px;font-size:{t(9.6,9.6)}px;color:#555;white-space:nowrap">{t("Canceled purchases after joining are not eligible to win.","参加後に購入をキャンセルした場合は対象外です。")}</div><div style="font-size:11px;color:#777;margin-top:13px">*{t("Winning Code","当選コード")} : J2A6NS</div>' if code else ''
    return pp(top,f'<div style="padding:66px 10px 0;font-weight:700;font-size:15px">{a}</div><div style="font-size:12.500px;color:#777;margin-top:11px">{b}</div>{k}<div style="font-weight:700;font-size:13.500px;padding:{30 if not code else 24}px 0 20px">{c}</div>')
GD=lambda:t('Find your order number in<br>My Page &gt; Orders &amp; Shipping.','注文番号はマイページ＞注文・配送照会で<br>確認できます。')
fl=lambda v,x=1,g=0:f'<div class="fld" style="{"background:#f3f3f3;color:#aaa" if g else ""}">{v}{"<span class=xx>×</span>" if x else ""}</div>'
def reg(v,l,b='',mn='',q=1):return f'<div class="r" style="background:#f4f4f4;border-radius:8px;margin-top:14px;padding:11px 14px;justify-content:space-between;text-align:left;font-size:12px;color:#666"><div>{l}<div style="color:#222;font-size:13px;margin-top:11px">1111</div></div><div style="display:flex;flex-direction:column;align-items:flex-end;gap:7px;justify-content:flex-end;height:46px">{b}<span style="border:1px solid #ddd;border-radius:5px;background:#fff;color:#222;font-weight:700;font-size:11.500px;padding:6px 11px">{t("Edit","編集")}</span></div></div>'
VI=lambda n:t(f'{n} verified item'+('s' if n>1 else ''),f'参加した認証情報{n}件')
def inp(top,v,head,sub,ex='',c='',badge=''):
    return pp(top,f'<div class="r" style="justify-content:center;gap:7px;font-weight:700;font-size:15.500px;padding-top:17px">{head}{badge}</div><div style="padding:19px 19px 20px"><div style="font-weight:600;font-size:12.500px;margin-bottom:12px">{sub}</div>{fl(v)}<div style="text-align:left;font-size:10.800px;color:#777;line-height:14px;margin-top:10px">{GD()}</div>{ex}</div>',[t('Cancel','キャンセル'),t('Register','登録')],c=c)
def done(top,n,lot=0,c=''):
    h,a,b,m,l=((t('Lottery Entry Complete!','ラッキー宝くじ応募完了！'),t("You've entered the lottery!",'ラッキー宝くじに応募しました！'),t(f'You have entered {n} time.',f'合計{n}回応募しました。'),t('Have another purchase? Enter again!','他の購入があれば追加で応募できます！'),t('1 submitted verification piece','応募した認証情報1件')) if lot else (t('Verification Complete','購入認証 参加完了'),t('Participation complete!','参加完了！'),t(f'You have joined {n} time'+('s.' if n>1 else '.'),f'合計{n}回参加しました。'),t('Have another purchase? Join again!','他の購入があれば追加で参加できます！'),VI(n)))
    e='🍀' if lot else '🧾'
    return pp(top,f'<div style="font-weight:700;font-size:{t(13.2 if lot else 15.5,14.5)}px;padding-top:17px;white-space:nowrap">{e} {h} {e}</div><img src="{IC("lucky" if lot else "cart")}" style="height:118px;margin-top:22px"><div style="font-weight:700;font-size:14.500px;margin-top:16px">{a}</div><div style="font-weight:700;font-size:12.500px;margin-top:13px">{b}</div><div style="font-size:12px;color:#777;margin-top:6px">{m}</div><div style="padding:0 19px 20px">{reg(1,l,ic(DN,14,"#888",1.600) if n>1 else "")}{f"<div style=font-size:10.500px;color:#888;margin-top:12px>{LATE()}</div>" if lot else ""}</div>',[t('Confirm','確認')],c=c)
LATE=lambda:t('Results can be checked after the announcement.','当選結果は発表後に確認できます。')
def toast(b,v):return f'<div class="a r" style="left:13px;bottom:{b}px;background:#5d6165;color:#c9cbcd;border-radius:4px;height:24px;padding:0 7px;font-size:11.500px;gap:5px;white-space:nowrap">{v}</div>'
# ---------- 콘솔 틀 ----------
def frame(x,y,w,h,z,html,px,pw,on=None,crop=(925,172,1396,852)):
    im=intro().crop(crop);sw=max(34,w*.095)
    k=(h-20)/im.height;zz=pw/600
    return f'<div class="fr" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img class="a" src="{data(im,94)}" style="left:8px;top:8px;height:{h-20}px"><div class="a" style="right:0;top:0;bottom:0;width:{sw+4}px;background:#fff"></div></div>'+panel(html,px,y+10,(h-22)/zz,zz)+f'<div class="a" style="left:{x+w-sw-1}px;top:{y}px;width:{sw}px;height:{h}px">'+''.join(f'<div class="a s_{n}" style="left:50%;top:{(.045+.0785*i)*h*.95}px;transform:translate(-50%,0);display:flex">{sy(n,sw*.44,"#3479ff" if n==on else "#444")}</div>' for i,n in enumerate(P.SB))+'</div>'
RD="'border-style:dashed;box-shadow:none;border-width:2.500px'"
D="{d:1,w:2.5,s:7}"
def quizc(btn='win',on=1,**k):return card('quiz',Q(),btn,on,1 if 'body' in k else 0,ans='X' if 'body' in k else None,**k)
ENDQ=lambda:card('tquiz',TU(),None,stop=-1,exp=0)
def e1():
    s=''.join(f'<div class="a" style="left:27px;width:36px;top:{y}px;display:flex;justify-content:center">{sy(n,20,"#444")}</div>' for n,y in(('megaphone',14),('image',60),('coupon',104),('setting',184)))
    return 76,230,1,f'<div class="a" style="left:27px;top:2px;width:36px;height:222px;background:#fff;border-radius:6px;box-shadow:0 1px 5px #0019ff22"></div>{s}<div class="rg" style="left:16px;top:133px;width:44px;height:44px;border-radius:9px;background:#fff;border-width:2px;display:flex;align-items:center;justify-content:center">{sy("gift",25,"#333")}</div>',''
def e2():
    L=evp(three(quizc(),card('buy',B1(),'start',c='c2'),ENDQ()))
    Rr=evp(stt('on',1)+quizc(body=draw(5,213,0,1,whead()+stab([(t('Strawberry Choco','いちごチョコ'),1)],w=0),pt=stab(VW(3)))))
    return 1520,954,2,frame(105,151,706,734,.82,L,262,500,'gift')+panel(Rr,872,148,735/.83,.83)+lb(t('Event list','イベント一覧'),459,99,h=66,z=23,pad=40)+lb(t('Event details','イベント詳細'),1130,99,h=66,z=23,pad=40),f"for(const s of ['.s_on','.s_wait','.s_end'])ring(s,5,30,{RD});ring('.fr ~ div .s_gift',13,10);const a=q('.s_on');call('{t('Event status','イベント状態')}',a.l-10,a.y,'rt',22,58);const u=(b,x)=>{{call('{t('Event modal button','イベントモーダルボタン')}',x,b.b+78,'d',22,56);const e=[...document.querySelectorAll('.cl')].pop();e.classList.remove('d');e.classList.add('up')}};u(q('.pb'),q('.pb').x-60);u(q('#pn:last-of-type .dbtn'),q('.dbtn').x-10)"
def tpl(L,sheet,cx,ring,ico='',on=1,k='g'):  # 이벤트 창 → 플레이어 이벤트 목록
    return 1520,1150,2,LC(425,104,h=66,z=24,pad=40)+PL(1143,104,h=66,z=24,pad=40)+panel(L,125,160,928,1)+ph('g',880,160,525,sheet,1,ico),f"const b=q('.go .pb');hand(b.x+8,b.y+2,56);const r=q('{ring}');line([[b.r+4,b.y],[802,b.y],[802,r.y],[r.l-14,r.y]],'r',{D});ring('{ring}',2,12,{RD})"
def e3():
    L=evp(three(card('buy',B1(),'close'),quizc('start',c='go'),ENDQ()));cap=lambda x,v:f'<div class="a" style="left:{x}px;top:768px;width:318px;text-align:center;font-weight:700;font-size:20px">•&nbsp; {v}</div>'
    return 1520,858,2,LC(370,99,h=66,z=24,pad=40)+PL(1057,99,h=66,z=24,pad=40)+frame(134,170,476,596,.63,L,175,378,'gift')+ph('g',712,174,318,sht(272,IQ(2,JD(),'w','hit')+IQ(1,JD(),'w')+IB(2,JD(),'w')),1)+ph('g',1078,174,318,sht(272,IQ(1,JD(),'w')+IB(2,JD(),'w')),1)+cap(712,t('Exposure','露出'))+cap(1078,t('Non-exposure','非露出')),f"const a=q('.go .ex2'),h=q('.hit');ring('.go .ex2',4,6,{RD});ring('.hit',-2,10,{RD});hand(a.l+6,a.y+2,50);line([[a.r+6,a.b+10],[652,a.b+10],[652,h.y],[h.l-14,h.y]],'r',{D})"
def e4():
    c=quizc(on=0);o=quizc(on=0,body=draw(5,213,0,1,pt=stab(VW(7))),c='big')
    return 1520,860,2,box(c.replace('ec ','ec sm '),62,74,1,'',f'width:640px')+box(o,803,74,1.04,'','width:640px'),f"const a=q('.sm .ch'),b=q('.big .dtop');ring('.sm .ch',11,8,{RD});hand(a.x+10,a.y+12,50);line([[a.r+22,a.y],[790,a.y]],'r',{D});ring('.big .dtop',10,12,{RD});const s=q('.svb');hand(s.x+14,s.y+4,50)"
def pinc(n,x,y):return f'<div class="lb" style="left:{x}px;top:{y}px;width:35px;height:35px;border-radius:18px;font:700 17px Inter">{n}</div>'
def e5():
    a=toast(70,t('Saucelover joined the event! 😎','ソースラバーさん、イベント参加完了！ 😎'));a2=a+toast(99,t('Saucelover joined the event! 😎','ソースラバーさん、イベント参加完了！ 😎'))
    p1=inp(214,'2222',t('Purchase Verification Event','購入認証イベント'),t('Enter info from another purchase.','別の購入の認証情報を入力してください。'),reg(1,VI(1)))
    s='text-align:left;font-size:11.200px;color:#777;margin:0 0 7px'
    p3=pp(228,f'<div style="font-weight:700;font-size:15.500px;padding-top:17px">{t("Edit Verification Info","認証情報の編集")}</div><div style="padding:21px 19px 20px"><div style="{s}">{t("Verified info","参加した認証情報")}</div>{fl("1111",0,1)}<div style="{s};margin-top:13px"><b>{t("New info","編集する認証情報")}</b>&nbsp; {t("Your count stays the same.","参加回数は変わりません。")}</div>{fl("1112")}<div style="text-align:left;font-size:10.800px;color:#777;line-height:14px;margin-top:10px">{GD()}</div></div>',[t('Cancel','キャンセル'),t('Edit','編集')])
    return 1520,1059,2,''.join(pinc(i+1,x,80)+ph('f',x-202,122,404,b) for i,(x,b) in enumerate(((263,a+p1),(760,a2+done(156,2)),(1257,a2+p3)))),''
def e6():
    L=evp(three(quizc(),card('buy',B1(),'start',c='go'),ENDQ()));s=lambda j:sht(333,it('buy',wn(10),t('Purchase Verification','購入認証イベント'),t('Mobile gift card','モバイル商品券'),j))
    P1=inp(0,'1111',t('Purchase Verification Event','購入認証イベント'),t('Join once for each purchase!','購入1件ごとに1回参加できます！'),c='q1')
    f=lambda h,x,y:f'<div class="a" style="left:{x}px;top:{y}px;width:342px;zoom:1"><div style="zoom:.77;position:relative">{h}</div></div>'
    return 1520,804,2,LC(229,45,h=62,z=23,pad=38)+PL(1018,45,h=62,z=23,pad=38)+frame(12,104,440,554,.6,L,50,360,'gift')+ph('s',550,142,289,s(JN()),c='h1')+f(P1,885,150)+f(done(0,1,c='q2'),885,380)+ph('s',1195,142,289,s(AG()),c='h2'),f"const b=q('.go .pb');ring('.go .pb',4,6,{RD});hand(b.x+6,b.y+4,46);line([[458,b.y],[542,b.y]],'r',{D});const a=q('.q1'),c=q('.q2'),j=q('.h1 .j'),k=q('.h2 .it');line([[a.x,a.b+3],[a.x,c.t-3]],'d',{{w:2.5,s:7}});line([[845,j.y],[a.l-5,j.y]],'r',{{w:2.5,s:7}});line([[a.r+5,k.b+18],[1190,k.b+18]],'r',{{w:2.5,s:7}})"
BC=lambda n,b,on=1,c='':card('buy',B2(n),b,on,c=c)
def e7():return tpl(evp(three(BC(3,'close',c='go'),BC(4,'start'),BC(1,None))),sht(272,IB(3,JD(),'w','hit')+IB(2,CL(),'w z')+IB(1,RS(),'w z')),0,'.hit')
G1=lambda:t('Mobile gift card $30','モバイル商品券 3,000円')
EM=lambda:t('The event has ended, please proceed with winner draw.','イベントが終了しました。当選者抽選を進めてください。')
def e8():
    c=card('buy',G1(),'win',0,1,body=draw(3,3,6,1,pt=ptab(PR(),h=0)),msg=EM(),stop=-1)
    return 760,870,2,'<div class="a" style="inset:0;background:#f0f1f4"></div>'+f'<div class="a" style="left:42px;top:42px;width:676px;bottom:42px;background:#fff;border-radius:16px;padding:10px 24px">{dl(12)}<div style="zoom:1.07">{c}</div></div>',''
def e9():return 760,472,2,'<div class="a" style="inset:0;background:#f0f1f4"></div>'+f'<div class="a" style="left:42px;top:42px;width:676px;bottom:42px;background:#fff;border-radius:16px;padding:22px 26px"><div style="zoom:1.08">{ptab(PR()[1:],(0,1))}</div></div>',''
def st2(x,y,v):return f'<div class="a" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%);background:#fff;border-radius:24px;padding:8px 18px;color:#0019ff;font-weight:700;font-size:17px">{v}</div>'
load='<div style="display:flex;gap:9px;justify-content:center;padding:52px">'+''.join(f'<i style="width:11px;height:11px;border-radius:6px;background:#0019ff;opacity:{o}"></i>' for o in(1,.75,.5))+'</div>'
ar=lambda x,y,h:f'<svg class="a" style="left:{x-14}px;top:{y}px" width="28" height="{h}"><defs><linearGradient id="g{y}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0019ff" stop-opacity="0"/><stop offset="1" stop-color="#0019ff"/></linearGradient></defs><rect x="11" width="6" height="{h-20}" fill="url(#g{y})"/><path d="M1 {h-22}H27L14 {h}Z" fill="#0019ff"/></svg>'
lo=lambda x,y,w,h:f'<div class="lt" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'
CDL=lambda:[(t('Strawberry Choco','いちごチョコ'),0),(t('Sweet Macaron','スイートマカロン'),0),(t('Ice Cream','アイスクリーム'),0)]
def e10():
    one=quizc(body=draw(3,213,0,0),c='k1',on=0);two=quizc(body=draw(3,213,0,0,whead()+stab(CDL(),w=0)),c='k2')
    b=lambda h,x:f'<div class="a" style="left:{x}px;top:190px"><div style="width:600px;zoom:.83">{h}</div></div>'
    return 1520,1780,2,lo(140,60,1240,600)+lo(140,752,1240,1000)+LC(760,122)+b(one,170)+b(two,852)+ar(760,664,86)+PL(760,818)+ph('g',290,872,400,res(1))+ph('g',834,872,400,res(0))+lb(t('Winner','当選者'),490,1625,h=50,z=21,pad=20)+lb(t('Non-winner','非当選者'),1034,1625,h=50,z=21,pad=20)+'<style>.lt:nth-of-type(2){height:925px!important}</style>',f"for(const [k,s] of [['.k1','.dbtn'],['.k2','.pb']]){{const b=q(k+' '+s);ring(k+' '+s,6,7);hand(b.x+22,b.y+6,54)}}const a=q('.k1 .dbtn'),c=q('.k2');line([[a.x,a.b+58],[a.x,a.b+100],[c.l-10,a.b+100]].map((p,i)=>i?p:[a.x,a.b+12]),'r',{D})"
def mod(x,y,w,title,b,foot,z=1):return f'<div class="a" style="left:{x}px;top:{y}px"><div class="md" style="position:relative;width:{w}px;zoom:{z};border:1px solid #ddd;box-shadow:0 3px 14px #0002;padding:24px 26px 22px"><div class="r" style="justify-content:space-between;font-size:20px;font-weight:700;margin-bottom:18px">{title}{ic(X,18,"#333",1.800)}</div>{b}<div class="sv2" style="text-align:right;font-weight:700;font-size:16px;margin-top:34px;padding-right:12px"><span>{foot}</span></div></div></div>'
def rt(rows,w=190):return f'<div class="tb" style="margin:10px 0 18px"><div class="tr h">{W(w,t("ID","ID"))}{t("Reason","理由")}</div>'+''.join(f'<div class="tr" style="min-height:44px;font-size:{t(12.4,12.6)}px;white-space:normal;line-height:16px;padding-top:5px;padding-bottom:5px">{W(w,a)}<span style="flex:1">{b}</span></div>' for a,b in rows)+'</div>'
def e11():
    b=f'<b style="font-size:14px">{t("Participants who selected multiple authentication details","複数の認証情報を選択した参加者")}</b>{rt([(N3()[0],t("You have selected 2 authentication records.","認証情報2件を選択しました。"))],200)}<div style="font-size:13px;line-height:19px">{t("Each participant can win only once. Please select only one entry from the participant above to proceed.","参加者1名につき1件のみ当選できます。上記参加者は1件のみ選択して進行してください。")}</div>'
    return 760,437,2,'<div class="a" style="inset:0;background:#f0f1f4"></div>'+mod(40,38,680,t('Manual winning','手動当選'),b,t('Confirm','確認')),''
def e12():
    pn=lambda h,x,y,H:panel(evp(h),x,y,H/.757,.757)
    dd=lambda **k:draw(3,213,0,**k)
    s1=stt('on',1)+quizc(on=0,body=dd(op=0),c='k1')+stt('wait',1)+BC(2,'start')+stt('end',1)+BC(1,None)
    s2=stt('on',1)+quizc(on=0,body=dd(op=1,pt=stab(VW(5))),c='k2')
    nm=t('Strawberry Choco','いちごチョコ')
    s3=stt('on',1)+quizc(body=dd(op=1,tail=whead()+stab([(nm,1,'hw')]+CDL()[1:],w=0),pt=stab([(nm,0)],v=nm)),c='k3')
    side=f'<div class="a k4" style="left:1060px;top:0"><div style="width:520px;zoom:.757"><div class="r" style="gap:7px"><div class="r" style="flex:1;background:#fafafa;border:1px solid #e0e0e0;border-radius:5px;height:35px;padding:0 9px;gap:6px;font-size:12.800px">{t("Event Participant","イベント参加者")}{H(16)}<span class="bdg">{t("3 people","3人")}</span><span style="color:#777;font-size:11.500px">{t("(Entry Count 6)","（参加6件）")}</span></div><span class="b3" style="height:35px">{t("Winner Draw","当選者抽選")}</span></div>{ptab(PR()[1:])}</div></div>'
    out='<svg class="a" width="1520" height="1822"><path d="M62 40H1458Q1480 40 1480 62V940Q1480 962 1458 962H600Q578 962 578 984V1750Q578 1772 556 1772H62Q40 1772 40 1750V62Q40 40 62 40Z" fill="#f6f7ff" stroke="#4a5af0" stroke-width="1.500"/></svg>'
    return 1520,1822,2,out+LC(760,92)+st2(309,172,'STEP 1')+st2(815,172,'STEP 2')+st2(309,990,'STEP 3')+pn(s1,82,206,730)+pn(s2,588,206,730)+side+pn(s3,82,1022,730)+lo(690,1022,790,750)+PL(1085,1078)+ph('g',750,1130,300,res(1))+ph('g',1120,1130,300,res(0))+lb(t('Winner','当選者'),900,1716,h=44,z=19,pad=18)+lb(t('Non-winner','非当選者'),1270,1716,h=44,z=19,pad=18),f"""const k4=document.querySelector('.k4'),p2=q('.k2 .prow');k4.style.top=p2.t+'px';ring('.k1 .evr',4,7,{RD});const a=q('.k1 .evr');hand(a.r-8,a.y+4,46);const t2=q('.k2 .pt'),s4=q('.k4');add(`<div class='rg' style='left:${{p2.l-8}}px;top:${{p2.t-8}}px;width:${{s4.r-p2.l+16}}px;height:${{t2.b-p2.t+16}}px;border-style:dashed;border-radius:12px;box-shadow:none;border-width:2.500px'></div>`);ring('.k2 .pt .hh',-2,5,{RD});ring('.k4 .hh',-2,5,{RD});const u=(s,v)=>{{const b=q(s);call(v,b.x,b.b+76,'d',19,50);const e=[...document.querySelectorAll('.cl')].pop();e.classList.remove('d');e.classList.add('up')}};u('.k2 .pt .hh','{t('Quiz','クイズ')}');u('.k4 .hh','{t('Purchase Verification','購入認証')}');const w=q('.k3 .wb'),x=q('.k3 .hw');ring('.k3 .hw',-1,5,{RD});hand(w.x+4,w.y+4,46);line([[w.r+6,w.y],[556,w.y],[556,x.y],[x.r+6,x.y]],'l',{D});const e=q('.k3 .pb');hand(e.x+10,e.y+4,46);line([[588,1400],[676,1400]],'r',{{w:5,s:12}})"""
def e13():return tpl(evp(three(quizc('end',c='go'),BC(2,'start'),BC(1,None))),sht(272,IQ(2,CL(),'w','hit')+IB(2,CL(),'w')+IB(1,CL(),'w z')),0,'.hit','quiz')
OB=lambda:f'<span class="bg2" style="color:#f26a1b;background:#fff1e8;border-color:#f8c8a8;font-size:10px;height:20px;line-height:18px">{t("Verified only","購入認証限定")}</span>'
LI=lambda j,f='',c='':it('lucky',t('Verified purchasers only','購入認証限定'),t('Try the Lucky Lottery!','ラッキー宝くじに挑戦！'),t('Only verified purchasers can enter','購入認証完了者のみ応募できます'),j,f,c)
def e14():
    a=toast(70,t('Saucelover entered the lottery! 🍀','ソースラバーさん、宝くじ応募完了！ 🍀'))
    return 1520,955,2,ph('s',61,30,408,sht(333,LI(JN())))+ph('f',556,30,408,toast(70,t('Saucelover joined the event! 😎','ソースラバーさん、イベント参加完了！ 😎'))+inp(254,'1111',t('Lucky Lottery','ラッキー宝くじ'),t('Enter once for each purchase!','購入1件ごとに1回応募できます！'),badge=OB()))+ph('f',1051,30,408,a+done(146,1,1)),''
def e15():
    L=evp(stt('on',1)+card('lot',LT(),'close',c='go'))
    return 1520,1316,2,LC(428,84,h=80,z=30,pad=46)+PL(1222,84,h=80,z=30,pad=46)+panel(L,62,172,330,1.2)+ph('s',967,163,510,sht(333,LI(CL(),'w','hit'))),f"const b=q('.go .pb');hand(b.x+8,b.y+4,60);const h=q('.hit');line([[b.r+5,b.y],[872,b.y],[872,h.y],[h.l-8,h.y]],'r',{D});ring('.hit',0,12)"
WR=lambda i:t(f'Congratulations on winning prize #{i}!',f'{i}等当選おめでとうございます！')
LR=lambda a:[(f'#{i+1}',WR(i+1),n) for i,n in enumerate(a)]
def lotflow(cnt):
    R3=LR((1,1,1))
    rows=[(N3()[0],3,'10987654','#1',0),(N3()[1],1,'10555555','#2',0),(N3()[2],2,'10888888','#3',0)]
    w=wtab(rows,1)
    a=card('lot',LT(),'win',0,1,body=draw(0,3,6,0,'',R3),c='k1');b=card('lot',LT(),'win',1,1,body=draw(0,3,6,0,whead(1)+w,R3),c='k2')
    bx2=lambda h,x,y:f'<div class="a" style="left:{x}px;top:{y}px"><div style="width:620px;zoom:.93">{h}</div></div>'
    HD=f'<div style="font-weight:700;font-size:{t(14.5,13.5)}px;padding-top:18px;white-space:nowrap">🍀 {t("Your lucky ticket is here!","ラッキー宝くじ到着")} 🍀</div><div style="font-weight:700;font-size:{t(12.5,11.8)}px;margin-top:25px;white-space:nowrap">{t("Scratch the ticket to check your luck!","宝くじをこすって幸運を確認しましょう！")}</div><div style="height:269px;display:flex;align-items:center;justify-content:center;position:relative">'
    q4=lambda h:pp(123,HD+h+'</div>')
    clv=f'<div style="position:relative"><img src="{IC("clover")}" style="width:234px;display:block"><div class="a" style="left:0;right:14px;top:{t(86,88)}px;color:#fff;font-weight:700;font-size:{t(20,17)}px;line-height:27px">{t("Scratch<br>here.","ここを<br>こすってください。")}</div></div>'
    scr='<svg width="234" height="234" viewBox="0 0 382 382"><rect width="382" height="382" rx="28" fill="#99e67b"/><path d="M78 168L198 134L140 246L324 188" fill="none" stroke="#fff" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/></svg>'+f'<img src="file://{HERE}/pointer.png" style="position:absolute;height:62px;left:206px;top:134px">'
    X4=''.join(ph('g',149+i*314,1010,286,q4(h)) for i,h in enumerate((f'<img src="{IC("lucky")}" style="width:210px">',clv,scr,f'<img src="{IC("gift")}" style="height:168px">')))
    return 1520,2295,2,lo(101,46,1318,790)+lo(101,924,1318,1325)+LC(760,100)+PL(760,966,h=54)+bx2(a,128,160)+bx2(b,816,160)+ar(760,838,84)+X4+ar(760,1534,86)+ph('g',463,1636,286,res(1,150,1))+ph('g',777,1636,286,res(0,207))+lb(t('Winner','当選者'),606,2186,h=46,z=19,pad=18)+lb(t('Non-winner','非当選者'),920,2186,h=46,z=19,pad=18),f"for(const [k,s] of [['.k1','.dbtn'],['.k2','.pb']]){{const b=q(k+' '+s);ring(k+' '+s,6,7);hand(b.x+22,b.y+6,54)}}const a=q('.k1 .dbtn'),c=q('.k2');line([[a.r+12,a.y],[(a.r+c.l)/2+14,a.y],[(a.r+c.l)/2+14,a.y+130],[c.l-6,a.y+130]].slice(0,4),'r',{D})"
def e16():return lotflow(0)
def e22():return lotflow(1)
WL=lambda:[(N3()[0],3,'10987654','#1',0),(N3()[2],2,'10888888','#2',0)]
def cd(x,y,w,z,h):return f'<div class="a" style="left:{x}px;top:{y}px"><div style="width:{w}px;zoom:{z};background:#fff;border-radius:14px;box-shadow:0 0 26px #1a2a8022;padding:12px" class="cdw">{h}</div></div>'
def e17():
    c=card('lot',LT(),'win',1,1,chev=0,stop=-1,body=draw(0,3,6,1,whead(1)+wtab(WL(),1),LR((1,1)),pt=ptab([PR()[i] for i in(0,2,3,4)],(0,1,3))))
    return 760,1021,2,cd(66,34,630,.997,c),"const n=(s,i,p=7)=>{const b=q(s);ring(s,p,8);pin(i,b.l-p-2,b.t-p+14,30)};n('.lt2',1,5);n('.dbtn',2,4);n('.wt',3,5);n('.pb',4,5)"
def resm(x,y,w,z):return mod(x,y,w,t('Winning results','当選結果'),''.join(f'<div class="r" style="border:1px solid #ccc;border-radius:6px;height:52px;padding:0 17px;gap:10px;font-weight:600;font-size:14px;margin-bottom:11px"><span class="rd {"on o1" if i==0 else ""}"></span>{v}</div>' for i,v in enumerate(('#1','#2'))),t('Save','保存'),z)
def e18():
    c=card('lot',LT(),'win',0,1,chev=0,stop=-1,msg=EM(),body=draw(0,3,6,1,'',LR((1,1)),pt=ptab(PR(),(),(0,3),1)))
    return 1520,1000,2,cd(70,56,624,1.13,c)+resm(938,470,500,1),"const n=(s,i,p=6)=>{const b=q(s);ring(s,p,8);pin(i,b.l-p-2,b.t-p+14,34)};n('.pt',1);n('.pb',4);const b=q('.slw'),o=q('.o1'),v=q('.sv2 span');hand(b.x+18,b.y+6,58);line([[b.r+16,b.y],[928,b.y]],'r',{w:3,s:9});pin(2,o.l-26,o.y+14,34);pin(3,v.l-30,v.y+14,34);hand(v.x+8,v.y+4,46)"
def e19():
    c=whead(1,4)+wtab([WL()[0],(N3()[1],1,'10555555','#2',1),WL()[1]],1)+f'<div class="ef"><span class="b3 d">{t("Event Stop","イベント中断")}</span><span style="color:#f04438;margin:0 8px;flex:1;font-size:{t(11.6,12.2)}px;line-height:15px">{EM()}</span><span class="b3 p">{t("Winner Announcement","当選者発表")}</span></div>'
    return 760,420,2,cd(52,28,620,1.02,c),f"ring('.man',5,5,{RD})"
def e20():
    b=f'<div class="r" style="font-size:14px;gap:16px;padding-bottom:15px;border-bottom:1px solid #e4e4e4;margin-bottom:16px"><b>{t("Result","結果")}</b><b style="color:#3aa0f5">{t("Success 0","成功 0名")}</b><b style="color:#ff4b4b">{t("Failure 2","失敗 2名")}</b></div><b style="font-size:14px">{t("Participants whose winning status was not processed","当選処理に失敗した参加者")}</b>{rt([(t("Strawberry Choco","いちごチョコ"),t("If you have won in a previous event, duplicate winning is restricted.","前回のイベントで当選され、重複当選が制限されます。")),(t("Madeleine","マドレーヌ"),t("You are restricted from winning again if you have already won this event.","このイベントでは既に当選され、重複当選は制限されます。"))],170)}<div style="font-size:13px">{t("Please select another participant to proceed, excluding the participant mentioned above.","上記の参加者を除き、他の参加者を選択して進めてください。")}</div>'
    return 1520,755,2,mod(318,88,720,t('Manual winning','手動当選'),b,t('Confirm','確認'),1.22),''
def e21():
    c=card('lot',LT(),'win',1,1,chev=0,stop=-1,body=draw(0,3,6,1,whead(1)+wtab([WL()[0],(N3()[1],1,'10555555','#2',1),WL()[1]],1),LR((1,2)),pt=ptab([PR()[i] for i in(0,2,4)],(0,1,2))))
    return 1520,837,2,cd(120,8,640,.86,c)+resm(912,96,470,1.08),f"for(const s of ['.dbtn','.slw'])ring(s,4,7);ring('.wt',4,8);const f=(s,v,y)=>{{const b=q(s);call(v,b.r+20,b.y+y,'d',19,48);const e=[...document.querySelectorAll('.cl')].pop();e.classList.remove('d');e.classList.add('lf');e.style.left=(b.r+20)+'px';e.style.top=(b.y+y-24)+'px';return e.getBoundingClientRect()}};f('.dbtn','{t('Automatic draw','自動抽選')}',-14);const r=f('.slw','{t('Manual winning','手動当選')}',6);line([[r.right,r.top+24],[902,r.top+24]],'r',{{w:4,s:11}})"
def e23():return tpl(evp(three(card('lot',LT(),'end',c='go'),BC(2,'start'),BC(1,None))),sht(272,LI(CL(),'w','hit')+IB(2,CL(),'w')+IB(1,CL(),'w z')),0,'.hit')
def flow(L,ps,js=''):  # 콘솔 + 플레이어 4장 (e24, e29)
    X=(502,752,1004,1249)
    return 1520,693,2,LC(233,83,h=58,z=21,pad=34)+PL(980,83,h=58,z=21,pad=34)+frame(34,135,410,503,.55,L,68,334,'gift')+''.join(ph('g',x,180,209,b,d,i,c=f'f{k}') for k,(x,(b,d,i)) in enumerate(zip(X,ps))),f"const b=q('.go .pb');ring('.go .pb',3,5,{RD});hand(b.x+6,b.y+4,40);line([[b.r+8,b.y],[494,b.y]],'r',{D});for(const [a,c] of [[711,744],[961,996]])line([[a+4,390],[c,390]],'r',{D});const j=q('.f3 .j');line([[976,392],[976,582],[1486,582],[1486,j.y],[1462,j.y]],'l',{D})"
NT=lambda:f'<div class="a" style="left:18px;top:17px;width:306px;background:#fff;border-radius:4px;padding:9px 13px;font-size:12px;font-weight:700;line-height:17px;color:#222">{t("The event with SauceLive has started! Join now!","SauceLiveと一緒に楽しむイベントがスタート！今すぐ参加しましょう！")}</div>'
c30='<div class="a" style="left:22px;top:12px;width:37px;height:37px;border-radius:19px;background:#000;color:#fff;font:700 15px/37px Inter">30</div>'
fin=lambda a,b:pp(207,f'<div style="padding:66px 10px 0;font-weight:700;font-size:14.500px">{a}</div><div style="font-size:12.500px;color:#777;margin-top:13px">{b}</div><div style="font-weight:700;font-size:13px;padding:32px 0 20px">{t("Close","閉じる")}</div>')
def ox():
    f=lambda s,p,n,on:f'<div style="flex:1;height:126px;border-radius:12px;background:linear-gradient(#f3f3f3 {100-p}%,#dcdcdc {100-p}%);position:relative;{"border:3px solid #000" if on else ""}"><svg viewBox="0 0 24 24" width="70" height="70" style="margin-top:28px" fill="none" stroke="#b3b3b3" stroke-width="3.800" stroke-linecap="round">{s}</svg><div class="a" style="left:9px;bottom:8px;font-weight:700;font-size:11px;color:#444">{p}%&nbsp; {n}</div></div>'
    return '<div style="display:flex;gap:11px;margin-top:20px">'+f('<circle cx="12" cy="12" r="9"/>',60,t('20','20名'),1)+f('<path d="M4 4L20 20M20 4L4 20"/>',40,t('10','10名'),0)+'</div>'
hd=lambda v:f'{c30}<div style="font-weight:700;font-size:16.500px;padding-top:19px">{v}</div>'
def e24():
    L=evp(three(card('buy',B1(),'close'),quizc('start',c='go'),ENDQ()))
    p2=pp(165,hd(t('Quiz','クイズ'))+f'<div style="padding:22px 19px 24px"><div style="text-align:left;font-weight:700;font-size:15px;line-height:21px">{Q()}</div>{ox()}<div class="sbm" style="font-weight:700;font-size:13.500px;margin-top:40px">{t("Submit answer","回答を提出する")}</div></div>')
    return flow(L,[(NT(),0,'quiz'),(p2,0,'quiz'),(fin(t('Your quiz answer is in.','クイズへの参加が完了しました。'),t('Please wait for the answer.','正解発表をお待ちください。')),0,'quiz'),(sht(272,IQ(2,JD(),'w')+IQ(1,JD(),'w')+IB(2,JD(),'w')),1,'quiz')])
def e25():return tpl(evp(three(quizc('close',c='go'),BC(2,'start'),BC(1,None))),sht(272,IQ(2,JD(),'w','hit')+IB(2,CL(),'w')+IB(1,CL(),'w z')),0,'.hit','quiz')
def solo(c,body,ico=''):
    return 1520,942,2,LC(503,293 if ico else 293,h=60,z=22)+PL(1216,113,h=60,z=22)+f'<div class="a" style="left:102px;top:{374 if not ico else 404}px"><div style="width:640px;zoom:1.25">{c}</div></div>'+ph('g',1016,166,400,body),"const b=q('.pb');hand(b.x+20,b.y+8,56);line([[908,465],[1002,465]],'r',{w:6,s:15})"
KQ=lambda:t('Which statement about K League Win Savings is incorrect?','Kリーグ優勝積金の説明として間違っているものは？')
def e26():
    op=t(['Fixed maturity: Jan 11, 2026.','Top rate is 7% per year before tax.','Inviting friends does not raise your rate.','Inviting family affects your rate.','Join today to enter an event with free coffee for everyone.'],['満期は2026年1月11日で固定。','最高金利は税引前で年7%。','友達を招待しても優遇金利は無関係。','家族を招待すると優遇金利に影響する。','本日加入すると、コーヒー2杯を全員に贈るイベントに参加できる。'])
    o=''.join(f'<div style="background:{"#ff453a;color:#fff;font-weight:700" if i==2 else "#f3f3f3"};border-radius:9px;padding:10px;margin-top:8px;font-size:11.800px;line-height:16px">{v}</div>' for i,v in enumerate(op))
    b=pp(7,f'<div style="font-weight:700;font-size:16.500px;padding-top:19px">👏 {t("Here&#39;s the answer!","正解はこちら！")}</div><div style="padding:20px 19px 17px;text-align:left"><div style="font-weight:700;font-size:15px;line-height:21px;margin-bottom:12px">{KQ()}</div>{o}<div style="font-weight:700;font-size:15px;line-height:21px;margin-top:16px">{t("The answer is","正解は")}<br><span style="color:#ff453a">{t("Inviting friends does not raise your rate.","友達を招待しても優遇金利は無関係。")}</span></div><div style="background:#f3f3f3;border-radius:9px;padding:10px;margin-top:11px;font-size:11.500px;line-height:16px">{t("You get a better rate when you invite friends. Join now and enter our free coffee event too!","友達を招待すると優遇金利が適用されます。今すぐ加入すると、コーヒーを贈るイベントにも参加できます。")}</div><div style="text-align:center;font-size:11px;color:#888;margin-top:15px">{t("Try the next quiz!","次のクイズにも挑戦してみてください！")}</div></div>')
    return solo(card('quiz',KQ(),'ans'),b)
MT=lambda:t('Cheer Message Event','応援メッセージイベント')
IM=lambda j,f='',c='':it('msg',wn(5),MT()+t(' #1','1回目') ,t('Leave a message for a chance to win coffee','メッセージを残すと抽選でコーヒーを贈呈'),j,f,c)
IV=lambda j,f='',c='':it('vote',wn(2),t('Pick your favorite.','あなたの好みを選んでください。'),t('Win a coffee gift voucher','抽選でコーヒーギフト券を贈呈'),j,f,c)
MC=lambda b,c='go':card('msg',t('Leave us a cheer message!','応援メッセージを残してください！'),b,c=c)
def e27():
    L=evp(three(quizc(),MC('start'),ENDQ()));its=lambda j,f='':sht(222,IM(j,f)+IV(JN())+IQ(1,JN()),info=1)
    mb=lambda y,h,b,c:f'<div class="a {c}" style="left:749px;top:{y}px;width:250px;height:{h}px;border:1.500px solid #ddd;border-radius:9px;background:#fff;text-align:center;box-shadow:0 2px 8px #0001"><div style="font-weight:700;font-size:15px;padding-top:14px">{MT()}</div><span class="a" style="right:14px;top:16px">{ic(X,13,"#444",1.700)}</span>{b}</div>'
    a=mb(210,148,f'<div style="background:#f5f5f5;border-radius:7px;margin:18px 14px 0;padding:10px;text-align:left;color:#999;font-size:11.500px">{t("Leave a cheer message.","応援メッセージを残してください。")}</div><div style="color:#999;font-weight:700;font-size:12.500px;margin-top:20px">{t("Register","登録")}</div>','m1')
    b=mb(434,148,f'<div class="r" style="border:1.500px solid #6468d0;border-radius:7px;margin:16px 14px 0;padding:10px;font-size:{t(11,10.6)}px;justify-content:space-between;white-space:nowrap">{t("Go for it! Can&#39;t wait!","ファイト！期待しています！")}<span style="color:#999">{t(23,13)}/30</span></div><div class="rgt" style="color:#4f55cc;font-weight:700;font-size:12.500px;margin-top:20px">{t("Register","登録")}</div>','m2')
    ts=f'<div class="a r tst" style="left:-12px;top:420px;background:#222d;color:#fff;border-radius:5px;height:32px;padding:0 10px;font-size:12.500px;font-weight:600;white-space:nowrap">👍 {t("ShopKing*** joined the event! 😍","買い物王***さん、イベント参加完了！ 😍")}</div>'
    p3=ph('g',1034,211,209,'')+f'<div class="a" style="left:1026px;top:466px"><div style="zoom:.62;position:relative;width:300px;height:34px">{ts.replace("left:-12px;top:420px","left:0;top:0")}</div></div>'
    return 1520,697,2,LC(234,83,h=58,z=21,pad=34)+PL(997,83,h=58,z=21,pad=34)+frame(34,136,404,505,.55,L,70,328,'gift')+ph('g',507,211,209,its(JN()),1,c='f1')+a+b+p3+ph('g',1260,211,209,its(JD(),'w'),1,c='f4'),f"const b=q('.go .pb');ring('.go .pb',3,5,{RD});hand(b.x+6,b.y+4,40);const j=q('.f1 .j'),m=q('.m1'),n=q('.m2'),r=q('.rgt'),k=q('.f4 .j'),s=q('.tst');line([[j.r+4,j.y],[731,j.y],[731,m.t+68],[m.l-3,m.t+68]],'r',{D});line([[m.x,m.b+4],[m.x,n.t-4]],'d',{D});hand(r.x+36,r.y-2,34);line([[n.r+2,r.y],[1012,r.y],[1012,s.y],[1024,s.y]],'r',{D});line([[1012,r.y],[1012,616],[1492,616],[1492,k.y],[k.r+3,k.y]],'l',{D})"
def e28():return tpl(evp(three(MC('close'),BC(2,'start'),BC(1,None))),sht(272,IM(JD(),'w','hit')+IB(2,CL(),'w')+IB(1,RS(),'w z')),0,'.hit')
CO=lambda:t(['Red','Blue','Pink','Green'],['レッド','ブルー','ピンク','グリーン'])
def bars(pc,c1,c2,h=39):return ''.join(f'<div class="r" style="height:{h}px;border-radius:9px;margin-top:9px;padding:0 11px;justify-content:space-between;font-size:12px;{f"background:linear-gradient(90deg,{c1} {p}%,{c2} {p}%);color:#fff;font-weight:700" if i==2 else f"background:linear-gradient(90deg,#d9d9d9 {p}%,#f2f2f2 {p}%)"}"><span>{CO()[i]}</span><b style="font-size:11.500px">{p}%</b></div>' for i,p in enumerate(pc))
VQ=lambda:t('What is your favorite color?','一番好きな色は？')
def e29():
    L=evp(three(card('buy',B1(),'close'),card('tvote',VQ(),'start',c='go'),ENDQ()))
    p2=pp(131,hd(t('Vote','投票'))+f'<div style="padding:16px 19px 22px;text-align:left"><div style="font-weight:700;font-size:15px;margin-bottom:16px">{VQ()}</div>{bars((20,8,70,2),"#5a5a5a","#333")}<div style="text-align:center;font-weight:700;font-size:13px;margin-top:38px">{t("Vote","投票する")}</div></div>')
    return flow(L,[(NT(),0,'vote'),(p2,0,'vote'),(fin(t('Your vote is in.','投票が完了しました。'),t('Please wait for the winners.','当選者発表をお待ちください。')),0,'vote'),(sht(272,IV(JD())+IQ(1,JD(),'w')+IB(2,RS(),'w')),1,'vote')])
def e30():return tpl(evp(three(card('tvote',VQ(),'close',c='go'),BC(2,'start'),BC(1,None))),sht(272,IV(JD(),'','hit')+IB(1,JD(),'w z')+IB(2,RS(),'w z')),0,'.hit','vote')
def e31():
    b=pp(155,f'<div style="font-weight:700;font-size:16.500px;padding-top:19px">👏 {t("Here are the results!","結果はこちら！")}</div><div style="padding:16px 19px 20px;text-align:left"><div style="font-weight:700;font-size:15px;margin-bottom:15px">{VQ()}</div>{bars((20,8,70,2),"#ff6a62","#ff3b30")}</div>')
    return solo(card('tvote',VQ(),'res',1,0,msg=t('The event has ended, so please announce the voting results.','イベントが終了しましたので、投票結果をお知らせください。')),b,'vote')
def e32():
    c=whead(1,4)+wtab([(N3()[0],3,'10987654','',1),(N3()[1],1,'10555555','',0),(N3()[2],2,'10888888','',0)])+f'<div class="ef"><span class="b3 d">{t("Event Stop","イベント中断")}</span><span style="color:#f04438;margin:0 8px;flex:1;font-size:{t(11.6,12.2)}px;line-height:15px">{EM()}</span><span class="b3 p">{t("Winner Announcement","当選者発表")}</span></div>'
    return 760,420,2,cd(52,28,620,1.02,c),''
def e33():
    pl=lambda v,on:f'<span style="border-radius:32px;height:64px;padding:0 28px;display:inline-flex;align-items:center;font-size:23px;font-weight:700;{"background:#3479ff;color:#fff" if on else "background:#fff;color:#555;border:2px solid #ccc"}">{v}</span>'
    return 760,645,2,f'<div class="a" style="left:126px;top:0;width:612px;height:645px;background:#f0f0f0;border-radius:24px"><div class="r" style="justify-content:center;gap:14px;margin-top:22px">{pl(t("Winner","当選者"),1)}{pl(t("Non-winner","非当選者"),0)}</div><div class="a" style="left:22px;right:22px;top:106px;bottom:22px;background:#fff;border-radius:18px;text-align:center"><span class="a" style="right:44px;top:42px">{ic(X,26,"#333",1.600)}</span><div style="font-weight:700;font-size:27px;margin-top:124px">🎉 {t("Congratulations!","おめでとうございます！")}</div><div style="font-size:23px;color:#777;margin-top:24px">{t("You&#39;ve won the event","イベントに当選しました")} 🎁</div><div class="a" style="left:0;right:0;bottom:32px;font-weight:700;font-size:24px">{t("Confirm","確認")}</div></div></div><div class="a" style="left:12px;top:349px;width:726px;height:200px;background:#fff;border:3px solid #e2e2e2;border-radius:36px;box-shadow:0 6px 16px #0002;text-align:center"><div style="background:#f4f4f4;border-radius:14px;margin:42px 40px 0;line-height:64px;font-size:{t(20,20)}px;color:#555;white-space:nowrap">{t("Canceled purchases after joining are not eligible to win.","参加後に購入をキャンセルした場合は当選対象外です。")}</div><div style="font-size:21px;color:#666;margin-top:20px">*{t("Winning Code : J2A6NS (example)","当選コード : J2A6NS（例）")}</div></div>',''
def e34():
    C=P.card;b=f'<div style="height:12px"></div>{P.sec("t",0)}{P.cards(C("ch","1,000",0,0),C("lk","2,365",0,1))}<div class="evs">{P.sec("e")}{P.cards(C("ev","1,000",0,4),C("rw","0",0,5))}</div>{P.sec("p")}'
    return 760,621,2,'<div class="a" style="inset:0;background:#f5f5f6"></div>'+panel(P.shead()+f'<div style="padding:0 20px">{b}</div>',12,12,597/1.09,1.09)+sidebar(676,12,72,597,28,40,64,'widget'),"ring('.k_ev',8,12);ring('.s_widget',12,28);line([[664,330],[664,560]],'d',{w:4,s:9});hand(666,556,48)"
def e35():
    h=[t('Event Order','イベント編成順'),t('Event ID','イベントID'),t('Event Name','イベント名'),t('Participation Time','参加時間'),t('Nickname','ニックネーム'),t('Participations','参加回数'),t('Participation Details','参加内容'),t('Winner Status','当選有無'),t('Winning Result','当選結果'),t('Winning Code','当選コード'),'Member ID',t('Name','名前'),'…']
    r=[];mm=('d134','d134','d134','7fa0','2bc9','2bc9')
    for i,((n,c,k),T) in enumerate(zip(PR(),('15:06','15:08','15:12','15:13','15:20','15:31'))):r.append(['1','event_purchase_…',t('Mobile gift card…','モバイル商品券…'),f'2026-11-26 {T}',n,c,'KR261126-'+k,'true' if i==1 else 'false','','A7K2PT' if i==1 else '',f'mobidoo-{mm[i]}…','',''])
    td='border:1px solid #dcdfe4;padding:0 9px;height:37.500px;white-space:nowrap;background:'
    T='<table style="border-collapse:collapse;font-size:12.600px;width:100%"><tr>'+''.join(f'<th style="{td}{"#fff" if i==5 else "#eff1f4"};font-weight:700">{v}</th>' for i,v in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td style="{td}{"#f8faff" if j<3 else "#fff"};{"text-align:center" if i==5 else ""}">{v}</td>' for i,v in enumerate(a))+'</tr>' for j,a in enumerate(r))+'</table>'
    return 1520,352,2,f'<div class="a" style="inset:0;background:#f1f2f4"></div><div class="a" style="left:40px;right:40px;top:43px">{T}</div>',''
def e36():
    L=evp(three(quizc(),BC(2,'start'),BC(1,None)))
    return 1520,748,2,panel(L,460,56,720,1.0,st='height:760px'),"const b=q('.dlb');add(`<div class='rg' style='left:${b.l-16}px;top:${b.t-9}px;width:${b.w+32}px;height:${b.h+18}px;border-radius:9px;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:600'><div style='zoom:1.16;display:flex;gap:6px;align-items:center;font-size:12.800px'>${document.querySelector('.dlb').innerHTML}</div></div>`);hand(b.x+36,b.y+10,50)"
def e37(d):
    if P.L=='ko':return KO37(d)
    im=Image.open(R+f'live-analysis/{P.L}/03.png').convert('RGB');P.mark(im,(1264,1338,1775,1539),d)
def KO37(d):  # liveconsole_panels의 한국어 분석 화면에서 '이벤트 참여' 카드에 테두리
    import inspect;exec(inspect.getsource(P.e6).replace('.pop()','.slice(-2)[0]'),P.__dict__);P.e6(d)
# ---------- 프롬프터 ----------
def btn(v,p=8,i=''):return f'<span class="b3" style="height:27px;font-size:11.500px;padding:0 {p}px;gap:5px">{i}{v}</span>'
FA=lambda:t('+A','+A');CP='<path d="M9 9H20V21H9ZM5 15H4V3H15V5"/>'
CH=lambda:[('GUEST1122334477869900',t('Hello! Today&#39;s items look so pretty.','こんにちは。今日の商品とてもきれいですね。'),0),(t('mobidoo','mobidoo'),t('Tasty, thank you for your purchase!','おいしいさん、ご購入ありがとうございます！'),1),(t('Tasty***','おいしい***'),t('Verification code 1234','認証番号 1234'),0),(t('mobidoo','mobidoo'),t('Everyone who buys today gets a free hand towel!','本日ご購入の方全員にハンドタオルをプレゼント！'),1),('12387519566124123***',t('When will it be delivered? Before the weekend, please.','配送はいつですか？週末前に受け取りたいです。'),0),(t('Tasty***','おいしい***'),t('Verification code 1234','認証番号 1234'),0),(t('Sunny***','サニー***'),t('This is fun!','おもしろいです'),0),(t('TunaLover***','ツナ大好き***'),t('I eat a lot of tuna, even while practicing.','ツナが大好きで、練習中にも食べます。'),0),(t('Sunny***','サニー***'),t('I always trust mobidoo.','やっぱり信頼のmobidooですね。'),0),(t('mobidoo','mobidoo'),t('Hello, this is mobidoo.','こんにちは、mobidooです。'),1)]
AR=lambda:[(t('Tasty***','おいしい***'),t('Verification code 1234','認証番号 1234')),('123456789012***',t('When will it be delivered? Before the weekend?','配送はいつですか？週末前に受け取りたいです。')),('me***',t('Purchase verified! 1234567890','購入認証します！1234567890')),(t('Sunny***','サニー***'),t('I always trust mobidoo.','やっぱり信頼のmobidooですね。')),(t('Tasty***','おいしい***'),t('Verification code 1234','認証番号 1234'))]
def arch(w,h,big=0,cp=1):
    tb=f'<div style="height:48px;border-bottom:1px solid #ddd;position:relative" class="r"><div class="r" style="height:48px;border-bottom:2.500px solid #111;padding:0 9px;margin-left:8px;gap:8px;font-weight:700;font-size:15px">{t("Chat Archive","チャットアーカイブ")}{bx(5)}{H(18)}</div><span class="a upb" style="right:18px;top:16px;display:flex">{ic(UP,18,"#555",2)}</span></div>'
    z=big or 14;l=''.join(f'<div style="font-size:{z}px;line-height:{z*1.45:.0f}px;{"" if big else "white-space:nowrap"}"><span style="color:#888">{a}</span>&nbsp; {b}</div>' for a,b in AR()[:1 if big else 5])
    return f'<div class="ct ar" style="position:relative;width:{w}px;height:{h}px;border-radius:8px 8px 0 0">{tb}<div style="padding:{8 if big else 10}px 17px;overflow:hidden">{l}</div>'+(f'<div class="a r" style="right:14px;bottom:9px;gap:5px"><span class="cpy">{btn(t("Copy All","フルコピー"),8,ic(CP,13,"#333",2))}</span><span class="fsz">{btn(FA(),5)}</span></div>' if cp else '')+'<div class="a" style="right:4px;top:58px;width:6px;height:52px;border-radius:3px;background:#bbb"></div></div>'
def chat(w,h,n=10,z=1,msgs=1):
    l=''.join(f'<div style="margin-top:7px"><span class="cb {"m" if m else ""}" style="{"white-space:normal" if len(b)>70 and w<480 else ""}"><u>{a}</u>{b}</span></div>' for a,b,m in CH()[-n:]) if msgs else ''
    return f'<div class="chz" style="position:relative;width:{w}px;height:{h}px;background:#e0e5ea;border:1px solid #ccd2d8;border-radius:0 0 8px 8px;overflow:hidden"><div class="r" style="padding:11px 14px;gap:5px;font-weight:700;font-size:14.500px">{t("Chat","チャット")}<span style="flex:1"></span>'+(f'<span class="stp">{btn(t("Stop Scrolling","スクロール停止"))}</span><span class="fs2">{btn(FA(),5)}</span><span class="src">{btn(ic(SR,14,"#333",2),6)}</span>' if msgs else '')+f'</div><div class="a" style="left:14px;bottom:15px;right:14px">{l}</div>'+('<div class="a" style="right:4px;bottom:12px;width:6px;height:90px;border-radius:3px;background:#aab"></div>' if msgs else '')+'</div>'
def memo(w,h,txt=''):
    al='<path d="M3 5H21M3 12H14M3 19H21"/>'
    tb=f'<div class="r" style="height:36px;border-bottom:1px solid #ccc;padding:0 14px;gap:14px;font:600 15px Inter;color:#333"><span style="color:#0b6bd8;font-weight:400;margin-right:4px">125%</span><svg width="7" height="12" viewBox="0 0 8 14" fill="#0b6bd8"><path d="M4 0L8 5H0ZM4 14L8 9H0Z"/></svg><b style="margin-left:8px">B</b><i>I</i><u>U</u><s>S</s><b style="font-size:19px;line-height:10px;padding-top:7px">”</b>{ic(al,15,"#333",2.400)}<u>A</u><span style="background:#bbb;font-size:12px;padding:0 2px;line-height:14px">A</span></div>'
    return f'<div class="ct" style="position:relative;width:{w}px;height:{h}px;border-radius:8px;padding:14px 16px"><div style="font-weight:700;font-size:14.500px;margin-bottom:14px">{t("Memo","メモ")}</div><div style="border:1px solid #aaa;border-radius:3px;height:{h-62}px">{tb}<div style="padding:14px;font-size:30px;line-height:41px">{txt}</div></div></div>'
def prm(memo_txt=''):  # 1000x600 기준 프롬프터 화면
    hd=f'<div class="r hdr" style="height:66px;background:#fff;box-shadow:0 1px 5px #0003;position:relative;padding:0 20px;gap:12px"><span class="r" style="background:#1a1a1a;color:#fff;border-radius:18px;height:31px;padding:0 14px;font-size:12.500px;font-weight:700;gap:7px"><i style="width:7px;height:7px;border-radius:4px;background:#f03e3e"></i>{t("Live","放送中")}</span><div><div style="font-size:17px;font-weight:700">{t("Summer beauty picks","Summer beauty picks")}</div><div class="r" style="font-size:11.500px;color:#888;gap:6px;margin-top:4px;white-space:nowrap">{t("Broadcast Date & Time","配信日時")}<b style="color:#222">2026-12-23 08:00~09:00</b><span style="color:#4169e1;background:#e8eefd;border:1px solid #96aff0;border-radius:11px;padding:1px 8px;font-weight:700;font-size:10.500px">{t("Main Broadcast","本配信")}</span><span class="r" style="color:#4169e1;border:1px solid #4169e1;border-radius:3px;padding:1px 6px;gap:4px;font-size:11px">{ic(EXT,11,"#4169e1")}{t("Live Analytics","ライブ分析")}</span><span class="r" style="color:#4169e1;border:1px solid #4169e1;border-radius:3px;padding:1px 6px;gap:4px;font-size:11px">{ic(EXT,11,"#4169e1")}{t("Live Details","ライブ詳細")}</span></div></div><span class="gear" style="margin-left:auto;border:1px solid #bbb;border-radius:4px;width:30px;height:30px;display:flex;align-items:center;justify-content:center">{sy("setting",19,"#444")}</span></div>'
    return f'<div class="prm" style="position:relative;width:1080px;height:612px;background:#eef2f7;border:1.500px solid #d5dae2;border-radius:12px;overflow:hidden">{hd}<div class="a lft" style="left:14px;top:81px">{arch(522,148)}{chat(522,368,8)}</div><div class="a rgh" style="left:548px;top:81px">{memo(516,516,memo_txt)}</div></div>'
def pbox(h='',y=62):return f'<div class="a" style="left:45px;top:{y}px"><div style="zoom:1.324">{prm()}</div></div>'+h
def p1():return 1520,938,2,pbox(),''
def p2():
    im=f'<div class="a" style="left:0;top:0;width:1520px;height:856px"></div>'
    a=f'<img class="a" src="{data(intro().crop((84,172,1396,852)),96)}" style="left:50px;top:86px;width:1296px;border-radius:12px;border:2px solid #dcdcf0">'+f'<div class="a" style="left:1340px;top:86px;width:92px;height:673px;background:#fff;border:2px solid #dcdcf0;border-radius:0 12px 12px 0"></div>'
    s=''.join(f'<div class="a {"pm" if n=="prompter" else ""}" style="left:1386px;top:{128+i*62}px;transform:translate(-50%,-50%);display:flex">{sy(n,32,"#444")}</div>' for i,n in enumerate(P.SB))
    return 1520,856,2,a+s+'<div class="a" style="left:50px;top:86px;width:1382px;height:673px;background:#0006;border-radius:12px"></div>',f"const b=q('.pm');add(`<div class='rg' style='left:${{b.l-20}}px;top:${{b.t-20}}px;width:${{b.w+40}}px;height:${{b.h+40}}px;border-radius:14px;background:#fff;border-width:5px;display:flex;align-items:center;justify-content:center'>${{document.querySelector('.pm').innerHTML}}</div>`);call('{t('Prompter','プロンプター')}',b.l-32,b.y,'rt',27,68)"
def p3():return 1520,938,2,pbox(),"const o=(s,n,c)=>{const b=q(s);add(`<div class='a' style='left:${b.l}px;top:${b.t}px;width:${b.w}px;height:${b.h}px;background:#0019ff${c};border-radius:10px;z-index:10'></div>`);pin(n,b.l+(n==1?2:4),b.t+6,36)};o('.hdr',1,'18');o('.lft',2,'28');o('.rgh',3,'18')"
def p4():
    C='<path fill="#444" d="M3 3H21V17H8L3 21Z"/><path d="M7 8H17M7 12H14" stroke="#fff" stroke-width="2"/>';M='<path d="M4 5H13M4 5V20H19V11" stroke="#444" stroke-width="2.600" fill="none"/><path fill="#444" d="M9 15L10 11L18 3L21 6L13 14Z"/>'
    ph_=lambda s:f'<span style="width:{t(48,48)}px;height:112px;border:1.500px solid #bbb;border-radius:6px;background:#fff;display:flex;align-items:center;justify-content:center"><svg width="22" height="22" viewBox="0 0 24 24">{s}</svg></span>'
    o=[(t('2-Column Default View','2段基本ビュー'),[C,M],t('Displayed in the order of Chat, Memo.','チャット、メモ順に見えます。')),(t('2-Column Memo View','2段メモビュー'),[M,C],t('Displayed in the order of Memo, Chat.','メモ、チャット順に見えます。')),(t('1-Column Chat View','1段チャットビュー'),[C],t('Chat is visible.','チャットが表示されます。')),(t('1-Column Memo View','1段メモビュー'),[M],t('Memo is visible.','メモが表示されます。'))]
    b=''.join(f'<div style="flex:1;border:1.500px solid {"#4169e1" if i==0 else "#f6f6f7"};background:{"#eef3ff" if i==0 else "#f8f8f9"};border-radius:5px;text-align:center;padding:20px 8px;height:348px;position:relative"><div style="font-weight:700;font-size:{t(14.5,16)}px;white-space:nowrap">{a}</div><div style="display:flex;gap:7px;justify-content:center;margin:42px 0 26px">{"".join(map(ph_,s))}</div><div style="font-size:14px;line-height:20px;color:{"#222" if i==0 else "#777"}">{d}</div><span class="rd {"on" if i==0 else ""}" style="position:absolute;bottom:22px;left:50%;margin-left:-9px"></span></div>' for i,(a,s,d) in enumerate(o))
    m=f'<div class="a mdl" style="left:262px;top:170px;width:992px;background:#fff;border-radius:12px;padding:26px 24px 22px;box-shadow:0 8px 30px #0004;z-index:12"><div class="r" style="justify-content:space-between;font-weight:700;font-size:23px;margin-bottom:26px">{t("Layout Settings","レイアウト設定")}{ic(X,22,"#333",2)}</div><div style="display:flex;gap:10px">{b}</div><div class="r" style="justify-content:flex-end;gap:26px;margin-top:28px;font-weight:600;font-size:16px">{t("Cancel","キャンセル")}<span class="sv" style="height:46px;padding:0 22px">{ic(CK,18,"#fff",2.400)}{t("Change","変更")}</span></div></div>'
    return 1520,938,2,pbox('<div class="a" style="left:45px;top:62px;width:1430px;height:811px;background:#0006;border-radius:15px;z-index:9"></div>'+m),"const g=q('.gear');add(`<div class='rg' style='left:${g.l-22}px;top:${g.t-22}px;width:${g.w+44}px;height:${g.h+44}px;border-radius:14px;background:#fff;border-width:6px;display:flex;align-items:center;justify-content:center'><div style='zoom:1.7;display:flex'>${document.querySelector('.gear').innerHTML}</div></div>`);const m=q('.mdl');line([[g.x,g.b+24],[g.x,m.y+40],[m.r+8,m.y+40]],'l',{w:4,s:10})"
def fsz(x,y,k,w=400,h=150):
    kx=94+k*200
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:8px;box-shadow:0 4px 18px #0003;z-index:12"><div class="r" style="justify-content:space-between;padding:18px 20px;font-weight:700;font-size:16.500px">{t("Font Size Settings","文字サイズの設定")}{ic(X,17,"#333",1.800)}</div><div class="a" style="left:50px;top:88px;font-size:13px;color:#777">{t("A","A")}</div><div class="a" style="left:86px;top:95px;width:220px;border-top:2px solid #ccc"></div>'+''.join(f'<i class="a" style="left:{94+i*25}px;top:91px;width:1px;height:9px;background:#ccc"></i>' for i in range(9))+f'<div class="a" style="left:{kx-10}px;top:86px;width:20px;height:20px;border-radius:10px;background:#3f6be0;z-index:14" id="k{x}"></div><div class="a" style="left:318px;top:52px;font-size:62px;line-height:76px;color:#777">{t("A","A")}</div></div>'
def p5():
    b=lambda x,h:f'<div class="a" style="left:{x}px;top:70px;border:1px solid #d5dae2;border-radius:10px;overflow:hidden;box-shadow:0 1px 6px #0002"><div style="zoom:1.23">{h}</div></div>'
    return 1520,574,2,b(84,arch(522,172)+chat(522,192,msgs=0)).replace('class="a" style="left:84px','class="a L1" style="left:84px')+b(800,arch(522,172,48,0)+chat(522,192,msgs=0))+fsz(330,310,.06)+fsz(1030,180,1),"const L=q('.L1');const f=q('.fsz'),c=q('.cpy'),u=q('.upb');ring('.fsz',4,6);pin(1,f.x-16,f.t-6,32);pin(2,u.x,u.t-6,32);pin(3,c.l+4,c.t-6,32);line([[f.x,f.b+5],[f.x,312]],'d',{w:4,s:9});hand(q('#k330').x+4,q('#k330').y+6,46);hand(q('#k1030').x+4,q('#k1030').y+6,46);line([[733,206],[794,206]],'r',{w:6,s:14})"
def p6():
    return 1520,652,2,f'<div class="a" style="left:372px;top:64px"><div style="zoom:1.24">{chat(626,424)}</div></div>',f"const s=q('.stp'),f=q('.fs2'),r=q('.src');pin(1,s.l+6,s.t+2,34);pin(2,f.x,f.t+2,34);pin(3,r.r-4,r.t+2,34);line([[s.x,s.b+5],[s.x,522]],'d',{{w:4,s:10}});const z=add(`<div class='rg r' style='left:0;top:528px;height:52px;border-radius:9px;background:#e0e5ea;padding:0 7px;gap:9px'><span style='background:#2b2b2b;color:#fff;font-size:15px;font-weight:600;border-radius:5px;padding:9px 13px;white-space:nowrap'>{t('Go to Latest Chat History','最新のチャット履歴に移動')}</span><span style='width:36px;height:36px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 1px 4px #0003'>{ic('<path d=~M12 4V20M5 13L12 20L19 13~/>'.replace('~',chr(34)),19,'#333',2)}</span></div>`);z.style.left=(1128-z.offsetWidth)+'px'"
def p7():return 1520,568,2,f'<div class="a" style="left:0;top:0;width:1520px;height:568px;overflow:hidden"><div class="a" style="left:414px;top:62px;border:1px solid #d5dae2;border-radius:10px;box-shadow:0 1px 8px #0002"><div style="zoom:1.33">{memo(520,520,t("Black, size M sold out.<br>Purchase verification<br>event starts now.","ブラックMサイズ品切れ。<br>購入認証イベント開始"))}</div></div></div>',''
EX='.cl.up:after{bottom:98%;left:50%;margin-left:-9px;border-bottom-color:#0019ff}.cl.lf:after{right:98%;top:50%;margin-top:-9px;border-right-color:#0019ff}'
if __name__=='__main__':
    only=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else [f'p{i}' for i in range(1,8)]+[f'e{i}' for i in range(1,38)]
    with sync_playwright() as p:
        b=P.BR=p.chromium.launch()
        for L in(sys.argv[3].split(',') if len(sys.argv)>3 else('en','ja')):
            P.L=L
            for k in only:
                d=f'{OUT}/liveconsole-{"prompter" if k[0]=="p" else "events"}/{L}/';os.makedirs(d,exist_ok=True);d+=f'{int(k[1:]):02d}.png'
                if k=='e37':e37(d);continue
                w,h,s,html,js=globals()[k]();f=f'/tmp/lce_{L}_{k}.html'
                open(f,'w').write(f'<!doctype html><html lang="{L}"><meta charset="utf-8"><style>{P.FONT if L=='ko' else ''}{P.CSS}{CSS2}{EX}</style><body>{html}<script>const HAND="file://{HERE}/pointer.png";document.fonts.ready.then(()=>{{{P.JS}{js}}})</script></body></html>')
                g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=s);g.on('pageerror',lambda e:print(k,L,e));g.goto('file://'+f);g.wait_for_timeout(350);g.screenshot(path=d,omit_background=k=='e1');g.close()
        b.close()
    if P.MISS:print('한국어 문구 없음:',P.MISS)
