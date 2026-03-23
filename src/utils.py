import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

from src.models import Statistics


class StatisticsExporter:
    """Экспорт статистики в различные форматы."""

    @staticmethod
    def to_json(stats: Statistics, file_path: Path) -> None:
        """
        Экспорт в JSON.

        Args:
            stats: Объект статистики
            file_path: Путь для сохранения
        """
        def json_serializer(obj: Any) -> str:
            """Сериализатор для datetime объектов."""
            if isinstance(obj, datetime):
                return obj.isoformat()
            raise TypeError(f"Type {type(obj)} not serializable")

        data = stats.model_dump()
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, default=json_serializer, indent=2, ensure_ascii=False)

    @staticmethod
    def to_text(stats: Statistics) -> str:
        """
        Форматирование статистики в читаемый текст.

        Args:
            stats: Объект статистики

        Returns:
            Отформатированная строка
        """
        lines = [
            "=" * 60,
            "СТАТИСТИКА ЗАПРОСОВ",
            "=" * 60,
            f"Всего запросов: {stats.total_requests}",
            f"Уникальных IP: {stats.unique_ips}",
            f"Диапазон времени: {stats.time_range[0]} - {stats.time_range[1]}",
            "",
            "ВРЕМЯ ОТВЕТА:",
            f"  Среднее: {stats.avg_response_time:.3f} с",
            f"  Медиана: {stats.median_response_time:.3f} с",
            f"  95-й перцентиль: {stats.p95_response_time:.3f} с",
            f"  99-й перцентиль: {stats.p99_response_time:.3f} с",
            f"  Минимальное: {stats.min_response_time:.3f} с",
            f"  Максимальное: {stats.max_response_time:.3f} с",
            "",
            "РАЗМЕР ОТВЕТА:",
            f"  Общий: {stats.total_response_size / (1024*1024):.2f} MB",
            f"  Средний: {stats.avg_response_size / 1024:.2f} KB",
            "",
            "СТАТУС КОДЫ:",
        ]

        for code, count in sorted(stats.status_codes.items()):
            percentage = (count / stats.total_requests) * 100
            lines.append(f"  {code}: {count} ({percentage:.1f}%)")

        lines.extend([
            f"Процент ошибок: {stats.error_rate:.1f}%",
            "",
            "HTTP МЕТОДЫ:",
        ])

        for method, count in stats.methods.items():
            percentage = (count / stats.total_requests) * 100
            lines.append(f"  {method}: {count} ({percentage:.1f}%)")

        lines.extend([
            "",
            "ПОПУЛЯРНЫЕ ПУТИ:",
        ])

        for path, count in stats.popular_paths:
            lines.append(f"  {path}: {count}")

        lines.append("=" * 60)

        return "\n".join(lines)