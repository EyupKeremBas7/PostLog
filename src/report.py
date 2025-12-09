import csv
import json
from pathlib import Path
from collections import defaultdict
from parser import parse_all_logs

REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)
CSV_FILE = REPORTS_DIR / "summary.csv"
JSON_FILE = REPORTS_DIR / "summary.json"

def create_reports():
    logs = parse_all_logs()
    if not logs:
        print("Analiz edilecek log bulunamadı.")
        return

    total_logs = len(logs)
    level_counts = defaultdict(int)
    user_stats = defaultdict(lambda: {"total": 0, "errors": 0})
    error_messages = []

    for log in logs:
        level_counts[log.level] += 1
        
        u_stat = user_stats[log.user_id] 
        u_stat["total"] += 1
        
        if log.is_error:
            u_stat["errors"] += 1
            error_messages.append(log.message)

    top_errors = sorted(error_messages, key=len, reverse=True)[:5]

    try:
        with CSV_FILE.open("w", newline='', encoding="UTF-8") as f:
            writer = csv.writer(f)
            writer.writerow(["level", "count"]) 
            for lvl, count in level_counts.items():
                writer.writerow([lvl, count])
        print(f"CSV raporu oluşturuldu: {CSV_FILE}")
    except Exception as e:
        print(f"CSV yazma hatası: {e}")

    report_data = {
        "total_logs": total_logs,
        "by_level": dict(level_counts),
        "by_user": dict(user_stats),
        "top_error_messages": top_errors
    }

    try:
        with JSON_FILE.open("w", encoding="UTF-8") as f:
            json.dump(report_data, f, indent=4)
        print(f"JSON raporu oluşturuldu: {JSON_FILE}")
    except Exception as e:
        print(f"JSON yazma hatası: {e}")