# liveconsole-product 11장. 라이브콘솔 상품 영역을 HTML로 새로 그려 캡처 (문구는 라이브콘솔 번역 기준, 사진은 가이드 원본에서 자른 조각)
# 사용: python3 liveconsole_product.py <출력폴더>   (playwright + chromium 필요)
# 1번 바탕은 liveconsole-intro 완성본, 3번 상품 연결 창과 7번 상품 상세 창은 2026-12-30 실제 화면 구성
import os,sys
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));A='file://'+HERE+'/liveconsole-product/';OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/w/out'
L='en'
def t(e,j):return e if L=='en' else j
BLUE='#0019ff'
CSS='''*{box-sizing:border-box;margin:0;padding:0}body{background:#fff;-webkit-font-smoothing:antialiased;color:#1a1a1a}
html[lang=en] body{font-family:Inter,"Noto Color Emoji"}html[lang=ja] body{font-family:"Noto Sans CJK JP","Noto Color Emoji"}
.abs,.abs2{position:absolute}.panel{position:relative;width:684px;background:#fff}.row{display:flex;align-items:center}
.tabs{height:42px;padding-left:21px;align-items:flex-end;font-size:17.5px;font-weight:600;color:#666;white-space:nowrap}.tabs>div{padding:0 9px 8px;border-bottom:2px solid #e6e6e6;height:36px;display:flex;align-items:center;gap:5px}.tabs .on{color:#3b78f0;border-color:#3b78f0}
.pills{padding:8px 14px 0 21px;gap:8px 8px;flex-wrap:wrap;font-size:13.5px;font-weight:600;color:#666}html[lang=ja] .pill{padding:0 14px}.btn{white-space:nowrap}.pill{height:37px;border:1px solid #cfcfcf;border-radius:19px;padding:0 16px;display:flex;align-items:center;gap:6px;background:#fff;white-space:nowrap}.pill.on{background:#333;color:#fff;border-color:#333}.sep{width:1px;height:26px;background:#ddd}
.bar{height:58px;padding:0 20px 0 21px;gap:8px;font-size:14px;font-weight:500;white-space:nowrap}.bar b{font-weight:700}.badge{background:#e6f1ff;color:#2f7af0;border-radius:13px;padding:0 9px;height:25px;line-height:25px;font-weight:700;font-size:14px}
.search{height:33px;border:1px solid #b9b9b9;border-radius:4px;background:#fafafa;color:#aaa;font-weight:400;font-size:12.5px;gap:4px;display:flex;align-items:center;justify-content:space-between;padding:0 8px;overflow:hidden}.btn{height:33px;border:1px solid #d6d6d6;border-radius:5px;padding:0 9px;display:flex;align-items:center;background:#fff}
.head{height:31px;background:#fafafa;border-top:1px solid #e4e4e4;border-bottom:1px solid #e4e4e4;position:relative;font-size:12px;font-weight:600;color:#444}.head span{position:absolute;top:0;line-height:29px;transform:translateX(-50%);white-space:nowrap}
.it{height:98px;position:relative;font-size:14px}.it>*{position:absolute}.it .c{top:49px;transform:translate(-50%,-50%)}
.ck{width:18px;height:18px;border:1px solid #d0d0d0;border-radius:3px;background:#fff}.ck svg{display:block}.ck.on{background:#4169e1;border-color:#4169e1}
.th{width:62px;height:62px;border-radius:4px;border:1px solid #ddd;object-fit:cover}.now{background:#fa5252;color:#fff;border-radius:12px;font-size:11px;font-weight:700;padding:0 8px;height:22px;line-height:22px}
.nm{left:145px;top:49px;transform:translateY(-50%);line-height:21px;width:172px}.nm i,.pr s{font-style:normal;color:#999}.nm b{font-weight:500}.pr{top:49px;transform:translateY(-50%);left:340px;line-height:20px}.pr s{font-size:12.5px;display:block}.pr em{font-style:normal;color:#f2574c;display:block}.pr b{font-weight:500}
.seg{background:#f0f0f0;border-radius:6px;padding:4px;display:flex;font-size:12px;white-space:nowrap;color:#999}.seg span{padding:0 7px;height:25px;line-height:25px;border-radius:5px}.seg .on{background:#fff;color:#1a1a1a;font-weight:600;box-shadow:0 1px 3px #0002}
.tg{width:47px;height:25px;position:relative}.tg:before{content:"";position:absolute;left:0;top:4px;width:38px;height:17px;border-radius:9px;background:#3b7bff}.tg svg{position:absolute;right:0;top:0;width:25px;height:25px}.tg.s{width:35px;height:19px}.tg.s:before{top:3px;width:28px;height:13px}.tg.s svg{width:19px;height:19px}
.cp{display:flow-root;position:relative}.cp .th{width:58px;height:58px;margin:2px}.hl{position:absolute;border:3px solid #0019ff;box-shadow:0 5px 12px #0019ff66;z-index:5}.hand{position:absolute;z-index:9;filter:drop-shadow(0 2px 0 #7f86ff)}
.fr{position:absolute;border:4px solid #e2e2e2;overflow:hidden;background:#fff}.card{position:absolute;background:#fff;overflow:hidden;box-shadow:0 22px 38px #0003}
.dot{position:absolute;z-index:4}.md{font-size:12px}.md .hd{height:58px;font-size:17px;font-weight:700;padding:0 15px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #e4e4e4}
.inp{border:1px solid #999;border-radius:5px;height:32px;display:flex;align-items:center;justify-content:space-between;padding:0 10px;background:#fff;white-space:nowrap}.ph{color:#aaa}
.ft{position:absolute;left:0;right:0;bottom:0;height:68px;background:#fff;border-top:1px solid #e8e8e8;display:flex;justify-content:flex-end;align-items:center;gap:6px;padding:0 17px;font-size:14px;font-weight:600}.ft div{height:43px;min-width:80px;padding:0 14px;border-radius:5px;display:flex;align-items:center;justify-content:center}.ft .p{background:#4169f0;color:#fff}
.f{position:absolute;left:14px;right:27px;border-bottom:1px solid #e6e6e6;display:flex;align-items:center;gap:7px;white-space:nowrap}.f>b{width:128px;flex:none;margin-left:8px;font-size:11.5px;font-weight:600;white-space:normal;line-height:1.35}.f sup{color:#f04438}.rd{width:17px;height:17px;border-radius:9px;border:1px solid #999;flex:none}.rd.on{border:5.5px solid #3b7bff}'''
def ic(p,s=18,c='#555',w=2):return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex:none">{p}</svg>'
SR='<circle cx="11" cy="11" r="7.5"/><path d="M16.5 16.5L21 21"/>';X_='<path d="M5 5L19 19M19 5L5 19"/>';LI='<rect x="2" y="4" width="5" height="5" rx="1"/><rect x="2" y="15" width="5" height="5" rx="1"/><path d="M11 9H22M11 20H22"/>'
CAL='<rect x="4" y="5" width="16" height="15" rx="1" fill="#555"/><path d="M8 3V7M16 3V7"/><path d="M5 10.500H19" stroke="#fff"/>';DN='<path d="M4 8H20L12 17Z" fill="#555" stroke="none"/>'
LK='<path d="M11 5H4V20H19V13M14 3H21V10M10 14L21 3"/>'
def ck(on=0,z=18):return f'<div class="ck{" on" if on else ""}" style="width:{z}px;height:{z}px">'+(ic('<path d="M5 12L10 17L19 7"/>',z-2,'#fff' if on else '#aaa',3) if on is not None else '')+'</div>'
def tg(s=''):return f'<div class="tg {s}"><svg viewBox="0 0 25 25"><circle cx="12.500" cy="12.500" r="11.700" fill="#fff" stroke="#3b7bff"/><path d="M7.500 12.800L11 16.200L17.500 9" fill="none" stroke="#3b7bff" stroke-width="2.200"/></svg></div>'
def pr(v,d=0):
    f=lambda x:t(f'${x:,.2f}',f'¥{round(x*100):,}');return f'<div class="pr"><s>{f(v)}</s><em>{d}%</em><b>{f(v*(100-d)/100)}</b></div>' if d else f'<div class="pr"><b>{f(v)}</b></div>'
