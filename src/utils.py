import json
from datetime import datetime
from pathlib import Path
from typing import Any

from src.models import Statistics


class StatisticsExporter:
    """Export statistics to various formats."""

    @staticmethod
    def to_json(stats: Statistics, file_path: Path) -> None:
        """
        Export to JSON.

        Args:
            stats: Statistics object
            file_path: Output file path
        """

        def json_serializer(obj: Any) -> str:
            """Serializer for datetime objects."""
            if isinstance(obj, datetime):
                return obj.isoformat()
            raise TypeError(f"Type {type(obj)} not serializable")

        data = stats.model_dump()
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, default=json_serializer, indent=2, ensure_ascii=False)

    @staticmethod
    def to_text(stats: Statistics) -> str:
        """
        Format statistics into a readable text.

        Args:
            stats: Statistics object

        Returns:
            Formatted string
        """
        lines = [
            "=" * 60,
            "REQUEST STATISTICS",
            "=" * 60,
            f"Total requests: {stats.total_requests}",
            f"Unique IPs: {stats.unique_ips}",
            f"Time range: {stats.time_range[0]} - {stats.time_range[1]}",
            "",
            "RESPONSE TIME:",
            f"  Average: {stats.avg_response_time:.3f} s",
            f"  Median: {stats.median_response_time:.3f} s",
            f"  95th percentile: {stats.p95_response_time:.3f} s",
            f"  99th percentile: {stats.p99_response_time:.3f} s",
            f"  Minimum: {stats.min_response_time:.3f} s",
            f"  Maximum: {stats.max_response_time:.3f} s",
            "",
            "RESPONSE SIZE:",
            f"  Total: {stats.total_response_size / (1024*1024):.2f} MB",
            f"  Average: {stats.avg_response_size / 1024:.2f} KB",
            "",
            "STATUS CODES:",
        ]

        for code, count in sorted(stats.status_codes.items()):
            percentage = (count / stats.total_requests) * 100
            lines.append(f"  {code}: {count} ({percentage:.1f}%)")

        lines.extend(
            [
                f"Error rate: {stats.error_rate:.1f}%",
                "",
                "HTTP METHODS:",
            ]
        )

        for method, count in stats.methods.items():
            percentage = (count / stats.total_requests) * 100
            lines.append(f"  {method}: {count} ({percentage:.1f}%)")

        lines.extend(
            [
                "",
                "POPULAR PATHS:",
            ]
        )

        for path, count in stats.popular_paths:
            lines.append(f"  {path}: {count}")

        lines.append("=" * 60)

        return "\n".join(lines)
