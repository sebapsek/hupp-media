from car import page
import json
def bug(img,x,y,w,label=None,rot=0,lc='var(--navy)'):
    s=f'<img class="big" src="assets/{img}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'
    if label is not None:
        sz=int(w*0.62)
        s+=f'<div class="abs" style="left:{x+w//2-sz//2}px;top:{y+int(w*1.02)}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;border:5px solid {lc};display:flex;align-items:center;justify-content:center;font-family:Baloo;font-weight:800;font-size:{int(sz*0.62)}px;color:{lc}">{label}</div>'
    return s
def hupp(x,y,w,f='hupp.png'): return f'<img class="big" src="assets/{f}" style="left:{x}px;top:{y}px;width:{w}px">'
def title(k,kc,t,top=110,size=100): return f'<div class="k {kc}" style="top:{top}px">{k}</div><div class="abs h t" style="top:{top+50}px;font-size:{size}px">{t}</div>'
def tile(x,y,s,txt,col):
    return f'<div class="abs h" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:{s//5}px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:{int(s*0.7)}px;color:{col};box-shadow:0 8px 0 #1E2A4414">{txt}</div>'
POSTS=[]
def P(id_,cls,inner,caption,alt):
    page(f'q2_{id_}.html',cls,inner); POSTS.append(dict(id=id_,caption=caption,alt=alt))
TAIL="\n\n📲 Hupp! Google Play'de ücretsiz, link profilde! (Şimdilik sadece Android)\n\n"

# 1 Üçer üçer
P('01','bg-y',title('RİTMİK SAYMA','gold','Üçer üçer!')+''.join(bug('gold_w.png',100+i*230,520,170,str(n),[5,-4,3,0][i],'#B57F00') for i,n in enumerate([3,6,9,'?']))+'<div class="cs" style="top:900px">3, 6, 9… sonra hangisi?</div>'+hupp(380,1000,300),
 "Üçer üçer sayıyoruz: 3, 6, 9… ✨\n\nSıradaki altın sineğin sırtında hangi sayı olmalı? Cevabı yorumlara yazın 👇"+TAIL+"#hupp #ritmiksayma #matematikoyunu #1sınıf #oyunlaöğrenme",
 "Sırtında 3, 6, 9 ve soru işareti yazan altın sinekler: sıradaki sayı hangisi?")
# 2 Eksik sayı
P('02','bg-m',title('EKSİK SAYI','mintd','Arada kim yok?')+''.join(bug('bee_w.png',90+i*235,530,180,str(n),[-4,5,0,-3][i],'var(--mintd)') for i,n in enumerate([6,7,'?',9]))+'<div class="cs" style="top:900px">Bir arı çiçeğe konmaya gitmiş!</div>'+hupp(380,1000,300),
 "Bir arı çiçeğe konmaya gitmiş! 🐝🌼\n\n6, 7, ?, 9… Aradaki eksik sayı hangisi? 👇"+TAIL+"#hupp #eksiksayı #saymaoyunu #okulöncesietkinlik #anasınıfı",
 "Sırtında 6, 7, soru işareti ve 9 yazan arılar: eksik sayı hangisi?")
# 3 Toplama 4+2
P('03','bg-b',title('TOPLAMA','blue','Kaç böcek oldu?')
 +''.join(bug('gold_w.png',x,y,140,None,r) for x,y,r in [(90,430,-6),(240,470,5),(110,600,4),(260,640,-5)])
 +'<div class="abs h" style="left:450px;top:510px;font-size:140px">+</div>'
 +bug('bee_w.png',620,450,190,None,6)+bug('bee_w.png',780,600,170,None,-6)
 +'<div class="abs h" style="left:0;right:0;top:850px;text-align:center;font-size:120px">4 + 2 = <span class="blue">?</span></div>'+hupp(400,1010,280),
 "4 altın sinek + 2 arı = kaç böcek? ✨🐝\n\nÖnce sinekleri, sonra arıları sayın; hepsi kaç tane oldu? 👇"+TAIL+"#hupp #toplama #matematikoyunu #okulahazırlık #çocuklaoyun",
 "Dört altın sinek ve iki arı: toplam kaç böcek?")
# 4 Karşılaştırma
P('04','bg-c',title('KARŞILAŞTIR','pinkd','Hangi tarafta daha çok?',size=88)
 +'<div class="abs" style="left:84px;top:400px;width:430px;height:560px;border-radius:40px;background:#FBE1E8"></div><div class="abs" style="left:566px;top:400px;width:430px;height:560px;border-radius:40px;background:#DCE9F7"></div>'
 +''.join(bug('bee_w.png',x,y,150,None,r) for x,y,r in [(120,440,-5),(320,470,6),(140,690,4),(330,730,-4)])
 +''.join(bug('fly_w.png',x,y,120,None,r) for x,y,r in [(600,430,5),(790,450,-6),(620,600,-3),(820,620,6),(600,780,4),(800,800,-5)])
 +'<div class="cs" style="top:1010px">Arılar mı, sinekler mi?</div>'+hupp(820,1100,200),
 "Arılar mı daha çok, sinekler mi? 🐝🪰\n\nÖnce tahmin edin, sonra tek tek sayıp kontrol edin! Tahmininiz tuttu mu? 👇"+TAIL+"#hupp #karşılaştırma #saymaoyunu #okulöncesi #evdeetkinlik",
 "Sol tarafta arılar, sağ tarafta sinekler: hangi tarafta daha çok böcek var?")