def seg(sold=0):return f'<div class="seg"><span class="{"" if sold else "on"}">{t("On Sale","販売中")}</span><span class="{"on" if sold else ""}">{t("Sold Out","売り切れ")}</span></div>'
CX=lambda:t((26,93,226,362,424,515,632),(26,93,230,362,428,530,635))
def item(i,img,v,d,cl,sold=0,now=0,on=0,exp=1,br='brand',nm=None,none=0):
    c=CX();return f'<div class="it"><div class="c ckc" style="left:{c[0]}px">{ck(None if none else on)}</div><img class="th" src="{A}{img}.png" style="left:62px;top:18px">'+('<div class="now" style="left:54px;top:12px">NOW</div>' if now else '')+f'<div class="nm"><i>{br}</i><br><b>{nm or f"item {i}"}</b></div>{pr(v,d)}<div class="c" style="left:{c[4]}px;color:#999">{cl}</div><div class="c sg" style="left:{c[5]}px">{seg(sold)}</div>'+(f'<div class="c tgc" style="left:{c[6]}px">{tg()}</div>' if exp else '')+'</div>'
SK=[('s1',50,30,'1,234'),('s2',40,25,'862'),('s3',20,10,'543')]
FU=[('h1',220,50,'1,234'),('h2',50,50,'234'),('h3',100,10,'543'),('h4',99,10,'85')]
def tabs(a=None,on=2):
    a=a or [t('Full list','全リスト'),t('All','全体'),t('Summer Sale','サマーセール')+'🌞',t('Skin Type','肌タイプ')]
    return '<div class="row tabs">'+''.join(f'<div class="{"on" if i==on else ""}">{ic(LI,20,"#666") if i==0 and len(a)>1 else ""}{v}</div>' for i,v in enumerate(a))+'</div>'
