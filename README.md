# PostLog

Log yönetim ve analiz aracı. JSONPlaceholder API'sinden veri çeker, sentetik log dosyaları üretir ve analiz raporları oluşturur.

## Kurulum

```bash
# Sanal ortam oluştur
python -m venv env
source env/bin/activate

# Bağımlılıkları yükle
pip install requests pytest
```

## Kullanım

```bash
cd src

# API'den veri çek
python main.py --fetch

# Log dosyası üret
python main.py --generate

# Logları analiz et ve rapor oluştur
python main.py --analyze

# Tüm adımları sırayla çalıştır
python main.py --fetch --generate --analyze
```

## Proje Yapısı

```
postlog/
├── src/
│   ├── main.py          # Ana giriş noktası
│   ├── fetcher.py       # API'den veri çekme
│   ├── log_generator.py # Sentetik log üretimi
│   ├── parser.py        # Log dosyası ayrıştırma
│   ├── models.py        # Veri modelleri
│   └── report.py        # Rapor oluşturma
├── tests/
│   └── test_parser.py   # Birim testleri
├── data/
│   ├── raw_posts.json   # Çekilen ham veri
│   └── app.log          # Üretilen log dosyası
└── reports/
    ├── summary.csv      # CSV raporu
    └── summary.json     # JSON raporu
```

## Testler

```bash
python -m pytest tests/
```