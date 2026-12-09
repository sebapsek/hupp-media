from car import page
import random, json
def bug(img,x,y,w,label=None,rot=0,lc='var(--navy)'):
    s=f'<img class="big" src="assets/{img}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">'
    if label is not None:
        sz=int(w*0.62)
        s+=f'<div class="abs" style="left:{x+w//2-sz//2}px;top:{y+int(w*1.02)}px;width:{sz}px;height:{sz}px;border-radius:50%;background:#fff;border:5px solid {lc};display:flex;align-items:center;justify-content:center;font-family:Baloo;font-weight:800;font-size:{int(sz*0.62)}px;color:{lc}">{label}</div>'
    return s
def hupp(x,y,w,f='hupp.png'): return f'<img class="big" src="assets/{f}" style="left:{x}px;top:{y}px;width:{w}px">'
def title(k,kc,t,top=110,size=100): return f'<div class="k {kc}" style="top:{top}px">{k}</div><div class="abs h t" style="top:{top+50}px;font-size:{size}px">{t}</div>'
def cta(txt="Google Play'de ücretsiz · Android"): return f'<div class="foot"><div class="pill">{txt}</div></div>'
POSTS=[]
def P(id_,cls,inner,caption,alt):
    page(f'q_{id_}.html',cls,inner); POSTS.append(dict(id=id_,caption=caption,alt=alt))
TAIL="\n\n📲 Hupp! Google Play'de ücretsiz, link profilde! (Şimdilik sadece Android)\n\n"
H1="#hupp #okulöncesietkinlik #saymaoyunu #matematikoyunu #çocuklaoyun #eğiticioyun #oyunlaöğrenme #anneçocuk #3yaş #4yaş #5yaş #6yaş"
H2="#hupp #harföğreniyorum #okumayazma #1sınıf #okulahazırlık #anasınıfı #kelimeoyunu #türkçeoyun #eğiticioyunlar #ilkokuletkinlikleri"
H3="#hupp #çocukoyunları #mobiloyun #androidoyun #reklamsızoyun #eğiticiuygulama #okulöncesi #çocukgelişimi #ebeveynlik #annelik"
H4="#hupp #dikkatoyunu #bulmaca #görselalgı #dikkatgeliştirme #evdeetkinlik #çocuklaoyun #anneçocukoyunları #okulöncesietkinlik"
# 1 Ritmik 2'ler
P('01','bg-m',title('RİTMİK SAYMA','mintd','Sıradaki hangisi?')+''.join(bug('fly_w.png',100+i*230,520,170,str(n),[-6,5,-4,0][i]) for i,n in enumerate([2,4,6,'?']))+'<div class="cs" style="top:900px">İkişer ikişer sayalım!</div>'+hupp(380,1000,300),
 "İkişer ikişer sayalım! 2, 4, 6… Sıradaki sinekte hangi sayı var? 🪰🔢\n\nCevabı çocuğunuzla birlikte yorumlara yazın 👇"+TAIL+H1,"Sırtında 2, 4, 6 ve soru işareti yazan sinekler: sıradaki sayı hangisi?")
# 2 Ritmik 5'ler
P('02','bg-y',title('RİTMİK SAYMA','gold','Beşer beşer!')+''.join(bug('bee_w.png',90+i*235,520,180,str(n),[4,-5,3,0][i]) for i,n in enumerate([5,10,15,'?']))+'<div class="cs" style="top:900px">5, 10, 15… sonra?</div>'+hupp(380,1000,300),
 "Beşer beşer sayıyoruz: 5, 10, 15… 🐝\n\nSıradaki arının sırtında hangi sayı olmalı? Büyük kardeşler için güzel bir soru! 👇"+TAIL+H1+" #7yaş #8yaş","Sırtında 5, 10, 15 ve soru işareti yazan arılar.")
