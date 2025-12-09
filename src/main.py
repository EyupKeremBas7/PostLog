import argparse
from fetcher import fetch_posts
from log_generator import generate_logs
from report import create_reports

def main():
    parser = argparse.ArgumentParser(description="Log Yönetim ve Analiz Aracı")
    
    parser.add_argument("--fetch", action="store_true", 
                        help="API'den verileri çeker ve kaydeder.")
    parser.add_argument("--generate", action="store_true", 
                        help="Kaydedilen verilerden sentetik log üretir.")
    parser.add_argument("--analyze", action="store_true", 
                        help="Log dosyasını analiz eder ve raporlar oluşturur.")

    args = parser.parse_args()

    if not any(vars(args).values()):
        parser.print_help()
        return

    if args.fetch:
        print("--- Veri Çekme İşlemi Başlatılıyor ---")
        fetch_posts()
        print("-" * 30)

    if args.generate:
        print("--- Log Üretim İşlemi Başlatılıyor ---")
        generate_logs()
        print("-" * 30)

    if args.analyze:
        print("--- Analiz ve Raporlama Başlatılıyor ---")
        create_reports()
        print("-" * 30)

if __name__ == "__main__":
    main()