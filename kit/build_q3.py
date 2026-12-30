from car import page
import json
def bug(img,x,y,w,label=None,rot=0,lc='var(--navy)',extra=''):
    s=f'<img class="big" src="assets/{img}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">'
    if label is not None:
        sz=int(w*0.62)
        s+=f'<div class="abs" style="left:{x+w//2-sz//2}px;top:{y+int(w*1.02)}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;border:5px solid {lc};display:flex;align-items:center;justify-content:center;font-family:Baloo;font-weight:800;font-size:{int(sz*0.55)}px;color:{lc}">{label}</div>'
    return s
def hupp(x,y,w,f='hupp.png'): return f'<img class="big" src="assets/{f}" style="left:{x}px;top:{y}px;width:{w}px">'
def title(k,kc,t,top=110,size=100): return f'<div class="k {kc}" style="top:{top}px">{k}</div><div class="abs h t" style="top:{top+50}px;font-size:{size}px">{t}</div>'
def tile(x,y,s,txt,col,bg='#fff'):
    return f'<div class="abs h" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:{s//5}px;background:{bg};display:flex;align-items:center;justify-content:center;font-size:{int(s*0.62)}px;color:{col};box-shadow:0 8px 0 #1E2A4414">{txt}</div>'
def card(x,y,w,h,inner,bg='#fff'): return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:40px;background:{bg};box-shadow:0 8px 0 #1E2A440f">{inner}</div>'
POSTS=[]
def P(id_,cls,inner,caption,alt):
    page(f'q3_{id_}.html',cls,inner); POSTS.append(dict(id=id_,caption=caption,alt=alt))
TAIL="\n\n📲 Hupp! Google Play'de ücretsiz, link profilde! (Şimdilik sadece Android)\n\n"

# 1 Dörder dörder
P('01','bg-b',title('RİTMİK SAYMA','blue','Dörder dörder!')+''.join(bug('firefly.png',90+i*235,540,180,str(n),[-4,5,-3,0][i],'var(--blue)') for i,n in enumerate([4,8,12,'?']))+'<div class="cs" style="top:900px">4, 8, 12… sıradaki ateş böceği?</div>'+hupp(380,1000,300),
 "Dörder dörder sayıyoruz: 4, 8, 12… 🔢✨\n\nSıradaki ateş böceğinin sırtında hangi sayı olmalı? Büyük kardeşler için meydan okuma! Cevabı yorumlara yazın 👇"+TAIL+"#hupp #ritmiksayma #matematikoyunu #2sınıf #oyunlaöğrenme",
 "Sırtında 4, 8, 12 ve soru işareti yazan ateş böcekleri: sıradaki sayı hangisi?")
# 2 Kamp ateşi sayma
pos=[(110,430,-6),(330,390,5),(560,440,-4),(800,400,6),(140,700,4),(820,690,-5),(470,620,3)]
P('02','bg-m',title('KAMP ORMANI','mintd','Kaç ateş böceği var?',size=92)
 +'<img class="big" src="assets/pine.png" style="left:-30px;top:830px;width:200px"><img class="big" src="assets/pine.png" style="left:900px;top:820px;width:200px">'
 +'<img class="big" src="assets/campfire.png" style="left:420px;top:800px;width:240px">'
 +''.join(bug('firefly.png',x,y,140,None,r) for x,y,r in pos)
 +bug('fly_w.png',330,690,110,None,-6)+bug('fly_w.png',640,330,110,None,6)
 +'<div class="cs" style="top:1230px">Sinekleri sayma, sadece ateş böceklerini!</div>',
 "Kamp ateşinin etrafı ışıl ışıl! 🏕️✨\n\nBu resimde kaç ateş böceği var? Dikkat: aralarına sinekler de karışmış, onları saymıyoruz 😉 👇"+TAIL+"#hupp #saymaoyunu #dikkatoyunu #okulöncesietkinlik #kampormanı",
 "Kamp ateşi ve çam ağaçlarının etrafında uçan ateş böcekleri ve aralarına karışmış iki sinek: kaç ateş böceği var?")
