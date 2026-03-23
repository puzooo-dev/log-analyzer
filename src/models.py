python
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class HttpMethod(str, Enum):
    """HTTP методы."""
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    PATCH = "PATCH"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"


class LogEntry(BaseModel):
    """Модель для одной записи лога."""
    ip: str = Field(..., description="IP адрес клиента")
    timestamp: datetime = Field(..., description="Время запроса")
    method: HttpMethod = Field(..., description="HTTP метод")
    path: str = Field(..., description="Путь запроса")
    protocol: str = Field(..., description="Протокол")
    status_code: int = Field(..., ge=100, le=599, description="HTTP статус код")
    response_size: int = Field(..., ge=0, description="Размер ответа в байтах")
    response_time: float = Field(..., ge=0, description="Время ответа в секундах")
    referer: Optional[str] = Field(None, description="Referer заголовок")
    user_agent: Optional[str] = Field(None, description="User-Agent заголовок")


class Statistics(BaseModel):
    """Модель для статистики."""
    total_requests: int = Field(..., description="Общее количество запросов")
    unique_ips: int = Field(..., description="Количество уникальных IP")
    avg_response_time: float = Field(..., description="Среднее время ответа")
    median_response_time: float = Field(..., description="Медианное время ответа")
    p95_response_time: float = Field(..., description="95-й перцентиль времени ответа")
    p99_response_time: float = Field(..., description="99-й перцентиль времени ответа")
    min_response_time: float = Field(..., description="Минимальное время ответа")
    max_response_time: float = Field(..., description="Максимальное время ответа")
    status_codes: dict[int, int] = Field(..., description="Распределение статус кодов")
    methods: dict[str, int] = Field(..., description="Распределение HTTP методов")
    popular_paths: list[tuple[str, int]] = Field(..., description="Популярные пути")
    total_response_size: int = Field(..., description="Общий размер ответов")
    avg_response_size: float = Field(..., description="Средний размер ответа")
    error_rate: float = Field(..., description="Процент ошибок (4xx, 5xx)")
    time_range: tuple[datetime, datetime] = Field(..., description="Диапазон времени")