# Storyboard — Workiom İş Ortaklığı Programı (LinkedIn)

Theme: **055 Bento Grid** (içerik ve tasarım) + **051 Clean Product Film** (arka plan: sıcak beyaz, yumuşak renk bulutları) · Format: 1080x1350 (4:5 ana) · Length: 25 s · Sound: music (ses kapalıyken de okunur)

Kararlar: Tüm sahneler sıcak beyaz zeminde. Marka gece moru #24003B yazı ve koyu karo rengi olarak kullanılır; kapanışta bir **renk olayı** olarak tüm kareyi kaplar (zemin #24003B). Logo koyu zeminde beyaz sürümle gelir.

## Message & tone
- **Sentence:** I want to say "Müşterilerinizin yapay zeka dönüşümüne liderlik edin. Workiom iş ortağı olun." in a **trustworthy, warm** tone, so the viewer feels **"bu benim müşterilerime iyi gelir, ben de büyürüm."**
- **Tone arc:** warm (soru) → bold (cevap) → trustworthy (kanıt, genişleme, gelir, koruma) → warm (kapanış)
- accent: purple
- **Motif:** `canli-tag` — "Canlı" kelimesi başlıkta (kare 2) ve "Canlıda" etiketi olarak (kare 3) geri döner, aynı anlamı taşır: "gerçekten çalışıyor".

## Ledger

Ritim: 120 BPM, vuruş 0,5 s, ölçü 2 s. Kesimler vuruş/ölçü sınırlarında. "Palette" sütunu karenin vurgu renklerini verir; uygulama ikon kareleri (Satın Alma pembe, Tedarikçi mavi vb.) ürünün kendi renk kodudur, vurgu sayılmaz.

| # | start | dur | beat | tone | entrance | transition_out | ease | direction | palette | camera | components | new_component | sfx | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00 | 3.0 | hook | warm | tile-pop | object-carry | power2.out | center | ink+purple | locked | customer-question | | pop-soft | Müşteri sorusu; üç nokta "yazıyor" göstergesi. Logo yok. |
| 2 | 0:03 | 2.0 | reveal | bold | mask-open | push-slide | expo.out | left-to-right | ink+purple | push-in | headline | | whoosh-soft | motif:canli-tag. Cevap başlığı. |
| 3 | 0:05 | 6.0 | proof | trustworthy | typewriter-fill | dolly-out-reveal | power4.out | bottom-up | ink+teal | locked | satin-alma-talebi, agent-satiri | | tick | motif:canli-tag. Form dolar, 4 satır sırayla açılır, Agent satırında 3 teklif çipi çıkıp geri döner, "Canlıda" etiketi yerine oturur. |
| 4 | 0:11 | 4.0 | expand | trustworthy | orbit-arrival | match-cut-shape | power3.inOut | radial | purple+blue | dolly-out | satin-alma-tile, uygulama-yorungesi | uygulama-yorungesi | confirm | surprise: ölçek sıçraması (kart tek karo olur). Kart geri çekilince Satın Alma çekirdek olur, 5 uygulama yörüngeye tek tek oturur. |
| 5 | 0:15 | 4.5 | revenue | trustworthy | column-rise | parallax-slide | sine.inOut | up | ink+yellow | locked | gelir-merdiveni | | pop-soft | Dört karo basamak olur; sonuncu sarı: "Gelirin Tamamı Sizde". Rakam yok. |
| 6 | 0:19.5 | 3.0 | trust | warm | slide-in | focal-iris | power2.inOut | right-to-left | teal+purple | parallax | portal-bildirimi | | confirm | Portal listesi + bildirim: "Fırsat Kaydı Onaylandı · 90 Gün Koruma". Kalkan simgesi turkuaza döner; iris kalkandan açılır. |
| 7 | 0:22.5 | 2.5 | cta | warm | flood-fill | end | expo.out | center-out | ink+yellow | locked | marka-kapanisi | | reveal | surprise: renk olayı, zemin #24003B'ye döner ve müzik bir vuruş boşalır. Logo, program adı, slogan, adres. Buton yok. |