# 5 K harfi
P('05','bg-p',title('HARF OYUNU','pinkd','K harfini bul!')
 +''.join(bug('fly_w.png',x,y,170,c,r,'#C2577A') for x,y,c,r in [(100,420,'M',-5),(420,400,'K',4),(740,430,'T',-3),(260,700,'L',5),(600,690,'K',-4)])
 +'<div class="cs" style="top:1010px">Kaç sinekte K harfi var?</div>'+hupp(800,1080,220),
 "Gözler sineklerin sırtında! 👀🔤\n\nBu resimde kaç sinekte K harfi var? Bulunca K ile başlayan bir kelime de söyleyin 😊 👇"+TAIL+"#hupp #harföğreniyorum #harfoyunu #okumayazma #anasınıfı",
 "Sırtlarında M, K, T, L ve K harfleri olan sinekler: kaç tanesinde K var?")
# 6 BÖCEK
P('06','bg-m',title('KELİME KUR','mintd','Harfler karıştı!')
 +''.join(tile(84+i*188,470,170,c,'var(--mintd)') for i,c in enumerate(['K','Ö','B','E','C']))
 +'<div class="cs" style="top:720px">Doğru sıralayınca Hupp\'ın en sevdiği<br>misafirlerin adı çıkıyor!</div>'+hupp(380,930,320)+bug('bee_w.png',120,1000,160,None,-8)+bug('fly_w.png',800,980,150,None,8),
 "Harfler karıştı: K, Ö, B, E, C 🔤\n\nDoğru sıralayınca Hupp'ın odalarda yakaladığı misafirlerin adı çıkıyor. Bulan yazsın 👇"+TAIL+"#hupp #kelimeoyunu #okumayazma #1sınıf #türkçeoyun",
 "Karışık harf kartları K, Ö, B, E, C: doğru sıralanınca hangi kelime çıkar?")
# 7 Örüntü
P('07','bg-b',title('ÖRÜNTÜ','blue','Sırada kim var?')
 +''.join(bug(f,70+i*165,540,140,None,0) for i,f in enumerate(['bee_w.png','fly_w.png','fly_w.png','bee_w.png','fly_w.png','fly_w.png']))
 +'<div class="abs h" style="left:440px;top:760px;width:200px;height:200px;border-radius:40px;border:8px dashed var(--blue);display:flex;align-items:center;justify-content:center;font-size:130px;color:var(--blue)">?</div>'
 +'<div class="cs" style="top:1010px">Arı, sinek, sinek, arı…</div>'+hupp(800,1090,220),
 "Örüntüyü yakala! 🐝🪰🪰🐝🪰🪰…\n\nSıradaki boş kutuya hangi böcek gelmeli: arı mı, sinek mi? 👇"+TAIL+"#hupp #örüntü #dikkatoyunu #bulmaca #okulöncesietkinlik",
 "Arı, sinek, sinek, arı, sinek, sinek ve ardından soru işaretli boş kutu: sıradaki böcek hangisi?")
# 8 Ekransız: böcek avcısı yürüyüşü
P('08','bg-y',title('EKRANSIZ ETKİNLİK','gold','Böcek gözlem yürüyüşü',size=92)
 +'<div class="box" style="top:430px"><div style="font-size:44px;font-weight:800;line-height:1.4">1. Kağıda arı, karınca, kelebek çizin<br>2. Parkta gördükçe yanına çizgi çekin<br>3. Böceklere dokunmadan izleyin<br>4. Eve dönünce sayın: en çok hangisi?</div></div>'
 +hupp(90,920,320)+bug('bee_w.png',620,960,170,None,-6)+bug('fly_w.png',820,1000,140,None,8),
 "Hafta sonu için ekransız bir etkinlik: böcek gözlem yürüyüşü! 🌳🔍\n\n1️⃣ Bir kağıda arı, karınca, kelebek çizin\n2️⃣ Parkta gördükçe yanına bir çizgi çekin\n3️⃣ Böceklere dokunmadan, uzaktan izleyin\n4️⃣ Eve dönünce çizgileri sayın: en çok hangisini gördünüz?\n\nKaydedin, güneşli bir günde deneyin 📌"+TAIL+"#hupp #ekransızetkinlik #doğayürüyüşü #okulöncesietkinlik #anneçocukaktivite",
 "Ekransız etkinlik adımları: böcek çiz, parkta gördükçe çizgi çek, dokunmadan izle, eve dönünce say.")
# 9 Yolculuk / internetsiz
P('09','bg-m',title('EBEVEYNLER İÇİN','mintd','Yolculukta da oynanır',size=96)
 +'<div class="box" style="top:430px"><div style="font-size:50px;font-weight:800;line-height:1.4">İnternet gerekmez.<br>Reklam çıkmaz.<br>Satın alma ekranı yok.</div></div>'
 +hupp(270,800,520),
 "Uzun yolda, bekleme salonunda, internetin çekmediği yerde… 🚗✈️\n\nHupp! internetsiz çalışır; reklam yok, satın alma yok, veri toplama yok. Siz yolun tadını çıkarın 🤍"+TAIL+"#hupp #reklamsızoyun #internetsizoyun #güvenliuygulama #ebeveynlik",
 "İnternetsiz, reklamsız, satın almasız: yolculukta da oynanır.")
json.dump(POSTS,open('posts_q2.json','w'),ensure_ascii=False,indent=1)
open('pages_q2.txt','w').write(' '.join(f'q2_{p["id"]}.html' for p in POSTS))
