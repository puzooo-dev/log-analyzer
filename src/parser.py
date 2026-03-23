import re
from datetime import datetime
from pathlib import Path
from typing import Generator, Optional

from src.models import HttpMethod, LogEntry


class LogParser:
    """Nginx log parser."""

    # Regular expression for parsing nginx combined log format
    LOG_PATTERN = re.compile(
        r"(?P<ip>\S+) - - \[(?P<timestamp>[^\]]+)\] "
        r'"(?P<method>\S+) (?P<path>\S+) (?P<protocol>\S+)" '
        r"(?P<status_code>\d+) (?P<response_size>\d+) "
        r'"(?P<referer>[^"]*)" "(?P<user_agent>[^"]*)" '
        r"(?P<response_time>\d+\.?\d*)"
    )

    TIMESTAMP_FORMAT = "%d/%b/%Y:%H:%M:%S %z"

    def __init__(self, file_path: Path):
        """
        Initialize the parser.

        Args:
            file_path: Path to the log file
        """
        self.file_path = Path(file_path)
        if not self.file_path.exists():
            raise FileNotFoundError(f"Log file not found: {file_path}")

    def parse_line(self, line: str) -> Optional[LogEntry]:
        """
        Parse a single log line.

        Args:
            line: Log line string

        Returns:
            LogEntry or None if line doesn't match format
        """
        match = self.LOG_PATTERN.match(line.strip())
        if not match:
            return None

        try:
            data = match.groupdict()

            # Parse timestamp
            timestamp = datetime.strptime(data["timestamp"], self.TIMESTAMP_FORMAT)

            # Create log entry
            return LogEntry(
                ip=data["ip"],
                timestamp=timestamp,
                method=HttpMethod(data["method"]),
                path=data["path"],
                protocol=data["protocol"],
                status_code=int(data["status_code"]),
                response_size=int(data["response_size"]),
                response_time=float(data["response_time"]),
                referer=data["referer"] if data["referer"] != "-" else None,
                user_agent=data["user_agent"] if data["user_agent"] != "-" else None,
            )
        except (ValueError, KeyError) as e:
            # Log parsing error
            print(f"Parsing error: {e}")
            return None

    def parse_file(self) -> Generator[LogEntry, None, None]:
        """
        Parse the entire log file.

        Returns:
            Generator of log entries
        """
        with open(self.file_path, "r", encoding="utf-8") as f:
            for line in f:
                entry = self.parse_line(line)
                if entry:
                    yield entry

    def parse_file_with_progress(self) -> Generator[LogEntry, None, None]:
        """
        Parse file with progress indication.

        Returns:
            Generator of log entries
        """
        total_lines = sum(1 for _ in open(self.file_path, "r"))
        processed = 0
        errors = 0

        with open(self.file_path, "r", encoding="utf-8") as f:
            for line in f:
                entry = self.parse_line(line)
                processed += 1

                if entry:
                    yield entry
                else:
                    errors += 1

                # Show progress every 1000 lines
                if processed % 1000 == 0:
                    print(f"Progress: {processed}/{total_lines} lines, errors: {errors}")
