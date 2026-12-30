# vod-to-live 한국어 이미지 (1·2·5·6번). relive_images.py의 그림을 그대로 쓰고 글자만 한국어로 바꿈
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__));__file__=HERE+'/relive_images.py'
exec(open(HERE+'/relive_images.py').read().split("\nif __name__=='__main__':")[0])
K={'Scheduled Live':'예정된 라이브','Live Scheduling':'라이브 편성','Account':'계정','Service Admin':'서비스 관리자','Service Manager':'서비스 매니저','Service Operator':'서비스 운영자','Live Streaming':'실시간 라이브','VOD Live':'VOD 라이브','Basic Information':'기본 정보','Live Broadcast Settings':'라이브 방송 설정','Approval Status':'승인 상태','Pending Approval':'승인대기','Select Video':'영상 선택','Add':'추가','Edit':'수정','Cancel':'취소','Save':'저장','Confirm':'확인','Keyword':'키워드','Reset':'초기화','Search':'검색','Select':'선택','Number':'번호','Live Date':'라이브일','Live Preview Image':'라이브 예고 이미지','Title':'타이틀','Aspect Ratio':'화면비율','Number of Products':'상품수','Curation':'모아보기','Public':'공개','Private':'비공개','Total Play Time':'총재생 시간','Display Status':'전시상태','Replay':'다시보기',
'You can select a VOD that has ended (replay) or an uploaded VOD.':'라이브가 종료된 VOD(다시보기) 혹은 업로드한 VOD를 선택할 수 있습니다.','Only live broadcasts with an approved status can be selected.':'예정된 라이브 상태가 승인완료 상태만 선택 가능합니다.',
'If the selected scheduled live is changed to pending approval, rejected, or deleted, the scheduled VOD live will be automatically canceled.':'선택한 예정된 라이브가 승인대기, 반려, 삭제로 변경 시 편성한 VOD 라이브는 자동 취소 처리됩니다.'}
K.update(zip(['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],'월화수목금토일'))
def t(e,j):return K[e] if isinstance(e,str) else j
TI[0],TI[1],TI[2],TI[5]='뷰티 라이브','겨울 보습 케어 라이브','연말 선물 특가 라이브','주방가전 특가 라이브'
CSS3=CSS3.replace('Noto Sans CJK JP','Noto Sans CJK KR')
d=sys.argv[1];os.makedirs(d,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);pg=b.new_page(viewport={'width':1700,'height':1400},device_scale_factor=2)
    LG='ko'
    for k in(1,2,5,6):
        h=rim(k).replace('>test<','>모비두(mobidoo)<').replace('left:40px;top:34px','left:66px;top:36px')
        pg.set_content(f'<!DOCTYPE html><html lang=ko><style>{CSS3}</style><div id=r>{h}</div>');pg.wait_for_timeout(200)
        pg.locator('#r').screenshot(path=f'{d}/vod-to-live_ko_{k:02d}.png')