# 3 Eksik sayı
P('03','bg-b',title('EKSİK SAYI','blue','Hangi sayı kaçtı?')+''.join(bug('fly_w.png',60+i*196,540,160,str(n),[-5,4,0,-3,5][i]) for i,n in enumerate([1,2,'?',4,5]))+'<div class="cs" style="top:900px">Bir sinek uçup gitmiş!</div>'+hupp(380,1000,300),
 "Eyvah, bir sinek uçup gitmiş! 1, 2, ?, 4, 5 🪰\n\nHangi sayı eksik? Miniklere ilk sayma alıştırması 👇"+TAIL+H1,"1, 2, soru işareti, 4, 5 yazan sinekler.")
# 4 Geriye sayma
P('04','bg-p',title('GERİYE SAYMA','pinkd','Geriye sayalım!')+''.join(bug('gold_w.png',90+i*235,520,170,str(n),[3,-4,5,0][i],'#B57F00') for i,n in enumerate([10,9,8,'?']))+'<div class="cs" style="top:900px">10, 9, 8… sonra?</div>'+hupp(380,1000,300),
 "Roket gibi geriye sayıyoruz: 10, 9, 8… 🚀\n\nSıradaki altın sinekte hangi sayı var? 👇"+TAIL+H1,"10, 9, 8 ve soru işareti yazan altın sinekler.")
# 5 Toplama
P('05','bg-c',title('TOPLAMA','mintd','Hepsi kaç tane?')+bug('bee_w.png',90,450,170)+bug('bee_w.png',260,520,170)+'<div class="abs h" style="left:470px;top:500px;font-size:140px">+</div>'+bug('fly_w.png',600,430,150)+bug('fly_w.png',760,500,150)+bug('fly_w.png',680,640,150)+'<div class="abs h" style="left:0;right:0;top:830px;text-align:center;font-size:120px">2 + 3 = <span class="mintd">?</span></div>'+hupp(400,1010,280),
 "2 arı + 3 sinek = kaç böcek? 🐝🪰\n\nParmakla tek tek sayarak bulmak serbest! Cevabınızı yazın 👇"+TAIL+H1+" #7yaş","İki arı ve üç sinek: toplam kaç böcek?")
# 6 Kaç sinek
random.seed(3); s=''; pts=[]
for i in range(9):
    while True:
        x,y=random.randint(90,860),random.randint(380,1000)
        if all((x-a)**2+(y-b)**2>170**2 for a,b in pts): break
    pts.append((x,y)); s+=bug('fly_w.png',x,y,140,None,random.randint(-15,15))
P('06','bg-m',title('SAYALIM','mintd','Kaç sinek var?')+s+cta(),
 "Hadi sayalım! Bu resimde kaç sinek var? 🪰\n\nKüçükler parmakla, büyükler gözle saysın 😄 Cevaplar yorumlara 👇"+TAIL+H4,"Kartın üzerine dağılmış sinekler: kaç tane?")
# 7 A harfi
P('07','bg-y',title('HARF OYUNU','gold','A harfiyle başlayan böcek?',size=88)+'<div class="abs h" style="left:84px;top:430px;width:300px;height:300px;border-radius:60px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:240px;color:var(--blue)">A</div>'+bug('bee_w.png',500,430,420)+'<div class="cs" style="top:900px">İpucu: bal yapar, vız vız uçar!</div>'+hupp(380,1010,280),
 "A harfiyle başlayan böcek hangisi? 🐝🔤\n\nİpucu: bal yapar, vız vız uçar! Bildiniz mi? 👇"+TAIL+H2,"Büyük A harfi ve bir arı: A ile başlayan böcek.")
