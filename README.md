# Optimizasyon Ders Notları

Bu depo, optimizasyon ve doğrusal programlama konularına ait Türkçe ders notlarını ve iki değişkenli doğrusal programlama problemlerini görselleştiren küçük bir Python aracını içerir. Not dosyaları depo kök dizinindedir.

## Notları Obsidian'da görüntüleme

Notlar Markdown ve LaTeX matematik gösterimi kullanır. GitHub dosyaları kaynak olarak gösterirken Obsidian notları biçimlendirilmiş olarak, matematik ifadelerini de render ederek görüntüler.

### Bilgisayarda Git ile

1. Bilgisayarınızda Git kurulu değilse [Git'i indirin](https://git-scm.com/downloads).
2. Terminali veya komut satırını açıp depoyu klonlayın:

   ```bash
   git clone https://github.com/ThosFerra/ders-optimizasyon.git
   ```

3. Obsidian'da **Open folder as vault** (Kasayı klasör olarak aç) seçeneğini seçin.
4. Klonlanan `ders-optimizasyon` klasörünü açın. Notlar sol dosya gezgininde görünür.

Yeni güncellemeleri almak için depo klasöründe `git pull` çalıştırın.

### Telefonda GitSync.md ile

GitSync.md, Git'i Obsidian topluluk eklentisi olarak değil, ayrı bir mobil uygulama olarak kullanır:

1. [GitSync.md](https://gitsync.md) uygulamasını telefonunuza yükleyin.
2. Uygulamada yeni bir depo ekleyin ve şu HTTPS adresini girin: `https://github.com/ThosFerra/ders-optimizasyon.git`. iOS'ta **Enter URL Manually**, Android'de **Any Git host** seçeneğini kullanın.
3. Depoyu Obsidian'ın erişebildiği bir klasöre **clone** edin.
4. Obsidian'da **Open folder as vault** (Kasayı klasör olarak aç) seçeneğini kullanıp GitSync.md'nin klonladığı `ders-optimizasyon` klasörünü açın.
5. Yeni güncellemeler için GitSync.md'de **pull** yapın. Depoya değişiklik göndermek için GitHub hesabıyla kimlik doğrulayın, sonra uygulamadaki **commit** ve **push** işlemlerini kullanın.

Genel kullanıma açık notları klonlamak ve güncellemeleri indirmek için GitHub hesabı gerekmez; depoya değişiklik göndermek için GitHub yazma yetkisi gerekir.

## İçerik

- `OPTİMİZASYONA GİRİŞ.md` — optimizasyonun temel kavramları ve matematiksel modelleme.
- `MODELLEME ÇÖZÜMLERİ.md` — doğrusal programlama modelleri ve geometrik çözüm örnekleri.
- `TEMEL ÇÖZÜMLER.md` — temel ve temel uygun çözümler.
- `SYMPLEX YÖNTEM.md` — simpleks yöntemi için standart biçime dönüştürme.
- Tarihli notlar — simpleks tabloları ve primal/dual simpleks, iki evreli yöntem, duyarlılık ve parametrik analiz gibi konular.
- `gorseller/` — grafik üretici Python kaynak kodu ve örnek görsel.

## Grafik aracını çalıştırma

Python 3 ve `matplotlib` gereklidir. Depo kök dizininde:

```bash
python -m pip install matplotlib
python gorseller/grafikur.py
```

Araç, iki değişkenli doğrusal programlama problemlerinin kısıtlarını ve amaç fonksiyonunu çizerek uygun bölgeyi görselleştirir.
