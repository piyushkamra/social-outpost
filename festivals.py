"""Make festival banners and add them to posts.csv (approved=no).
Usage: python festivals.py --brand "My Business" --base-url https://raw.githubusercontent.com/USER/banners/main/
"""
import argparse, csv, os, random
from PIL import Image, ImageDraw, ImageFont
FESTIVALS = [
 ("2027-01-01","new-year","Happy New Year 2027","New goals. New growth. Best wishes!","#0b1437","#ffd166"),
 ("2027-01-15","makar-sankranti","Happy Makar Sankranti","May your success fly high","#0f5e8c","#ffd166"),
 ("2027-01-26","republic-day","Happy Republic Day","Proud to be Indian","#0a2a5e","#ff9933"),
 ("2027-03-10","eid","Eid Mubarak","Wishing you peace and joy","#0b3d2e","#e9c46a"),
 ("2027-03-23","holi","Happy Holi","Add colour and joy to life","#6a1b9a","#ffeb3b"),
 ("2027-08-15","independence-day","Happy Independence Day","Jai Hind","#0b4d24","#ff9933"),
 ("2027-08-17","raksha-bandhan","Happy Raksha Bandhan","Celebrating the bond of love","#8e1c4a","#ffd166"),
 ("2027-08-25","janmashtami","Happy Janmashtami","May joy fill your home","#14296b","#f4d35e"),
 ("2027-09-04","ganesh-chaturthi","Happy Ganesh Chaturthi","Ganpati Bappa Morya","#8c2f0d","#ffd166"),
 ("2027-10-02","gandhi-jayanti","Gandhi Jayanti","Truth. Peace. Service.","#3e3a32","#f1e3c6"),
 ("2027-10-09","dussehra","Happy Dussehra","May good always win","#7a0c0c","#ffc300"),
 ("2027-10-29","diwali","Happy Diwali","Light, health and prosperity to you","#2b0a3d","#ffb703"),
 ("2027-11-14","guru-nanak-jayanti","Happy Gurpurab","Blessings of Guru Nanak Dev Ji","#0d3b66","#f4d35e"),
 ("2027-12-25","christmas","Merry Christmas","Wishing you warmth and cheer","#0f4d2e","#ff6b6b"),
]
def font(size):
    for name in ("DejaVuSans-Bold.ttf", "arialbd.ttf"):
        try: return ImageFont.truetype(name, size)
        except OSError: pass
    return ImageFont.load_default(size)
def text(draw, value, y, size, colour):
    while draw.textlength(value, font=font(size)) > 920: size -= 2
    draw.text((540, y), value, font=font(size), fill=colour, anchor="mm")
def banner(path, title, wish, bg, accent, brand):
    img=Image.new("RGB",(1080,1080),bg); d=ImageDraw.Draw(img); rnd=random.Random(title)
    for _ in range(160):
        x,y=rnd.randint(60,1020),rnd.choice([rnd.randint(60,310),rnd.randint(770,900)]); r=rnd.randint(2,8)
        d.ellipse((x-r,y-r,x+r,y+r),fill=accent)
    d.rectangle((30,30,1050,1050),outline=accent,width=6)
    words=title.split(); head,main=(words[0]," ".join(words[1:])) if len(words)>2 else ("",title)
    text(d,head,390,64,"white"); text(d,main,520,110,accent); text(d,wish,660,42,"white"); text(d,brand,970,44,accent)
    img.save(path,"JPEG",quality=92)
def main():
    p=argparse.ArgumentParser(); p.add_argument("--brand",default=""); p.add_argument("--base-url",default="https://CHANGE-ME/"); a=p.parse_args()
    os.makedirs("banners",exist_ok=True)
    with open("posts.csv",newline="",encoding="utf-8-sig") as f: reader=csv.DictReader(f); fields,rows=reader.fieldnames,list(reader)
    by_id={r["id"]:r for r in rows}
    for date,slug,title,wish,bg,accent in FESTIVALS:
        banner(f"banners/{slug}.jpg",title,wish,bg,accent,a.brand); key,url=f"fest-{slug}",a.base_url.rstrip("/") + f"/{slug}.jpg"
        if key not in by_id:
            caption=f"{title}! {wish}."+(f" - {a.brand}" if a.brand else "")
            rows.append(dict(id=key,publish_at=f"{date} 09:00",image_url=url,caption=caption,approved="no",fb_status="",ig_status=""))
        elif by_id[key]["approved"].strip().lower()!="yes": by_id[key]["image_url"]=url
    with open("posts.csv","w",newline="",encoding="utf-8") as f: w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    print(f"{len(FESTIVALS)} banners ready in banners/")
if __name__=="__main__": main()
