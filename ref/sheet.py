import sys
from PIL import Image, ImageDraw, ImageFont
# sheet.py out start end step cols width [dir]
out,s,e,st,c,w=sys.argv[1],*map(int,sys.argv[2:7]); d=sys.argv[7] if len(sys.argv)>7 else 'f960'
fr=list(range(s,e+1,st)); im=Image.open(f'{d}/{fr[0]:05d}.jpg'); h=round(w*im.height/im.width)
R=-(-len(fr)//c); S=Image.new('RGB',(c*w,R*h)); D=ImageDraw.Draw(S); F=ImageFont.truetype('arial.ttf',max(13,w//22))
for i,f in enumerate(fr):
    im=Image.open(f'{d}/{f:05d}.jpg').resize((w,h),Image.LANCZOS); x,y=i%c*w,i//c*h; S.paste(im,(x,y))
    D.rectangle((x,y,x+w//5,y+w//18),fill=(0,0,0)); D.text((x+3,y),f'{f} {f/60:.2f}',fill=(255,255,0),font=F)
S.save(out,quality=88)
