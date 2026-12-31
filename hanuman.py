"""Gratitude banner. Usage: python hanuman.py [hanuman_photo.jpg]
Needs Pillow with Raqm and a Devanagari font (FreeSerif here)."""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageOps
FONT="/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf"
img=Image.new("RGB",(1080,1350),"#8f2408"); d=ImageDraw.Draw(img)
for i in range(36):
    if i%2==0:
        a,b=i*math.tau/36,(i+1)*math.tau/36
        d.polygon([(540,500),(540+1500*math.cos(a),500+1500*math.sin(a)),(540+1500*math.cos(b),500+1500*math.sin(b))],fill="#a32e09")
d.rectangle((28,28,1052,1322),outline="#ffd166",width=8)
def text(value,y,size,colour="white"):
    f=ImageFont.truetype(FONT,size)
    while d.textlength(value,font=f)>960: size-=2; f=ImageFont.truetype(FONT,size)
    d.text((540,y),value,font=f,fill=colour,anchor="mm")
text("॥ जय श्री राम ॥",110,66,"#ffd166")
box=(230,200,850,860); mask=Image.new("L",(620,660),0); m=ImageDraw.Draw(mask)
m.ellipse((0,0,619,619),fill=255); m.rectangle((0,310,619,659),fill=255)
if len(sys.argv)>1:
    photo=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
    img.paste(ImageOps.fit(photo,(620,660),centering=(0.5,0.3)),box[:2],mask)
else:
    img.paste(Image.new("RGB",(620,660),"#5c1503"),box[:2],mask)
    d.ellipse((380,270,700,570),fill="#f2b134",outline="#ffe29a",width=8)
    for x in (460,540,620): d.arc((x-45,280,x+45,560),90,270,fill="#b9770e",width=7)
    d.polygon([(540,215),(505,275),(575,275)],fill="#ffe29a")
    d.rounded_rectangle((515,560,565,800),20,fill="#f2b134")
    for y in (575,760): d.rounded_rectangle((480,y,600,y+30),12,fill="#ffe29a")
    d.ellipse((505,790,575,845),fill="#f2b134")
text("हे बजरंगबली,",940,58,"#ffd166"); text("बीते साल के लिए धन्यवाद!",1030,72)
text("नए साल 2027 में भी",1135,54); text("अपनी कृपा बनाए रखें",1210,54); text("जय बजरंगबली",1285,36,"#ffd166")
img.save("hanuman-2027.jpg",quality=92)