def pills(a=None,on=1):
    a=a or [t('All','全体'),'~5%','~10%','~20%','1+1','2+1',t('Aug Big Sale','8月セール')]
    return '<div class="row pills">'+(f'<div class="pill{" on" if on==0 else ""}">{ic(LI,17,"#fff" if on==0 else "#666")}{t("List","リスト")}</div><div class="sep"></div>' if on is not None else '')+''.join(f'<div class="pill{" on" if i+1==(on or 1) and on!=0 else ""}{" all" if i==0 else ""}">{v}</div>' for i,v in enumerate(a))+'</div>'
def bar(n=99,link=1,more=0,grp=1,sw=None):
    sw=sw or (t(172,158) if link else 206)
    return f'<div class="row bar"><b>{t("Total","合計")}</b><span class="badge">{n}</span><div class="search" style="width:{sw}px"><span>{t("Search Product Name","商品名検索")}</span>{ic(SR,19)}</div>'+(f'<div class="btn lk">{t("Link Product","商品をリンク")}</div>' if link else '')+('<div class="btn mo" style="padding:0 7px">'+ic('<circle cx="5" cy="12" r="1.500" fill="#555"/><circle cx="12" cy="12" r="1.500" fill="#555"/><circle cx="19" cy="12" r="1.500" fill="#555"/>',18)+'</div>' if more else '')+'<div style="flex:1"></div>'+(f'<div class="row gx" style="gap:5px"><span style="font-size:{t(13.5,12.5)}px">{t("Group exposure settings","グループインプレッションの設定")}</span>{tg("s")}</div>' if grp else '')+'</div>'
def head(exp=1):
    v=['NOW',t('Thumbnail','サムネイル'),t('Product Name','商品名'),t('Price','価格'),t('Clicks','クリック数'),t('Sales Status','販売状況'),t('Exposure Status','表示可否')]
    return '<div class="head">'+''.join(f'<span style="left:{x}px">{a}</span>' for x,a in list(zip(CX(),v))[:7 if exp else 6])+'</div>'
def panel(*p,st=''):return f'<div class="panel" style="{st}">'+''.join(p)+'</div>'
def hand(x,y,h=58):return f'<img class="hand" src="file://{HERE}/pointer.png" style="left:{x}px;top:{y}px;height:{h}px">'
def poly(pts,W,H,arrow=None,w=4):
    a='M'+'L'.join(f'{x} {y}' for x,y in pts);x,y=pts[-1];s=13
    h={'r':f'M{x-s} {y-s}L{x} {y}L{x-s} {y+s}','d':f'M{x-s} {y-s}L{x} {y}L{x+s} {y-s}'}.get(arrow,'')
    return f'<svg class="dot" style="left:0;top:0" width="{W}" height="{H}" fill="none" stroke="{BLUE}" stroke-width="{w}"><path d="{a}" stroke-dasharray="4.500 3.600"/><path d="{h}"/></svg>'
SKI=lambda **k:''.join(item(i+1,*r,**k) for i,r in enumerate(SK))
# JS로 강조 테두리 위치를 실제 요소에 맞춤: ring(선택자들, 안쪽 여백, 반지름, 배경 유지)
JS='''()=>{for(const r of document.querySelectorAll('[data-ring]')){const q=r.dataset.ring.split('|').map(s=>document.querySelector(s).getBoundingClientRect());const p=+r.dataset.pad||8;const x0=Math.min(...q.map(a=>a.left))-p,y0=Math.min(...q.map(a=>a.top))-p,x1=Math.max(...q.map(a=>a.right))+p,y1=Math.max(...q.map(a=>a.bottom))+p;r.style.left=x0+'px';r.style.top=y0+'px';r.style.width=(x1-x0)+'px';r.style.height=(y1-y0)+'px';
 const src=r.dataset.pop;if(src){const e=document.querySelector(src),b=e.getBoundingClientRect(),z=+r.dataset.zoom||1;r.style.background='#fff';const c=e.cloneNode(true);const w=e.offsetWidth;c.style.cssText+=';position:absolute;left:50%;top:50%;width:'+w+'px;transform:translate(-50%,-50%);zoom:'+z;const cs=getComputedStyle(e);c.style.fontSize=cs.fontSize;c.style.fontWeight=cs.fontWeight;c.style.whiteSpace='nowrap';c.style.borderColor=c.classList.contains('pill')?'#333':'#fff';r.appendChild(c)}
 if(r.dataset.hand){const [fx,fy,h]=r.dataset.hand.split(',').map(Number);const i=new Image();i.src=document.body.dataset.hand;i.className='hand';i.style.cssText='height:'+h+'px;left:'+(x0+(x1-x0)*fx-h*.33)+'px;top:'+(y0+(y1-y0)*fy)+'px';document.body.appendChild(i)}}}'''
