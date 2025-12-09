import json
import logging
import random
from pathlib import Path

JSON_FILE = Path("data/raw_posts.json")
LOG_FILE = Path("data/app.log")

def generate_logs():
    if not JSON_FILE.exists():
        print(f"Hata: {JSON_FILE} bulunamadı! Lütfen önce --fetch komutunu çalıştırın.")
        return

    logging.basicConfig(
        filename=LOG_FILE,
        filemode='w', 
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        force=True 
    )

    with JSON_FILE.open("r", encoding="UTF-8") as raw_data:
        posts = json.load(raw_data)

    count = 0
    for post in posts:
        user_id = post.get("userId")
        post_id = post.get("id")
        message = post.get("title", "").replace("\n", " ")

        log_levels = ["INFO", "WARNING", "ERROR"]
        chosen_level = random.choice(log_levels)
        log_content = f"(user_id={user_id}, post_id={post_id}): {message}"

        if chosen_level == "INFO":
            logging.info(log_content)
        elif chosen_level == "WARNING":
            logging.warning(log_content)
        elif chosen_level == "ERROR":
            logging.error(log_content)
        
        count += 1

    print(f"{count} adet log satırı {LOG_FILE} dosyasına yazıldı.")