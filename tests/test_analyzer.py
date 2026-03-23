from datetime import datetime

import pytest

from src.analyzer import LogAnalyzer
from src.models import HttpMethod, LogEntry


class TestLogAnalyzer:
    """Tests for log analyzer."""

    @pytest.fixture
    def sample_entries(self):
        """Fixture with sample log entries."""
        return [
            LogEntry(
                ip="192.168.1.1",
                timestamp=datetime(2023, 10, 10, 13, 55, 36),
                method=HttpMethod.GET,
                path="/api/users",
                protocol="HTTP/1.1",
                status_code=200,
                response_size=1024,
                response_time=0.123,
                referer=None,
                user_agent="Mozilla/5.0",
            ),
            LogEntry(
                ip="192.168.1.2",
                timestamp=datetime(2023, 10, 10, 13, 55, 37),
                method=HttpMethod.POST,
                path="/api/orders",
                protocol="HTTP/1.1",
                status_code=404,
                response_size=2048,
                response_time=0.456,
                referer=None,
                user_agent="Mozilla/5.0",
            ),
            LogEntry(
                ip="192.168.1.1",
                timestamp=datetime(2023, 10, 10, 13, 55, 38),
                method=HttpMethod.GET,
                path="/api/users",
                protocol="HTTP/1.1",
                status_code=500,
                response_size=512,
                response_time=1.230,
                referer=None,
                user_agent="Mozilla/5.0",
            ),
        ]

    def test_add_entries(self, sample_entries):
        """Test adding entries to analyzer."""
        analyzer = LogAnalyzer()
        analyzer.add_entries(sample_entries)

        assert len(analyzer.entries) == 3
        assert analyzer.entries[0].ip == "192.168.1.1"

    def test_calculate_statistics(self, sample_entries):
        """Test calculation of statistics."""
        analyzer = LogAnalyzer()
        analyzer.add_entries(sample_entries)
        stats = analyzer.calculate_statistics()

        assert stats.total_requests == 3
        assert stats.unique_ips == 2
        assert stats.avg_response_time == pytest.approx(0.603, abs=0.001)
        assert stats.min_response_time == 0.123
        assert stats.max_response_time == 1.230
        assert 200 in stats.status_codes
        assert stats.status_codes[200] == 1
        assert "GET" in stats.methods
        assert stats.methods["GET"] == 2
        assert len(stats.popular_paths) > 0
        assert stats.popular_paths[0][0] == "/api/users"
        assert stats.error_rate == pytest.approx(66.66, abs=0.01)

    def test_empty_analysis(self):
        """Test analysis with no data."""
        analyzer = LogAnalyzer()

        with pytest.raises(ValueError, match="No data to analyze"):
            analyzer.calculate_statistics()

    def test_filter_by_time_range(self, sample_entries):
        """Test filtering by time range."""
        analyzer = LogAnalyzer()
        analyzer.add_entries(sample_entries)

        start = datetime(2023, 10, 10, 13, 55, 36)
        end = datetime(2023, 10, 10, 13, 55, 37)

        filtered = analyzer.filter_by_time_range(start, end)

        assert len(filtered) == 2
        assert filtered[0].timestamp == datetime(2023, 10, 10, 13, 55, 36)
        assert filtered[1].timestamp == datetime(2023, 10, 10, 13, 55, 37)

    def test_filter_by_status_code(self, sample_entries):
        """Test filtering by status code."""
        analyzer = LogAnalyzer()
        analyzer.add_entries(sample_entries)

        filtered = analyzer.filter_by_status_code([200, 404])

        assert len(filtered) == 2
        assert filtered[0].status_code == 200
        assert filtered[1].status_code == 404

    def test_get_top_paths(self, sample_entries):
        """Test getting most popular paths."""
        analyzer = LogAnalyzer()
        analyzer.add_entries(sample_entries)

        top_paths = analyzer.get_top_paths(1)

        assert len(top_paths) == 1
        assert top_paths[0][0] == "/api/users"
        assert top_paths[0][1] == 2