## The seven questions
1. **Ne söylüyorum, hangi tonda?** Yukarıdaki cümle.
2. **Bir şey tekrar ediyor mu?** Denetim çalıştırıldı (aşağıda).
3. **Her geçiş ne anlama geliyor?**
   - 1→2 object-carry: soru karosu küçülüp başlığın altındaki işaret olur. Soru ile cevap aynı nesne.
   - 2→3 push-slide: cevaptan uygulamaya, yukarı kayarak "şimdi gösterelim".
   - 3→4 dolly-out: tek kart geri çekilince büyük resmin bir karosu olur. "Bir departmandan şirket geneline".
   - 4→5 match-cut-shape: yörünge halkası, gelir merdiveninin ilk basamağındaki halkaya dönüşür (aynı merkez, aynı boyut). "Genişleme gelire dönüşür".
   - 5→6 parallax-slide: sıradaki konu "koruma", yan geçişle yeni bir alana adım.
   - 6→7 focal-iris: turkuaz kalkan neden-sonuç noktası, iris oradan açılır ve gece moru kapanışı getirir.
4. **Renkler zamanla ne yapıyor?** Mor sakin vurgu. Sarı yalnızca "gelirin tamamı sizde" ve kapanışta. Turkuaz "canlı/korunuyor" anlamında (Canlıda, kalkan). Gece moru kapanışta renk olayı.
5. **Hiç yapmadığım bileşen?** **Uygulama Yörüngesi**.
6. **Sürpriz nerede?** ~0:11 (dolly-out ölçek sıçraması) ve 0:22.5 (zemin değişimi ve sessiz vuruş).
7. **Önceki filmi tekrar ediyor mu?** Geçmiş kaydı yok (`~/.motion-ledger.json` bulunmuyor), ilk film.

## Yeni bileşen: Uygulama Yörüngesi (forge)
- **Fiil:** genişler. **Metafor:** gezegen çevresinde uydular (şirket çekirdek, uygulamalar uydu). **Primitif:** karo + halka.
- **Twist:** her uygulama yörüngeye oturduğunda çekirdeğin dış halkası o uygulamanın rengiyle bir dilim dolar. 6 uygulama sonunda halka tamamlanır ve çekirdek tam renkli olur.
- **Doğruluk:** Landing ve carousel: Satın almayla başlayan müşteri İK, proje, sözleşme, fatura onayı, saha operasyonuna yayılır. Bu yetenek gerçek, sunum sadeleştirilmiş.
- **Hareket imzası:** uydular yay üzerinde `power3.inOut` ile gelir ve yumuşakça oturur (sıçrama yok); oturunca yalnızca halka dilimi dolar.

## Frames

### Frame 1 · Hook (0:00–0:03)
- key visual: ortada geniş beyaz karo; "MÜŞTERİ" etiketi ve soru. Altında üç nokta "yazıyor" göstergesi.
- moves first: karo merkezden `power2.out` ile 0,94→1 ölçeklenir; nokta göstergesi sırayla yanar.
- on-screen words: "Yapay Zekayı İşimize Nasıl Katarız?" (6 kelime)
- beat hook: karo 0:00 vuruşunda, sorunun son kelimesi 0:01.5'te yerine oturur.

### Frame 2 · Reveal (0:03–0:05)
- key visual: iki satır büyük başlık. "Canlı" mor.
- moves first: soldan sağa maske açılır (`expo.out`); "Canlı" kelimesi bir vuruş sonra mora döner.
- on-screen words: "Cevabı İlk Toplantıda Canlı Kurun" (5 kelime)

### Frame 3 · Proof moment (0:05–0:11)
- key visual: Satın Alma Talebi kartı. Sağ üstte "Canlıda" etiketi sonda belirir.
- moves first: form alanları yazılır; dört akış satırı alttan sırayla açılır; üçüncü satırda 3 çip çıkıp geri döner.
- on-screen words: Satın Alma Talebi · Talep Oluşturuldu · Yönetici Onayı · Satın Alma Agent'ı: 3 Tedarikçiden Teklif İstedi · Sipariş Oluşturuldu · Canlıda
- sıra, sesli ritim: her satır bir vuruşta (0,5 s); Canlıda son ölçünün başında.
- Not: Agent'ın işi onay vermek değil, günlük iş yapmak: teklif ister, takip eder. Satırın alt metni "3 Tedarikçiden Teklif İstedi", ardından "Teklifleri Takip Ediyor" olarak değişir.

