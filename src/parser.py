import re
from datetime import datetime
from models import LogRecord
from pathlib import Path

LOG_FILE = Path("data/app.log")

LOG_PATTERN = re.compile(
    r"\[(?P<timestamp>.*?)\]\s+"         
    r"(?P<level>\w+)\s+"                 
    r"\(user_id=(?P<uid>\d+),\s+"        
    r"post_id=(?P<pid>\d+)\):\s+"        
    r"(?P<message>.*)"                   
)

def parse_log_line(line: str) -> LogRecord | None:
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None

    data = match.groupdict()
    try:
        dt = datetime.strptime(data["timestamp"], "%Y-%m-%d %H:%M:%S")
        
        return LogRecord(
            timestamp=dt,
            level=data["level"],
            user_id=int(data["uid"]),
            post_id=int(data["pid"]),
            message=data["message"]
        )
    except Exception as e:
        print(f"Satır işlenirken hata: {e}")
        return None

def parse_all_logs() -> list[LogRecord]:
    if not LOG_FILE.exists():
        print(f"Hata: {LOG_FILE} bulunamadı.")
        return []

    records = []
    with LOG_FILE.open("r", encoding="UTF-8") as f:
        for line in f:
            record = parse_log_line(line)
            if record:
                records.append(record)
    return records