def ring(sel,pad=8,r=20,**k):return f'<div class="hl" data-ring="{sel}" data-pad="{pad}" style="border-radius:{r}px" '+' '.join(f'data-{a}="{b}"' for a,b in k.items())+'></div>'
Z=2.08
def big(*p,rings='',blur=0,W=1520,H=1022):
    body=''.join(p);return (W,H,1,f'<div class="fr" style="left:38px;top:61px;width:1431px;height:903px;border-radius:32px"><div style="zoom:{Z}">{panel(body)}</div>'+('<div class="abs" style="left:0;right:0;top:384px;bottom:0;backdrop-filter:blur(3px);background:linear-gradient(#fff3,#fffd)"></div>' if blur else '')+f'</div>{rings}')
def small(*p,rings='',W=906,H=688,x=38):
    z=.5833*2.08/1;return (W,H,2,f'<div class="fr" style="left:{x}px;top:61px;width:{684*z+8}px;height:565px;border-radius:24px;border-width:3px"><div style="zoom:{z}">{panel(*p)}</div></div>{rings}')
def im1():
    w=[('b1',45,20,0),('b2',21.9,0,0),('b3',19,0,0),('b4',18,10,0)]
    p=panel(tabs([t('Full list','全リスト'),t('goods','商品')],1),
      pills([t('All','全体'),t('Serum','美容液'),t('Toner','化粧水'),t('Hyaluronic','ヒアルロン酸'),t('Sensitive','敏感肌')+'🧴',t('Oily Skin','脂性肌'),t('Cleansing','クレンジング'),t('Lip & Makeup','リップ・メイク')+'💄',t('Moisture Line','保湿ライン')],0),bar(4,0,0,0,190),head(0),''.join(f'<div class="cp" style="height:67px"><div style="margin-top:-15.5px">{item(i+1,*r,exp=0,none=1)}</div></div>' for i,r in enumerate(w)),st="width:627px")
    return (1140,648,4/3,f'<div class="abs" style="inset:0;background:#f4f5f6;border-radius:40px"></div><div class="abs" style="left:30px;top:48px;width:1080px;height:554px;border-radius:10px;overflow:hidden;border:2px solid #d9dcee"><img class="abs" src="file://{HERE}/../liveconsole-intro/{L}/01.png" style="width:{1520*.822}px;left:{-84*.822}px;top:{-176*.822}px"></div>'
      f'<div class="abs" style="left:542px;top:66px;width:520px;height:418px;border:3px solid {BLUE};border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 14px 26px #0004"><div style="zoom:.82;padding-top:4px">{p}</div></div>')
def im2():
    P=lambda x,v:f'<div class="abs" style="left:{x}px;top:240px;transform:translateX(-50%);background:{BLUE};color:#fff;font-weight:700;font-size:24px;border-radius:34px;height:68px;line-height:68px;padding:0 26px;white-space:nowrap">{v}</div>'
    return (1520,1022,1,P(400,t('Tabs and groups not used','タブ・グループ未使用'))+P(1121,t('Using tabs and groups','タブ・グループ使用'))+f'<div class="abs" style="left:58px;top:344px">{panel(tabs([t("goods","商品")],0),bar(),head(),SKI())}</div><div class="abs" style="left:779px;top:344px;height:418px;overflow:hidden">{panel(tabs(),pills(on=0),bar(link=0,grp=0),head(),SKI())}</div>')
