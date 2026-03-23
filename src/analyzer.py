import statistics
from collections import Counter
from datetime import datetime
from typing import List

from src.models import LogEntry, Statistics


class LogAnalyzer:
    """Log analyzer."""

    def __init__(self):
        self.entries: List[LogEntry] = []

    def add_entries(self, entries: List[LogEntry]) -> None:
        """Add entries for analysis."""
        self.entries.extend(entries)

    def calculate_statistics(self) -> Statistics:
        """
        Calculate statistics for all entries.

        Returns:
            Statistics object with calculated metrics
        """
        if not self.entries:
            raise ValueError("No data to analyze")

        # Sort by time to determine time range
        sorted_by_time = sorted(self.entries, key=lambda x: x.timestamp)

        # Collect response times and sizes
        response_times = [e.response_time for e in self.entries]
        response_sizes = [e.response_size for e in self.entries]

        # Status codes
        status_codes = Counter(e.status_code for e in self.entries)

        # HTTP methods
        methods = Counter(e.method.value for e in self.entries)

        # Popular paths
        paths = Counter(e.path for e in self.entries)
        popular_paths = paths.most_common(10)

        # Unique IPs
        unique_ips = len(set(e.ip for e in self.entries))

        # Error rate
        errors = sum(1 for e in self.entries if e.status_code >= 400)
        error_rate = (errors / len(self.entries)) * 100

        return Statistics(
            total_requests=len(self.entries),
            unique_ips=unique_ips,
            avg_response_time=statistics.mean(response_times),
            median_response_time=statistics.median(response_times),
            p95_response_time=self._percentile(response_times, 95),
            p99_response_time=self._percentile(response_times, 99),
            min_response_time=min(response_times),
            max_response_time=max(response_times),
            status_codes=dict(status_codes),
            methods=dict(methods),
            popular_paths=popular_paths,
            total_response_size=sum(response_sizes),
            avg_response_size=statistics.mean(response_sizes),
            error_rate=error_rate,
            time_range=(sorted_by_time[0].timestamp, sorted_by_time[-1].timestamp),
        )

    def _percentile(self, data: List[float], percentile: float) -> float:
        """
        Calculate percentile value.

        Args:
            data: List of values
            percentile: Percentile (0-100)

        Returns:
            Percentile value
        """
        if not data:
            return 0.0
        n = len(data)
        sorted_data = sorted(data)
        k = (n - 1) * percentile / 100
        f = int(k)
        c = k - f
        if f + 1 < n:
            return sorted_data[f] + c * (sorted_data[f + 1] - sorted_data[f])
        return sorted_data[f]

    def filter_by_time_range(self, start_time: datetime, end_time: datetime) -> List[LogEntry]:
        """
        Filter entries by time range.

        Args:
            start_time: Start of the range
            end_time: End of the range

        Returns:
            Filtered entries
        """
        return [e for e in self.entries if start_time <= e.timestamp <= end_time]

    def filter_by_status_code(self, status_codes: List[int]) -> List[LogEntry]:
        """
        Filter entries by status codes.

        Args:
            status_codes: List of status codes to filter

        Returns:
            Filtered entries
        """
        return [e for e in self.entries if e.status_code in status_codes]

    def get_top_paths(self, n: int = 10) -> List[tuple[str, int]]:
        """
        Get most popular paths.

        Args:
            n: Number of paths

        Returns:
            List of tuples (path, count)
        """
        paths = Counter(e.path for e in self.entries)
        return paths.most_common(n)