# 8 ARI harfleri
P('08','bg-b',title('KELİME KUR','blue','Harfleri sırala!')+''.join(bug('fly_w.png',140+i*290,520,200,c,[-5,4,-3][i],'var(--blue)') for i,c in enumerate(['I','A','R']))+'<div class="cs" style="top:900px">Bu üç harften hangi böcek çıkar?</div>'+hupp(380,1010,280),
 "Sineklerin sırtındaki harfler karışmış: I, A, R 🔤\n\nDoğru sıralayınca hangi böcek çıkıyor? 👇 Maxi profilindeki kelime oyunlarının tadında!"+TAIL+H2,"Sırtında I, A, R harfleri olan sinekler: doğru sıralayınca hangi kelime çıkar?")
# 9 Mini
P('09','bg-m',title('3-4 YAŞ','mintd','Mini',size=150)+'<div class="box" style="top:420px"><div style="font-size:50px;font-weight:800;line-height:1.35">Yavaş böcekler, süre baskısı yok.<br>Süpürge konuşarak yol gösterir.<br>Okuma bilmeden oynanır.</div></div>'+hupp(100,830,420)+bug('fly_w.png',700,900,220),
 "Mini profili 3-4 yaş içindir 🟢\n\n🐌 Yavaş böcekler, süre baskısı yok\n🔊 Süpürge konuşarak yol gösterir\n🔵 Noktalarla ilk sayma adımları\n\nOkuma bilmeyen minikler de tek başına oynayabilir 🤍"+TAIL+"#hupp #3yaş #4yaş #3yaşetkinlik #4yaşetkinlik #okulöncesi #annebebek #anneçocuk #eğiticioyun #çocukgelişimi","Mini profili: 3-4 yaş için yavaş böcekler ve sesli rehberlik.")
# 10 Midi
P('10','bg-b',title('5-6 YAŞ','blue','Midi',size=150)+'<div class="box" style="top:420px"><div style="font-size:50px;font-weight:800;line-height:1.35">10\'a kadar sayma ve sıralama.<br>İkişer ikişer sayma.<br>İlk harf oyunları.</div></div>'+hupp(100,830,420)+bug('bee_w.png',680,900,260),
 "Midi profili 5-6 yaş içindir 🔵\n\n🔢 10'a kadar sayma ve sıralama\n✌️ İkişer ikişer sayma\n🔤 İlk harf oyunları\n\nOkula hazırlık döneminde eğlenceli bir tekrar!"+TAIL+"#hupp #5yaş #6yaş #5yaşetkinlik #6yaşetkinlik #anasınıfı #okulahazırlık #eğiticioyun #harföğreniyorum","Midi profili: 5-6 yaş için sayma ve ilk harf oyunları.")
# 11 Maxi
P('11','bg-p',title('7-8 YAŞ','pinkd','Maxi',size=150)+'<div class="box" style="top:420px"><div style="font-size:50px;font-weight:800;line-height:1.35">Ritmik ve geriye sayma, toplama.<br>Kelime oyunları.<br>Zorluk kendiliğinden ayarlanır.</div></div>'+hupp(100,830,420)+bug('gold_w.png',700,900,220),
 "Maxi profili 7-8 yaş içindir 🩷\n\n🔢 3'er, 4'er, 5'er ritmik sayma, geriye sayma, toplama\n📖 Kelime oyunları\n⚡ Zorluk çocuğun başarısına göre ayarlanır"+TAIL+"#hupp #7yaş #8yaş #1sınıf #2sınıf #ilkokul #okumayazma #matematikoyunu #eğiticioyun","Maxi profili: 7-8 yaş için ritmik sayma, toplama ve kelime oyunları.")
# 12 Evimiz
P('12','bg-c','<img class="big" src="assets/window.png" style="left:120px;top:330px;width:420px"><img class="big" src="assets/picture.png" style="left:640px;top:380px;width:320px"><img class="big" src="assets/rug.png" style="left:90px;top:960px;width:900px">'+title('1. DÜNYA','mintd','Evimiz',size=130)+hupp(330,760,420)+bug('fly_w.png',200,700,140,None,-10)+bug('fly_w.png',780,720,140,None,10),
 "1. dünya: Evimiz 🏠\n\nSalondan mutfağa 8 oda, her yerde sinek var! Hupp hepsini nazikçe yakalıyor, sonra bahçeye bırakıyor 🌸"+TAIL+H3,"Pencere, tablo ve halı olan bir oda: Evimiz dünyası.")