def im3():
    m=[('m1',91046),('m2',91045),('m3',91044)];rows='';f=lambda x:t(f'${x:,.2f}',f'¥{round(x*100):,}')
    C=[29,107,195,337,486,707,884,1031]
    for i,(im,n) in enumerate(m):
        y=246+81*i
        rows+=f'<div class="abs" style="left:18px;right:20px;top:{y}px;height:81px;border-bottom:1px solid #e4e4e4"></div><div class="abs {"sel" if i==2 else ""}" style="left:{C[0]+6}px;top:{y+32}px">{ck(1 if i==2 else None,17)}</div>'+''.join(f'<div class="abs" style="left:{x}px;top:{y+41}px;transform:translate(-50%,-50%);color:#555;white-space:nowrap">{v}</div>' for x,v in((C[1]+15,n),(C[2]+15,'brand'),(C[5]-40,'-'),(C[7]-3,t('On Sale','販売中'))))+f'<img class="abs" src="{A}{im}.png" style="left:{C[3]-33}px;top:{y+7}px;width:67px;height:67px;border-radius:4px;border:1px solid #ddd"><div class="abs" style="left:{C[3]+50}px;top:{y+15}px;line-height:19px">item {i+1}<div class="btn" style="height:23px;font-size:11px;padding:0 8px;border-color:#999;margin-top:4px;width:max-content">{t("View Details","詳細を見る")}</div></div><div class="abs" style="left:{C[6]-62}px;top:{y+17}px;line-height:15.500px;font-size:11.500px;white-space:nowrap">{t("Sales Price","販売価格")}: <s>{f(100)}</s><br>{t("Discount Rate","割引率")}: 10%<br>{t("Discounted Price","割引販売価格")}: {f(90)}</div>'
    H=[(C[0]+14,t('Select','選択')),(C[1]+15,t('Product ID','商品ID')),(C[2]+15,t('Brand Name','ブランド名')),(C[3],t('Thumbnail','サムネイル')),(C[4]+20,t('Product Name','商品名')),(C[5]-40,t('Product Code','商品コード')),(C[6],t('Price','価格')),(C[7]-3,t('Sales Status','販売状況'))]
    dt=lambda v,x:f'<div class="inp ph abs" style="left:{x}px;top:69px;width:136px;font-size:{t(12,11.5)}px">{v}{ic(CAL,15)}</div>'
    seg_=[t('Today','今日'),t('1 Week Ago','1週間前'),t('1 Month Ago','1ヶ月前'),t('1 Year Ago','1年前'),t('All','全体')]
    M=f'<div class="card md" style="left:387px;top:151px;width:1089px;height:606px;border-radius:20px;z-index:3"><div class="hd">{t("Link Product","商品をリンク")}{ic(X_,22)}</div>'\
      f'<b class="abs" style="left:15px;top:76px">{t("Registration Date","登録日")}</b>{dt(t("Select Start Date","開始日を選択"),150)}{dt(t("Select End Date","終了日を選択"),293)}<div class="abs row" style="left:436px;top:69px;height:32px;background:#eff0f2;border-radius:4px;padding:3px;color:#555;white-space:nowrap">'+''.join(f'<span style="padding:0 9px;line-height:26px;{"background:#fff;color:#111;font-weight:600;border-radius:4px;box-shadow:0 1px 3px #0002" if i==4 else ""}">{v}</span>' for i,v in enumerate(seg_))+'</div>'\
      f'<div class="abs" style="left:15px;right:20px;top:109px;border-top:1px solid #e4e4e4"></div><b class="abs" style="left:15px;top:126px">{t("Keywords","キーワード")}</b><div class="inp abs" style="left:150px;top:118px;width:112px">{t("Product Name","商品名")}{ic(DN,13)}</div><div class="inp ph abs" style="left:270px;top:118px;width:376px">{t("Please enter a search term.","検索語を入力してください。")}{ic(SR,17)}</div><span class="abs" style="right:86px;top:126px">{t("Reset","初期化")}</span><div class="btn abs" style="right:20px;top:119px;height:30px;color:#3b6cf0;border-color:#3b6cf0;font-weight:600">{t("Search","検索")}</div>'\
      f'<div class="abs" style="left:15px;right:20px;top:158px;border-top:1px solid #e4e4e4"></div><div class="abs row" style="left:15px;top:171px;gap:8px"><b>{t("Product List","商品一覧")}</b><span style="border:1px solid #bbb;background:#f3f5ff;color:#3b6cf0;font-weight:700;border-radius:12px;padding:1px 8px;font-size:12.500px">1/99</span></div>'\
      f'<div class="abs" style="left:15px;right:20px;top:206px;height:40px;background:#fafafa;border-top:1px solid #e4e4e4;border-bottom:2px solid #e8e8e8;font-weight:600;font-size:11px">'+''.join(f'<span class="abs" style="left:{x-15}px;top:11px;transform:translateX(-50%);white-space:nowrap">{v}</span>' for x,v in H)+f'</div>{rows}<div class="ft"><div>{t("Cancel","キャンセル")}</div><div class="p sv">{t("Save","保存")}</div></div></div>'
    P=panel(tabs([t('goods','商品')],0),bar(sw=t(168,140)),head(),''.join(f'<div class="cp" style="height:81px"><div style="margin-top:-8.5px">{item(i+1,*r)}</div></div>' for i,r in enumerate(FU)))
    return (1520,976,1,f'<div class="card" style="left:44px;top:35px;width:750px;height:500px;border-radius:0 0 22px 22px"><div style="zoom:1.096">{P}</div></div>'+M+'<div style="position:relative;z-index:6">'+'</div>'+ring('.search|.lk',11,12,hand='.93,.62,52')+ring('.sel .ck',9,9,hand='.55,.7,52').replace('class="hl"','class="hl" id="r2"')+ring('.sv',0,5,hand='.45,.7,52').replace('class="hl"','class="hl" style2').replace('style="border-radius:5px"','style="border-radius:5px;border-color:transparent;box-shadow:none"')+'<div id="ar"></div>')
