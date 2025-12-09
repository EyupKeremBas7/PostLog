import requests
import json
from pathlib import Path

Path("data").mkdir(exist_ok=True)
URL = "https://jsonplaceholder.typicode.com/posts"
JSON_FILE = Path("data/raw_posts.json")

def fetch_posts(limit: int = 100) -> list[dict]:
    datum = []
    try:
        
        response = requests.get(url=URL, timeout=10)
        response.raise_for_status() 
        datum = response.json()
        print("API'den veri başarıyla çekildi.")
        
    except requests.Timeout:
        print("Hata: İstek zaman aşımına uğradı.")
        return []
    except requests.RequestException as e:
        print(f"Hata oluştu: {e}")
        return []

    # Veriyi kaydet
    with JSON_FILE.open("w", encoding="UTF-8") as raw_data:
        json.dump(datum[:limit], raw_data, indent=4)
        print(f"{JSON_FILE} dosyası başarıyla oluşturuldu.")
    
    return datum[:limit]