# 13 Bahçe
P('13','bg-m','<img class="big" src="assets/sun.png" style="left:820px;top:300px;width:180px"><img class="big" src="assets/cloud.png" style="left:520px;top:380px;width:240px">'+''.join(f'<img class="big" src="assets/flower.png" style="left:{x}px;top:{y}px;width:150px">' for x,y in [(80,880),(260,930),(760,900),(900,950)])+'<img class="big" src="assets/fence.png" style="left:600px;top:1050px;width:300px">'+title('2. DÜNYA','mintd','Çiçek Bahçesi',size=120)+hupp(330,780,400)+bug('bee_w.png',150,560,180)+bug('bee_w.png',760,600,150,None,12),
 "2. dünya: Çiçek Bahçesi 🌸\n\nArılar, kelebekler ve zikzak uçan misafirler… Çiçeklerin arasında 8 yeni oda seni bekliyor!"+TAIL+H3,"Güneş, bulut, çiçekler ve çit olan bir bahçe: Çiçek Bahçesi dünyası.")
# 14 Kamp
P('14','bg-b','<img class="big" src="assets/pine.png" style="left:40px;top:420px;width:300px"><img class="big" src="assets/pine.png" style="left:780px;top:380px;width:280px"><img class="big" src="assets/tent.png" style="left:560px;top:860px;width:440px"><img class="big" src="assets/campfire.png" style="left:110px;top:1020px;width:200px">'+title('3. DÜNYA','blue','Kamp Ormanı',size=120)+hupp(290,760,380)+bug('firefly.png',430,460,150)+bug('firefly.png',650,560,120),
 "3. dünya: Kamp Ormanı 🌲🏕️\n\nÇam ağaçları, çadır, kamp ateşi ve parıldayan ateş böcekleri… Macera burada devam ediyor!"+TAIL+H3,"Çam ağaçları, çadır ve kamp ateşi olan orman: Kamp Ormanı dünyası.")
# 15 Nasıl oynanır
P('15','bg-y',title('NASIL OYNANIR?','gold','Tek parmak yeter!')+hupp(200,470,440)+'<div class="abs h" style="left:690px;top:640px;font-size:150px;color:var(--blue)">→</div>'+bug('fly_w.png',780,470,170)+'<div class="cs" style="top:1030px">Süpürgeyi parmağınla sürükle,<br>böceklere yaklaş: Hupp!</div>',
 "Nasıl oynanır? Çok kolay! ☝️\n\nSüpürgeyi tek parmakla sürükle, böceğe yaklaş ve… Hupp! 🌀 3 yaşındaki minikler bile hemen öğreniyor."+TAIL+H3,"Parmakla sürüklenen süpürge ve yakalanacak sinek.")
# 16 Sesli rehber
P('16','bg-m',title('OKUMA BİLMEYENLERE','mintd','Süpürge konuşur!')+hupp(220,470,520)+'<div class="abs" style="left:620px;top:420px;background:#fff;border-radius:40px;padding:24px 34px;transform:rotate(-5deg);box-shadow:0 8px 0 #0000001a"><span class="h blue" style="font-size:52px">Üç sinek<br>yakala!</span></div>'+'<div class="cs" style="top:1060px">Basılacak düğme parlar ve ses verir.</div>',
 "Okuma bilmiyor ama tek başına oynuyor! 🔊\n\nHupp! çocuğa sesle yol gösterir: \"Üç sinek yakala!\" Basılacak düğme de parlayıp ses verir. Mini profilinde süre baskısı da yok 🤍"+TAIL+"#hupp #okulöncesi #3yaş #4yaş #okumabilmeyen #sesliyönlendirme #eğiticioyun #annebebek #çocukgelişimi","Konuşan süpürge: Üç sinek yakala!")