# 3 Toplama 5+3
P('03','bg-y',title('TOPLAMA','gold','Hepsi kaç tane?')
 +''.join(bug('firefly.png',x,y,120,None,r) for x,y,r in [(80,430,-5),(220,420,6),(360,450,-3),(140,560,4),(290,580,-6)])
 +'<div class="abs h" style="left:480px;top:480px;font-size:140px">+</div>'
 +''.join(bug('bee_w.png',x,y,150,None,r) for x,y,r in [(630,420,5),(820,450,-5),(720,590,3)])
 +'<div class="abs h" style="left:0;right:0;top:850px;text-align:center;font-size:120px">5 + 3 = <span class="gold">?</span></div>'+hupp(400,1010,280),
 "5 ateş böceği + 3 arı = kaç böcek? ✨🐝\n\nİpucu: büyük sayıdan başlayın, 5'ten sonra 3 adım ileri sayın! 👇"+TAIL+"#hupp #toplama #ilerisayma #okulahazırlık #matematikoyunu",
 "Beş ateş böceği ve üç arı, altında 5 artı 3 eşittir soru işareti yazıyor.")
# 4 KELEBEK harf sayma
P('04','bg-p',title('HARF OYUNU','pinkd','Kaç tane E var?')
 +''.join(tile(60+i*140,480,124,c,'#C2577A') for i,c in enumerate('KELEBEK'))
 +'<div class="cs" style="top:700px">Bu kelimede E harfini say!<br>Sonra kelimeyi yüksek sesle oku!</div>'+hupp(380,930,320),
 "Gözler harflerde! 👀🔤\n\nK-E-L-E-B-E-K kelimesinde kaç tane E harfi var? Okumaya yeni başlayanlar parmakla gösterip saysın 👇"+TAIL+"#hupp #harföğreniyorum #okumayazma #1sınıf #harfoyunu",
 "KELEBEK kelimesinin harf kartları: kelimede kaç tane E harfi var?")
# 5 ÇİÇEK karışık harf
P('05','bg-c',title('KELİME KUR','mintd','Harfleri sırala!')
 +''.join(tile(110+i*178,470,156,c,'var(--mintd)') for i,c in enumerate(['E','Ç','K','İ','Ç']))
 +'<div class="cs" style="top:700px">İpucu: Hupp\'ın 2. dünyasında<br>her yerde bunlardan var!</div>'
 +''.join(f'<img class="big" src="assets/flower.png" style="left:{x}px;top:{y}px;width:{w}px">' for x,y,w in [(90,960,120),(230,1010,100),(860,980,110)])+hupp(380,940,320),
 "Harfler karıştı: E, Ç, K, İ, Ç 🔤🌸\n\nDoğru sıralayınca Çiçek Bahçesi'nde her yerde gördüğümüz bir şeyin adı çıkıyor. Bulan yazsın 👇"+TAIL+"#hupp #kelimeoyunu #okumayazma #türkçeoyun #2sınıf",
 "Karışık harf kartları E, Ç, K, İ, Ç ve çiçekler: doğru sıralanınca hangi kelime çıkar?")
# 6 Örüntü ABC
seq=['bee_w.png','firefly.png','fly_w.png','bee_w.png','firefly.png']
P('06','bg-m',title('ÖRÜNTÜ','mintd','Sırada kim var?')
 +''.join(bug(f,60+i*170,560,140,None,0) for i,f in enumerate(seq))
 +'<div class="abs h" style="left:910px;top:545px;width:150px;height:150px;border-radius:32px;border:7px dashed var(--mintd);display:flex;align-items:center;justify-content:center;font-size:100px;color:var(--mintd)">?</div>'
 +'<div class="cs" style="top:800px">Arı, ateş böceği, sinek, arı, ateş böceği…</div>'+hupp(380,960,320),
 "Üçlü örüntü! 🐝✨🪰🐝✨…\n\nArı, ateş böceği, sinek, arı, ateş böceği… Sıradaki kutuya hangi böcek gelmeli? 👇"+TAIL+"#hupp #örüntü #bulmaca #mantıkoyunu #okulöncesietkinlik",
 "Arı, ateş böceği, sinek, arı, ateş böceği ve soru işaretli boş kutu: sıradaki böcek hangisi?")