def im4():return big(tabs(),pills(),bar(),head(),SKI(),blur=1,rings=ring('.pill.all',12,30,pop='.pill.all',zoom=2.08)+ring('.lk',9,24,pop='.lk',zoom=2.2))
def im5():return big(tabs(),pills(),bar(),head(),SKI(),rings=ring('.pill.all',12,30,pop='.pill.all',zoom=2.08)+ring('.gx',22,26,pop='.gx',zoom=2.08))
def im6():
    p='<div class="abs" id="dd" style="background:#fff;border-radius:12px;box-shadow:0 6px 24px #0003;font-size:27px;font-weight:500;padding:32px 40px;z-index:6;white-space:nowrap">'+t('Delete group','グループの削除')+'</div>'
    return big(tabs(),pills(),bar(more=1,sw=t(168,130)),head(),SKI(),blur=1,rings=ring('.pill.all',12,30,pop='.pill.all',zoom=2.08)+ring('.mo',10,24,pop='.mo',zoom=2.08)+p)
def im7():
    R=[('c1',12,0,212),('c2b',9,0,431),('c3',8,0,120),('c4',10,20,98)]
    P=panel(tabs([t('goods','商品')],0),bar(4),head(),''.join(f'<div class="cp" style="height:80px;border-bottom:1px solid #e4e4e4"><div style="margin-top:-9px">{item(i+1,*r,now=i in(1,3),on=int(i in(1,3)))}</div></div>' for i,r in enumerate(R)))
    y=50;F=''
    def f(lab,h,c,req=0,sub=''):
        nonlocal y,F;F+=f'<div class="f" style="top:{y}px;height:{h}px"><b>{lab}{"<sup>*</sup>" if req else ""}{sub}</b>{c}</div>';y+=h
    inp=lambda v,w,c='',cl='':f'<div class="inp {cl}" style="width:{w}px"><span>{v}</span><span class="ph">{c}</span></div>'
    f(t('Registration Date & Time / Registrant [ID]','登録日時 / 登録者 [ID]'),50,'2025-02-17 18:25 / test user [test]')
    f(t('Account','アカウント'),40,'test');f(t('Product Code','商品コード'),45,inp('',170,'0/30'));f(t('Brand Name','ブランド名'),45,inp('brand',548,'5/50'),1);f(t('Product Name','商品名'),45,inp('item 2',548,'6/100'),1)
    f(t('Sales Status','販売状態'),42,f'<i class="rd on"></i>{t("On Sale","販売中")}<i class="rd" style="margin-left:8px"></i>{t("Sold Out","売り切れ")}')
    F+=f'<div class="f" style="top:{y}px;height:172px;align-items:flex-start;padding-top:12px"><b>{t("Thumbnail","サムネイル")}<sup>*</sup><br><span style="font-weight:400">(1/15)</span></b><div><div class="row" style="gap:7px"><i class="rd on"></i>{t("Image","イメージ")}<i class="rd" style="margin-left:8px"></i>{t("Link","リンク")}<span style="font-size:10.500px;color:#555;margin-left:6px">{t("Format : JPG, JPEG, PNG / Recommended image size (1:1) : 1000px * 1000px / File size under 10MB","形式 : JPG, JPEG, PNG / 推奨画像サイズ(1:1) : 1000px * 1000px / 容量10MB以下")}</span></div><div class="row" style="gap:7px;margin-top:6px"><div style="width:90px;height:124px;border:1px solid #999;border-radius:5px;overflow:hidden;text-align:center"><img src="{A}c2b.png" style="width:88px;height:88px;display:block"><div class="row" style="justify-content:center;gap:12px;height:34px">'+ic('<path d="M8 5V5.100M8 12V12.100M8 19V19.100M15 5V5.100M15 12V12.100M15 19V19.100"/>',15,'#999',3)+ic('<path d="M4 6H20M9 6V3H15V6M6 6L7 21H17L18 6M10 10V17M14 10V17"/>',18,'#333')+f'</div></div><div style="width:90px;height:124px;border:1px solid #999;border-radius:5px;background:#fafafa;display:flex;align-items:center;justify-content:center">{ic("<path d=\'M12 4V20M4 12H20\'/>",15)}</div></div></div></div>';y+=172
    f(t('Currency Unit','通貨単位'),46,inp(t('USD ($)','JPY (¥)'),118).replace('<span class="ph"></span>',ic(DN,12))+f'<span class="ph">{t("Product Display Example) $10.00","商品表示例) ¥1,000")}</span>')
    f(t('Price Information','価格情報'),46,inp(t('Price','価格'),86).replace('<span class="ph"></span>',ic(DN,12))+f'<span style="margin-left:8px">{t("Sales Price","販売価格")}</span>'+inp(t('9.00','900'),130)+f'<span class="ck" style="margin-left:14px;width:16px;height:16px"></span>{t("Discounted Price","割引販売価格")}'+inp(f'<span class="ph">{t("Enter discount price","割引販売価格を入力")}</span>',150).replace('background:#fff','')+f'<span style="margin-left:12px">{t("Discount Rate(%)","割引率(%)")}</span>'+inp(f'<span class="ph">{t("Enter discount rate %","割引率%を入力")}</span>',150),1)
    M=f'<div class="card md" style="left:371px;top:256px;width:1109px;height:658px;border-radius:18px;border:2px solid #e2e2e2;z-index:6"><div class="hd" style="height:50px;padding:0 12px">{t("Product Details","商品詳細")}{ic(X_,18)}</div>{F}<div class="ft"><div>{t("Cancel","キャンセル")}</div><div class="p">{t("Save","保存")}</div></div></div>'
    return (1520,988,1,f'<div class="fr" style="left:40px;top:64px;width:681px;height:446px;border-width:2px;border-radius:8px;box-shadow:0 2px 6px #0002"><div style="zoom:.99">{P}</div></div>{M}'+poly([(243,295),(277,295),(277,615),(361,615)],1520,988,'r')+hand(190,327,46))