# 17 Zarar yok
P('17','bg-c',title('HUPP\'IN SÖZÜ','pinkd','Hiçbir böceğe zarar gelmez')+'<img class="big" src="assets/flower.png" style="left:100px;top:760px;width:180px"><img class="big" src="assets/bush.png" style="left:700px;top:980px;width:320px">'+hupp(300,700,420)+bug('fly_w.png',140,520,150,None,-12)+bug('bee_w.png',760,560,190,None,10)+bug('gold_w.png',560,470,130),
 "Hupp'ın sözü: hiçbir böceğe zarar gelmez! 🌸\n\nOda bitince bütün böcekler bahçeye bırakılır, el sallayıp uçarlar. Çocuklara canlılara nazik olmayı oyunla anlatmanın tatlı bir yolu 🤍"+TAIL+"#hupp #doğasevgisi #hayvansevgisi #değerlereğitimi #okulöncesi #çocuklariçin #eğiticioyun #nazikol","Böcekler bahçeye bırakılıyor: hiçbirine zarar gelmez.")
# 18 Ekransız etkinlik
P('18','bg-b',title('EKRANSIZ ETKİNLİK','blue','Kağıt sinek avı')+'<div class="box" style="top:430px"><div style="font-size:46px;font-weight:800;line-height:1.35">1. Kağıttan sinekler kesin<br>2. Üstüne harf ya da sayı yazın<br>3. Odaya saklayın<br>4. Çocuk bulsun, sırayla dizsin!</div></div>'+hupp(90,890,330)+bug('fly_w.png',600,930,160,'3')+bug('fly_w.png',800,960,160,'B'),
 "Hafta sonu için ekransız bir etkinlik: kağıt sinek avı! ✂️🪰\n\n1️⃣ Kağıttan sinekler kesin\n2️⃣ Üstüne harf ya da sayı yazın\n3️⃣ Odaya saklayın\n4️⃣ Çocuk bulsun ve sırayla dizsin\n\nKaydedin, hafta sonu deneyin 📌"+TAIL+"#hupp #ekransızetkinlik #evdeetkinlik #haftasonuetkinliği #okulöncesietkinlik #montessorievde #anneçocukaktivite #elişi","Ekransız etkinlik adımları: kağıttan sinek kes, harf ya da sayı yaz, sakla, buldur.")
# 19 Hangisi farklı
P('19','bg-p',title('DİKKAT','pinkd','Hangisi farklı?')+''.join(bug('bee_w.png',120+(i%3)*300,420+(i//3)*300,200,None,0) for i in range(8))+bug('gold_w.png',740,1030,150),
 "Dikkat oyunu! 👀 Bu resimdeki böceklerden hangisi diğerlerinden farklı?\n\nBulan miniklere alkış 👏 Cevabınızı yazın 👇"+TAIL+H4,"Sekiz arı ve bir altın sinek: hangisi farklı?")
# 20 Güven kısa
P('20','bg-y',title('EBEVEYNLER İÇİN','gold','Reklamsız. İnternetsiz. Güvenli.',size=92)+hupp(260,560,560)+cta("Hupp! · Google Play'de ücretsiz"),
 "Reklam yok, satın alma yok, veri toplama yok, internet gerekmez 🤍\n\nÇocuğunuz oynarken siz gönül rahatlığıyla kahvenizi için ☕"+TAIL+"#hupp #reklamsızoyun #güvenliuygulama #ekransüresi #bilinçliebeveyn #ebeveynlik #annelik #babalık #eğiticiuygulama","Reklamsız, internetsiz, güvenli: Hupp! ebeveyn kartı.")
json.dump(POSTS,open('posts3.json','w'),ensure_ascii=False,indent=1)
open('pages3.txt','w').write(' '.join(f'q_{p["id"]}.html' for p in POSTS))
