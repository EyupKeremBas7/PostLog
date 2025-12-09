import unittest
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from parser import parse_log_line


class TestLogParser(unittest.TestCase):

    def test_valid_log_line(self):
        line = "[2025-12-09 14:23:15] INFO (user_id=12, post_id=34): Test mesaji"
        record = parse_log_line(line)
        
        self.assertIsNotNone(record)
        
        self.assertEqual(record.timestamp, datetime(2025, 12, 9, 14, 23, 15))
        self.assertEqual(record.level, "INFO")
        self.assertEqual(record.user_id, 12)
        self.assertEqual(record.post_id, 34)
        self.assertEqual(record.message, "Test mesaji")

    def test_invalid_log_format(self):
        line = "Bu hatali bir log satiridir"
        record = parse_log_line(line)
        self.assertIsNone(record)

    def test_missing_brackets(self):
        line = "2025-12-09 14:23:15 INFO (user_id=12, post_id=34): Mesaj"
        record = parse_log_line(line)
        self.assertIsNone(record)
