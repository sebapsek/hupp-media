from PIL import Image, ImageDraw
A='assets/'
def L(n): return Image.open(A+n+'.png').convert('RGBA')
S=4  # supersample
W,H=900*S//2,800*S//2
def compose(mouth='mouth_smile', look=(0,0), out='hupp.png'):
    W,H=1800,1600
    c=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(c)
    body=L('body').resize((900,900),Image.LANCZOS)
    bx,by=520,380
    # bag behind-left
    bag=L('bag').resize((560,526),Image.LANCZOS)
    c.alpha_composite(bag,(130,830))
    db=ImageDraw.Draw(c)
    for (x,y,col) in [(300,1010,(93,107,140)),(400,960,(93,107,140)),(470,1060,(224,163,10)),(330,1120,(185,180,205)),(430,1160,(93,107,140)),(250,1080,(255,201,60))]:
        db.ellipse((x,y,x+70,y+70),fill=col+(255,))
    # hose + nozzle up-right
    hose_len=600
    hose=Image.new('RGBA',(hose_len,110),(0,0,0,0)); hd=ImageDraw.Draw(hose)
    hd.rounded_rectangle((0,0,hose_len,110),55,fill=(48,112,178,255))
    for i in range(5): hd.ellipse((60+i*95,42,86+i*95,68),fill=(120,170,220,255))
    hose=hose.rotate(52,expand=True,resample=Image.BICUBIC)
    c.alpha_composite(hose,(1000,170))
    noz=L('nozzle').resize((200,440),Image.LANCZOS).rotate(-38,expand=True,resample=Image.BICUBIC)
    c.alpha_composite(noz,(1270,20))
    # shadow
    d.ellipse((620,1230,1380,1360),fill=(0,0,0,40))
    # wheels
    wh=L('wheel').resize((230,230),Image.LANCZOS)
    c.alpha_composite(wh,(600,1110)); c.alpha_composite(wh,(1180,1110))
    c.alpha_composite(body,(bx,by))
    cx,cy=bx+450,by+450
    eye=L('eye').resize((230,230),Image.LANCZOS); pup=L('pupil').resize((120,120),Image.LANCZOS)
    for ex in (cx-170,cx+170):
        c.alpha_composite(eye,(ex-115,cy-120-115))
        c.alpha_composite(pup,(ex-60+look[0],cy-120-60+look[1]))
    for x0 in (cx-345,cx+135):
        d2=ImageDraw.Draw(c); d2.ellipse((x0,cy-15,x0+210,cy+185),fill=(214,132,155,255))
    m=L(mouth); m=m.resize((int(m.width*3.6),int(m.height*3.6)),Image.LANCZOS)
    c.alpha_composite(m,(cx-m.width//2,cy+70))
    c=c.crop(c.getbbox())
    c.save('assets/'+out)
    return c
compose()
compose(look=(25,-25),out='hupp_up.png')
