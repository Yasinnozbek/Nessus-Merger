# Nessus Merge Tool

Bu Python scripti, bir klasördeki birden fazla `.nessus` dosyasını tek bir `.nessus` dosyasında birleştirir.  
Birden fazla Nessus tarama sonucu ile analiz yapmak için idealdir. 

## Özellikler

- Klasördeki tüm `.nessus` dosyalarını bulur
- İçlerindeki `<ReportHost>` elementlerini birleştirir
- Birleştirilmiş tek bir `.nessus` dosyası üretir

## Gereksinimler

- Python 3.6+
- `argparse` (Python standart kütüphanesinde)

Ek kütüphane gerekmez, sadece Python standart kütüphanesi yeterlidir.

## Kullanım
```bash
./merge_nessus.py [dizin] [-o çıktı_dosyası]
```
