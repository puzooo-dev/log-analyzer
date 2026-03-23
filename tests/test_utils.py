import json
from datetime import datetime

import pytest

from src.models import Statistics
from src.utils import StatisticsExporter


class TestStatisticsExporter:
    """Tests for statistics export functionality."""

    @pytest.fixture
    def sample_stats(self):
        """Fixture with sample statistics."""
        now = datetime.now()
        return Statistics(
            total_requests=100,
            unique_ips=50,
            avg_response_time=0.15,
            median_response_time=0.12,
            p95_response_time=0.45,
            p99_response_time=0.67,
            min_response_time=0.01,
            max_response_time=1.23,
            status_codes={200: 80, 404: 15, 500: 5},
            methods={"GET": 70, "POST": 30},
            popular_paths=[("/api/users", 40), ("/api/orders", 30)],
            total_response_size=1024000,
            avg_response_size=10240,
            error_rate=20.0,
            time_range=(now, now),
        )

    def test_to_json(self, sample_stats, tmp_path):
        """Test JSON export."""
        exporter = StatisticsExporter()
        output_file = tmp_path / "stats.json"

        exporter.to_json(sample_stats, output_file)

        assert output_file.exists()

        with open(output_file) as f:
            data = json.load(f)

        assert data["total_requests"] == 100
        assert data["unique_ips"] == 50
        assert data["avg_response_time"] == 0.15
        assert "time_range" in data

    def test_to_text(self, sample_stats):
        """Test text formatting."""
        exporter = StatisticsExporter()
        text = exporter.to_text(sample_stats)

        assert "REQUEST STATISTICS" in text
        assert "Total requests: 100" in text
        assert "Unique IPs: 50" in text
        assert "Average: 0.150 s" in text
        assert "200: 80 (80.0%)" in text
        assert "GET: 70 (70.0%)" in text
        assert "/api/users: 40" in text
