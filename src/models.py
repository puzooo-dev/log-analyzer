from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class HttpMethod(str, Enum):
    """HTTP methods."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"


class LogEntry(BaseModel):
    """Model for a single log entry."""

    ip: str = Field(..., description="Client IP address")
    timestamp: datetime = Field(..., description="Request timestamp")
    method: HttpMethod = Field(..., description="HTTP method")
    path: str = Field(..., description="Request path")
    protocol: str = Field(..., description="Protocol")
    status_code: int = Field(..., ge=100, le=599, description="HTTP status code")
    response_size: int = Field(..., ge=0, description="Response size in bytes")
    response_time: float = Field(..., ge=0, description="Response time in seconds")
    referer: Optional[str] = Field(None, description="Referer header")
    user_agent: Optional[str] = Field(None, description="User-Agent header")


class Statistics(BaseModel):
    """Model for statistics."""

    total_requests: int = Field(..., description="Total number of requests")
    unique_ips: int = Field(..., description="Number of unique IPs")
    avg_response_time: float = Field(..., description="Average response time")
    median_response_time: float = Field(..., description="Median response time")
    p95_response_time: float = Field(..., description="95th percentile of response time")
    p99_response_time: float = Field(..., description="99th percentile of response time")
    min_response_time: float = Field(..., description="Minimum response time")
    max_response_time: float = Field(..., description="Maximum response time")
    status_codes: dict[int, int] = Field(..., description="Status code distribution")
    methods: dict[str, int] = Field(..., description="HTTP methods distribution")
    popular_paths: list[tuple[str, int]] = Field(..., description="Popular request paths")
    total_response_size: int = Field(..., description="Total response size")
    avg_response_size: float = Field(..., description="Average response size")
    error_rate: float = Field(..., description="Error rate (4xx, 5xx responses) in %")
    time_range: tuple[datetime, datetime] = Field(..., description="Time range of logs")
