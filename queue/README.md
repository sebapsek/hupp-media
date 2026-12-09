# Hupp! Instagram paylaşım kuyruğu

- Zamanlanmış görev her gün 11:00 ve 19:00 (TSİ) çalışır.
- `queue.json` içindeki `items` listesinde **approved: true** ve **posted: false** olan **ilk** gönderiyi hupp.oyun hesabında paylaşır, sonra `posted: true`, `posted_at` ve `media_id` yazıp commit'ler.
- Onaylanmamış hiçbir şey paylaşılmaz. Kuyruk boşsa hiçbir şey paylaşılmaz, sadece bildirim gelir.

Gönderi biçimi:
```json
{"id": "2026-12-10-1", "type": "carousel | image", "image_urls": ["https://raw.githubusercontent.com/sebapsek/hupp-media/main/ig/..."], "caption": "...", "alt_text": "...", "approved": true, "posted": false}
```
