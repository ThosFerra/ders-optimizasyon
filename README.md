# Optimizasyon Ders Notları

Bu depo, optimizasyon ve doğrusal programlama konularına ait Türkçe ders notlarını ve iki değişkenli doğrusal programlama problemlerini görselleştiren küçük bir Python aracını içerir. Notlar konu anlatımları, örnekler ve çözüm tabloları biçiminde derlenmiştir.

## İçerik

Tüm ders notları ve görsel aracı `optimizasyon/` klasöründedir:

- `OPTİMİZASYONA GİRİŞ.md` — optimizasyonun temel kavramları ve matematiksel modelleme.
- `MODELLEME ÇÖZÜMLERİ.md` — doğrusal programlama modelleri ve geometrik çözüm örnekleri.
- `TEMEL ÇÖZÜMLER.md` — temel ve temel uygun çözümler.
- `SYMPLEX YÖNTEM.md` — simpleks yöntemi için standart biçime dönüştürme.
- Tarihli notlar — simpleks tabloları ve primal/dual simpleks, iki evreli yöntem, duyarlılık ve parametrik analiz gibi konular.
- `gorseller/` — grafik üretici Python kaynak kodu ve örnek görsel.

## Grafik aracını çalıştırma

Python 3 ve `matplotlib` gereklidir. `tkinter`, standart Python dağıtımında bulunur.

```powershell
python -m pip install matplotlib
python optimizasyon\gorseller\grafikur.py
```

Araç, iki değişkenli doğrusal programlama problemlerinin kısıtlarını ve amaç fonksiyonunu çizerek uygun bölgeyi görselleştirir. Üretilen grafikler `optimizasyon/gorseller/grafikler/` klasörüne kaydedilir.

## Not

Depoda kaynak kod ve örnek görsel tutulur. `build/`, `dist/` ve derlenmiş `grafikur.exe` gibi yeniden üretilebilir paketleme çıktıları boyut ve bakım yükünü azaltmak için eklenmemiştir.
