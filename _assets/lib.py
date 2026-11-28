# 가이드 이미지 강조 효과 도우미 (테두리 #0019FF, 버튼 확대, 손 아이콘, 말풍선, 프레임)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import glob, os
T=''  # 캡처 파일이 있는 폴더 경로 (끝에 / 포함)로 바꿔서 사용
BLUE=(0,0x19,0xFF)
def latest(n):
    fs=sorted(glob.glob(T+'*'),key=os.path.getmtime)
    return fs[-n:]
def stitch(tiles,size,bg='white'):
    c=Image.new('RGB',size,bg)
    for f,x,y in tiles: c.paste(Image.open(f).convert('RGB'),(x,y))
    return c
def rmask(size,r):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,size[0]-1,size[1]-1],r,fill=255); return m
def glow_box(img,box,r=10,width=3,pad=4):
    x,y,w,h=box
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.rounded_rectangle([x-pad,y-pad,x+w+pad,y+h+pad],r,outline=BLUE+(150,),width=8)
    inner=img.crop((x-pad+width,y-pad+width,x+w+pad-width+1,y+h+pad-width+1))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    img.paste(inner,(x-pad+width,y-pad+width))
    ImageDraw.Draw(img).rounded_rectangle([x-pad,y-pad,x+w+pad,y+h+pad],r,outline=BLUE+(255,),width=width)
def pop(img,src,box,scale=1.35,radius=6):
    x,y,w,h=box
    el=src.crop((x,y,x+w,y+h)).resize((round(w*scale),round(h*scale)),Image.LANCZOS)
    W,H=el.size; cx,cy=x+w/2,y+h/2; nx,ny=round(cx-W/2),round(cy-H/2); r=round(radius*scale)
    sh=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([nx-2,ny+2,nx+W+2,ny+H+6],r+2,fill=BLUE+(110,))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    e=el.convert('RGBA'); e.putalpha(rmask(el.size,r)); img.alpha_composite(e,(nx,ny))
    ImageDraw.Draw(img).rounded_rectangle([nx-2,ny-2,nx+W+1,ny+H+1],r+2,outline=BLUE+(255,),width=3)
    return nx,ny,W,H
_P=Image.open(__import__('os').path.join(__import__('os').path.dirname(__file__),'pointer.png')).convert('RGBA')
def pointer(img,rect,target_h=56,fx=0.5,fy=0.55):
    s=target_h/_P.height; p=_P.resize((round(_P.width*s),round(_P.height*s)),Image.LANCZOS)
    a=p.getchannel('A')
    for yy in range(p.height):
        xs=[xx for xx in range(p.width) if a.getpixel((xx,yy))>128]
        if xs: tipx=sum(xs)/len(xs); tipy=yy; break
    nx,ny,W,H=rect
    img.alpha_composite(p,(round(nx+W*fx-tipx),round(ny+H*fy-tipy)))
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def find_font():
    return '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def _unused():
    import subprocess
    for f in ['Inter-Bold','Pretendard-Bold','NotoSans-Bold','DejaVuSans-Bold']:
        r=subprocess.run(['fc-match','-f','%{file}',f],capture_output=True,text=True).stdout
        if r: return r
    return FONT
def callout(img,text,tip,size=22,side='left'):
    """blue speech bubble pointing right to tip (x,y)"""
    f=ImageFont.truetype(find_font(),size)
    d=ImageDraw.Draw(img); tw=d.textlength(text,font=f); h=size*2.2; w=tw+size*1.6
    x1=tip[0]-14; x0=x1-w; y0=tip[1]-h/2
    d.rounded_rectangle([x0,y0,x1,y0+h],h/2,fill=BLUE+(255,))
    d.polygon([(x1-6,tip[1]-10),(tip[0],tip[1]),(x1-6,tip[1]+10)],fill=BLUE+(255,))
    d.text((x0+size*0.8,tip[1]),text,font=f,fill='white',anchor='lm')
def frame(img,crop,out,r=14,m=28,border=True):
    c=img.crop(crop).convert('RGBA'); W,H=c.size
    o=Image.new('RGBA',(W+2*m,H+2*m),(255,255,255,255)); c.putalpha(rmask(c.size,r)); o.alpha_composite(c,(m,m))
    if border: ImageDraw.Draw(o).rounded_rectangle([m-1,m-1,m+W,m+H],r+1,outline=(215,216,233,255),width=2)
    o.convert('RGB').save(out); print(out,o.size); return o