def im8():
    z=1.225;pl=pills([t('All','全体'),t('1-Seater','1人掛け'),'🌺'+t('2-Seater','2人掛け')+'🌺',t('4-Seater','4人掛け'),t('6-Seater','6人掛け'),t('Leather','レザー'),t('Aqua-Tex','アクアテックス'),'🦢'+t('Goose','グース'),t('Allergy Care Premium','アレルギーケア プレミアム')],None)
    P=panel(pl,bar(),head(),''.join(f'<div class="cp r{i}" style="height:84px"><div style="margin-top:-7px">{item(i+1,*r,now=i<2)}</div></div>' for i,r in enumerate(FU)))
    f=lambda x:t(f'${x:,.2f}',f'¥{round(x*100):,}');T=''
    B=f'<div class="btn" style="position:absolute;right:20px;height:38px;border-color:#ccc;font-size:14px;font-weight:600;padding:0 12px">{t("Buy","購入する")}</div>'
    for i,(im,v,d) in enumerate((('p1',220,50),('p2',50,50),('h4',99,10))):
        y=370+112*i;T+=f'<img class="abs" src="{A}{im}.png" style="left:20px;top:{y}px;width:98px;height:98px;border-radius:6px"><div class="abs" style="left:127px;top:{y}px;font-size:15px;line-height:20px"><span style="color:#777">brand</span>&nbsp; item {[1,2,4][i]}<div style="margin-top:22px;font-size:13px;line-height:18px;color:#999"><s>{f(v)}</s></div><div style="font-size:19px;line-height:23px"><span style="color:#f0433a">{d}%</span> <b>{f(v*(100-d)/100)}</b></div></div><div class="abs" style="left:{t(300,276)}px;top:{y+60}px">{ic("<path d=\'M12 20C5 15 3 12 3 8.500A4.500 4.500 0 0 1 12 7A4.500 4.500 0 0 1 21 8.500C21 12 19 15 12 20Z\'/>",21,"#555",1.6)}</div><div class="abs" style="right:0;top:{y+50}px">{B}</div>'
    g=[(t('All','全体'),0),('💖'+t('Allergy Care','アレルギーケア')+'💖',1),(t('2-Seater','2人掛け'),0),(t('Large Family','大家族向け'),0)]
    S=f'<div class="abs" style="left:0;right:0;top:219px;bottom:0;background:#fff;border-radius:16px 16px 0 0"></div><div class="abs" style="left:188px;top:234px;width:64px;height:5px;border-radius:3px;background:#ddd"></div><div class="abs row" style="left:0;right:0;top:252px;height:50px;border-bottom:1px solid #ddd;padding:0 20px;gap:24px;font-size:18px;font-weight:700"><span style="line-height:49px;border-bottom:2px solid #222;height:50px">{t("Products","商品")} <span style="color:#f0433a">21</span></span><span style="color:#777;font-weight:600">{t("Coupons","クーポン")}</span><span style="flex:1"></span>{ic(X_,24)}</div><div class="abs row" style="left:20px;top:316px;width:352px;overflow:hidden;gap:6px;font-size:14.500px;color:#666;white-space:nowrap">'+''.join(f'<span style="height:39px;line-height:37px;border:1px solid #e2e2e2;border-radius:20px;padding:0 10px;{"background:#333;color:#fff;font-weight:600" if o else ""}">{v}</span>' for v,o in g)+f'</div><div class="abs" style="left:386px;top:324px">{ic(LI,24,"#444")}</div>{T}<div class="abs row" style="left:20px;right:20px;top:714px;height:44px;background:#f7f7f7;border-radius:8px;justify-content:space-between;padding:0 14px;color:#f0433a;font-size:{t(13,12)}px;white-space:nowrap"><span>{t("Prices and benefits may change after the live ends.","ライブ終了後、価格や特典が変更される場合があります。")}</span>{ic(X_,18)}</div>'
    ph=f'<div class="abs" style="left:996px;top:63px;width:442px;height:786px;border:3px solid #dcdcdc;border-radius:22px;overflow:hidden;background:#fff"><div class="abs" style="left:-3px;top:-3px;width:442px;height:786px"><img class="abs" src="{A}phone_top.png" style="left:0;top:0"><div class="abs" style="left:69px;top:12px;color:#fff;font-size:18px;font-weight:700">Summer beauty picks</div><div class="abs" style="left:170px;top:41px;color:#eee;font-size:14.500px">・▶{t("46K","4.6万")}</div><div class="abs" style="left:202px;top:99px;color:#eee;font-size:{t(14,12)}px;white-space:nowrap">{t("Unmute","音声オン")}</div>{S}</div></div>'
    c=f'<div class="card" style="left:76px;top:168px;width:838px;height:628px;border-radius:0 0 22px 22px"><div style="zoom:{z}">{P}</div><div class="abs" style="left:0;right:0;top:0;height:120px;background:linear-gradient(#fffe,#fff0)"></div></div>'
    return (1520,908,1,c+ph+ring('.r0 .ckc .ck',9,6,hand='.6,.55,56')+ring('.r1 .ckc .ck',9,6,hand='.6,.55,56')+f'<div class="hl" style="left:993px;top:418px;width:452px;height:242px;border-width:7px;border-radius:7px;box-shadow:none"></div><div id="ln"></div>')
