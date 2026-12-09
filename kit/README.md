# Hupp! görsel üretim kiti

Tüm kartlar 1080×1350 (4:5), oyunun kendi sprite'ları ve Baloo 2 / Nunito yazı tipleriyle HTML'den üretilir.

Kullanım (kit klasöründe):
1. `mkdir -p out`
2. Yeni gönderi betiği yaz (örnek: `build3.py`; `car.py` sayfa şablonunu, `bug()/hupp()/title()/cta()` yardımcılarını içerir).
3. `python3 render.py <sayfa>.html ...` → `out/*.png` (Chrome: /usr/bin/google-chrome, Python playwright).
4. PNG'leri JPEG'e çevir (kalite 92), `ig/<parti>/` altına koy, `queue/queue.json`'a ekle.

İçerik kuralları:
- Kişisel bilgi YOK: isim, aile, meslek, geliştiricinin sesi, fotoğraf. Hesap sadece Hupp karakteri ve oyun üzerinden konuşur.
- Konular: sayma/ritmik sayma/eksik sayı/geriye sayma/toplama bulmacaları, harf ve kelime oyunları, dikkat bulmacaları, dünyalar (Evimiz, Çiçek Bahçesi, Kamp Ormanı), profiller (Mini 3-4, Midi 5-6, Maxi 7-8), ekransız ev etkinlikleri, ebeveyn güven mesajları (reklam yok, satın alma yok, veri yok, internetsiz).
- Oyunda olmayan özellik iddia etme. Önceki partilerle aynı soruyu/sayıları tekrarlama; queue.json'daki eski caption'lara bak.
- Her caption'da: "📲 Hupp! Google Play'de ücretsiz, link profilde! (Şimdilik sadece Android)" ve konuya uygun Türkçe hashtagler.
- is_ai_generated etiketi kullanılmaz.