# 7 Ekransız: mutfakta sayma avı
P('07','bg-y',title('EKRANSIZ ETKİNLİK','gold','Mutfakta sayma avı',size=96)
 +'<div class="box" style="top:430px"><div style="font-size:44px;font-weight:800;line-height:1.4">1. Masaya kaşık, çatal ve bardak koyun<br>2. Çocuk her birini ayrı ayrı saysın<br>3. Hangisi daha çok, hangisi daha az?<br>4. Bir tane ekleyin: şimdi kaç oldu?</div></div>'
 +hupp(90,920,320)+bug('fly_w.png',640,980,140,None,-6)+bug('gold_w.png',820,1010,130,None,8),
 "Akşam yemeği öncesi ekransız bir oyun: mutfakta sayma avı! 🥄🍴\n\n1️⃣ Masaya birkaç kaşık, çatal ve bardak koyun\n2️⃣ Çocuk her birini ayrı ayrı saysın\n3️⃣ Hangisi daha çok, hangisi daha az?\n4️⃣ Bir tane ekleyin ya da çıkarın: şimdi kaç oldu?\n\nKaydedin, bu akşam deneyin 📌"+TAIL+"#hupp #ekransızetkinlik #evdeetkinlik #saymaoyunu #okulöncesietkinlik",
 "Ekransız etkinlik adımları: kaşık, çatal ve bardakları sayın, karşılaştırın, bir tane ekleyip yeniden sayın.")
# 8 Dünyalar: favori hangisi
def wcard(x,col,num,name,img,iw):
    return card(x,440,290,520,f'<div class="abs h" style="left:0;right:0;top:34px;text-align:center;font-size:90px;color:{col}">{num}</div><img class="big" src="assets/{img}" style="left:{145-iw//2}px;top:180px;width:{iw}px"><div class="abs h" style="left:0;right:0;top:400px;text-align:center;font-size:42px;line-height:1.1">{name}</div>')
P('08','bg-b',title('ANKET','blue','Favori dünyanız hangisi?',size=88)
 +wcard(84,'var(--mintd)','1','Evimiz','window.png',170)+wcard(395,'#C2577A','2','Çiçek<br>Bahçesi','flower.png',110)+wcard(706,'#B57F00','3','Kamp<br>Ormanı','tent.png',220)
 +'<div class="cs" style="top:1010px">Yorumlara 1, 2 ya da 3 yazın!</div>'+hupp(820,1110,200),
 "Hupp! ile 3 dünya sizi bekliyor 🏠🌸🏕️\n\n1️⃣ Evimiz\n2️⃣ Çiçek Bahçesi\n3️⃣ Kamp Ormanı\n\nÇocuğunuzun favorisi hangisi? Yorumlara numarasını yazın 👇"+TAIL+"#hupp #çocukoyunları #eğiticioyun #androidoyun #oyunlaöğrenme",
 "Üç kart: 1 Evimiz, 2 Çiçek Bahçesi, 3 Kamp Ormanı. Favori dünyanız hangisi?")
# 9 Gölge eşleştirme
opt=[('A','fly_w.png',150),('B','bee_w.png',170),('C','firefly.png',150)]
P('09','bg-p',title('DİKKAT OYUNU','pinkd','Bu gölge kimin?')
 +card(340,380,400,330,bug('firefly.png',100,75,200,None,0,extra='filter:brightness(0);opacity:.85'))
 +''.join(card(84+i*311,780,290,300,f'<div class="abs h" style="left:26px;top:14px;font-size:54px;color:#C2577A">{l}</div>'+bug(f,145-w//2,85,w)) for i,(l,f,w) in enumerate(opt))
 +'<div class="cs" style="top:1140px">A, B ya da C?</div>'+hupp(840,1130,180),
 "Gölge avı! 👀🖤\n\nYukarıdaki gölge aşağıdaki böceklerden hangisine ait: A, B ya da C? Kanatlara ve gövdeye dikkat 😉 👇"+TAIL+"#hupp #dikkatoyunu #görselalgı #eşleştirme #okulöncesietkinlik",
 "Siyah bir böcek gölgesi ve altında üç seçenek: A sinek, B arı, C ateş böceği. Gölge hangisine ait?")
json.dump(POSTS,open('posts_q3.json','w'),ensure_ascii=False,indent=1)
open('pages_q3.txt','w').write(' '.join(f'q3_{p["id"]}.html' for p in POSTS))