def im9():
    s=''.join(item(i+1,*r,sold=i==1) for i,r in enumerate(SK))
    return small(tabs(),pills(),bar(),head(),s,rings='<div id="col" data-c="5" data-h="2"></div>')
def im10():return small(tabs(),pills(),bar(),head(),SKI(),W=924,rings='<div id="col" data-c="6" data-h="0"></div>')
def im11():return small(tabs(),pills(),bar(),head(),SKI(),W=924,H=658,rings=ring('.search|.lk',9,18,hand=t('.62,.6,60','.60,.6,60')))
AFTER='''(W)=>{const q=s=>document.querySelector(s).getBoundingClientRect(),B='#0019ff';
const P=(pts,ar)=>{const [x,y]=pts[pts.length-1],s=13;const h=ar=='r'?`M${x-s} ${y-s}L${x} ${y}L${x-s} ${y+s}`:ar=='d'?`M${x-s} ${y-s}L${x} ${y}L${x+s} ${y-s}`:'';const d=document.createElement('div');d.innerHTML=`<svg class="dot" style="left:0;top:0" width="${W[0]}" height="${W[1]}" fill="none" stroke="${B}" stroke-width="4"><path stroke-dasharray="4.5 3.6" d="M${pts.map(p=>p.join(' ')).join('L')}"/><path d="${h}"/></svg>`;document.body.appendChild(d)};
if(document.querySelector('#dd')){const m=q('.mo'),d=document.querySelector('#dd');d.style.left=(m.left-30)+'px';d.style.top=(m.bottom+26)+'px'}
if(document.querySelector('#ar')){const r=q('.hl'),g=q('.gx');const x=(r.right+g.left)/2;P([[r.right+6,r.top+r.height/2],[x,r.top+r.height/2],[x,150]],'d')}
if(document.querySelector('#ln')){const a=document.querySelectorAll('.hl'),r0=a[0].getBoundingClientRect(),r1=a[1].getBoundingClientRect(),x=r0.left+7,yy=q('.r2').top;P([[x,r0.bottom],[x,r1.top]]);P([[x,r1.bottom],[x,yy],[990,yy]],'r')}
const c=document.querySelector('#col');if(c){const el=[...document.querySelectorAll(c.dataset.c=='5'?'.it .sg':'.it .tgc')].map(e=>e.getBoundingClientRect()),h=q('.head'),n=[...document.querySelectorAll('.head span')][+c.dataset.c].getBoundingClientRect(),f=q('.fr');const x0=Math.min(n.left,...el.map(e=>e.left))-4,x1=Math.max(n.right,...el.map(e=>e.right))+4;const d=document.createElement('div');d.className='hl';d.style.cssText=`left:${x0}px;top:${h.top-9}px;width:${x1-x0}px;height:${f.bottom-h.top+18}px;border-radius:16px`;document.body.appendChild(d);
const e=el[+c.dataset.h],i=new Image();i.className='hand';i.src=document.body.dataset.hand;i.style.cssText=`height:54px;left:${e.left+e.width*(c.dataset.c=='5'?.72:.62)-10}px;top:${e.top+e.height*.55}px`;document.body.appendChild(i)}}'''
if __name__=='__main__':
    only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(1,12)
    with sync_playwright() as p:
        b=p.chromium.launch()
        for L in('en','ja'):
            for n in only:
                W,H,s,h=globals()[f'im{n}']();f=f'/tmp/lcp_{L}_{n}.html'
                open(f,'w').write(f'<!doctype html><html lang="{L}"><meta charset="utf-8"><style>{CSS}</style><body data-hand="file://{HERE}/pointer.png">{h}</body></html>')
                g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=s);g.goto('file://'+f);g.evaluate('document.fonts.ready');g.evaluate(JS);g.evaluate(AFTER,[W,H]);g.wait_for_timeout(300)
                d=f'{OUT}/liveconsole-product/{L}/';os.makedirs(d,exist_ok=True);g.screenshot(path=d+f'{n:02d}.png');g.close()
        b.close()
