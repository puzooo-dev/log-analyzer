from datetime import datetime
from pathlib import Path
from src.parser import LogParser
from src.models import HttpMethod

class TestLogParser:
    """Тесты для парсера логов."""

    def test_parse_valid_line(self, tmp_path):
        """Тест парсинга валидной строки."""
        log_line = (
            '192.168.1.1 - - [10/Oct/2023:13:55:36 +0000] '
            '"GET /api/users HTTP/1.1" 200 1234 '
            '"-" "Mozilla/5.0" 0.123'
        )

        log_file = tmp_path / "test.log"
        log_file.write_text(log_line)

        parser = LogParser(log_file)
        entry = parser.parse_line(log_line)

        assert entry is not None
        assert entry.ip == "192.168.1.1"
        assert entry.method == HttpMethod.GET
        assert entry.path == "/api/users"
        assert entry.status_code == 200
        assert entry.response_size == 1234
        assert entry.response_time == 0.123

    def test_parse_invalid_line(self, tmp_path):
        """Тест парсинга невалидной строки."""
        log_line = "invalid log line"

        log_file = tmp_path / "test.log"
        log_file.write_text(log_line)

        parser = LogParser(log_file)
        entry = parser.parse_line(log_line)

        assert entry is None

    def test_parse_file(self, tmp_path):
        """Тест парсинга файла."""
        log_lines = [
            '192.168.1.1 - - [10/Oct/2023:13:55:36 +0000] "GET /api/users HTTP/1.1" 200 1234 "-" "Mozilla/5.0" 0.123',
            '192.168.1.2 - - [10/Oct/2023:13:55:37 +0000] "POST /api/orders HTTP/1.1" 201 5678 "-" "Mozilla/5.0" 0.456',
            'invalid line',
        ]

        log_file = tmp_path / "test.log"
        log_file.write_text("\n".join(log_lines))

        parser = LogParser(log_file)
        entries = list(parser.parse_file())

        assert len(entries) == 2
        assert entries[0].ip == "192.168.1.1"
        assert entries[1].ip == "192.168.1.2"