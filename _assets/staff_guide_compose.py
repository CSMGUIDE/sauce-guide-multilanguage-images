# staff-guide 28장 중 다른 페이지 이미지를 다시 쓰는 것 (새로 그리는 1·2·3·5·25·28번은 staff_images.py g1,g2,g3,g5,g25,g28)
# 사용: python3 staff_guide_compose.py <출력폴더>   (출력폴더/staff-guide/<en|ja>/NN.png)
import os,sys,shutil
from PIL import Image,ImageDraw,ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';O=sys.argv[1]
L='live-operation-information'
MAP={4:('staff-role',10),6:(L,3),7:(L,4),8:(L,5),9:(L,6),11:(L,7),12:(L,8),13:(L,9),14:(L,10),15:(L,11),16:(L,12),17:(L,13),19:(L,16),20:(L,18),21:(L,19),22:(L,20),23:(L,21),24:(L,1),26:('webhard',3),27:('webhard',4)}
def ring(im,b,r=8,w=4):
    g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle([b[0],b[1]+5,b[2],b[3]+5],r,outline=(0,25,255,150),width=8)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(5)));ImageDraw.Draw(im).rounded_rectangle(b,r,outline=(0,25,255,255),width=w)
for l in('en','ja'):
    d=f'{O}/staff-guide/{l}/';os.makedirs(d,exist_ok=True)
    for n,(p,k) in MAP.items():
        src=f'{O}/{p}/{l}/{k:02d}.png';src=src if os.path.exists(src) else f'{R}{p}/{l}/{k:02d}.png';shutil.copy(src,d+f'{n:02d}.png')
    # 10: 스탭 불러오기 창 위쪽 + 스탭 그룹 강조
    im=Image.open(f'{R}{L}/{l}/08.png').convert('RGBA').crop((0,0,1325,482));c=im.crop((62,171,222,207)).copy()
    ring(im,(56,166,228,212));im.alpha_composite(c,(62,171));ring(im,(56,166,228,212));im.convert('RGB').save(d+'10.png')
    # 18: 상품 정보 (탭 사용 여부 강조를 빼고 등록 버튼 3개만 강조)
    im=Image.open(f'{R}{L}/{l}/15.png').convert('RGB');q=Image.open(f'{R}{L}/{l}/18.png').convert('RGB');im.paste(q.crop((900,20,1320,112)),(900,20));im.save(d+'18.png')