### Frame 4 · Expansion (0:11–0:15)
- key visual: ortada müşteri çekirdeği, çevresinde 5 uygulama karosu. Başlıkta "Bir Departmandan Şirket Geneline".
- on-screen words: Bir Departmandan Şirket Geneline · Satın Alma · İK İşe Alım · Proje Yönetimi · Sözleşmeler · Fatura Onayı · Saha Operasyonu

### Frame 5 · Revenue (0:15–0:19.5)
- key visual: dört karo basamak. Başlık: "Her Müşteri, Büyüyen Bir İş İlişkisi".
- on-screen words: İlk Proje · Genişleme · Yıllık Yenileme · Hizmetleriniz · Gelirin Tamamı Sizde

### Frame 6 · Trust (0:19.5–0:22.5)
- key visual: Partner Portalı listesi, altta bildirim.
- on-screen words: Getirdiğiniz Müşteri Sizin Adınıza Korunur · Fırsat Kaydı Onaylandı · 90 Gün Koruma

### Frame 7 · CTA (0:22.5–0:25)
- key visual: gece moru zemin, beyaz logo, program adı, slogan, adres. Buton yok. Alt şeritte dört renk.
- on-screen words: WORKİOM İŞ ORTAKLIĞI PROGRAMI · Yapay Zeka ve Ekipler Aynı Takımda, İşler Yolunda · workiom.com/tr/is-ortakligi

## 25 s 1:1 (1080x1080)
Aynı ledger ve süreler. Yalnızca yerleşim yeniden akar: başlıklar üstte tek satır daha küçük, kartlar %80 genişlik, yörünge elips yerine daire. Hiçbir kelime eklenmez veya çıkmaz.

## 15 s kısa kesim (4:5)
| # | start | dur | içerik |
|---|---|---|---|
| 1 | 0:00 | 2.0 | Soru ve "Cevabı İlk Toplantıda Canlı Kurun" aynı karede (soru karosu yukarı kayar, cevap altında açılır) |
| 2 | 0:02 | 4.5 | Satın Alma Talebi: dört satır hızlı, Canlıda |
| 3 | 0:06.5 | 2.0 | Uygulama Yörüngesi (3 uygulama + çekirdek) |
| 4 | 0:08.5 | 2.5 | Gelir Merdiveni (dört karo birlikte) |
| 5 | 0:11 | 1.5 | Portal bildirimi: Fırsat Kaydı Onaylandı · 90 Gün Koruma |
| 6 | 0:12.5 | 2.5 | Kapanış |
Geçişler: object-carry, push-slide, dolly-out, match-cut-shape, focal-iris (parallax-slide çıkar).

## Build notları (Aşama 5)
Okuma süresi denetimi (`hyperframes check`) kapanış satırlarının en az 2 sn, her etiketin kelime başına ~0,3 sn ekranda kalmasını istedi. Süreler buna göre kaydı. Gerçek kare başlangıçları (25 sn sürüm): 1 soru 0:00 · 2 cevap 0:03 · 3 kanıt 0:04,4 · 4 genişleme 0:11 · 5 gelir 0:14,2 · 6 koruma 0:18,4 · 7 kapanış 0:21,3 (iris) ve logo 0:21,8.
- Yeni bileşen netleşti: Uygulama Yörüngesi'nde halka dolumu yerine **boncuk dizisi**: her uygulama yörüngeye oturunca çekirdeğin çevresine kendi renginde bir nokta yerleşir (ilerleme çubuğu hissi vermemek için).
- İlk karede (kapak) küçük Workiom logosu sol üstte durur; 0:04,4'te çıkar. Soru karosu 0. karede tam görünür.
- Gece moru kapanış, turkuaz kalkandan açılan iris ile gelir.
- 15 sn sürümde "Teklifleri Takip Ediyor" geçişi yok, portal listesi çok kısa.
