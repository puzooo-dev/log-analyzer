from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from src.analyzer import LogAnalyzer
from src.parser import LogParser
from src.utils import StatisticsExporter

app = typer.Typer(
    name="log-analyzer",
    help="Анализатор логов веб-сервера",
    add_completion=False,
)
console = Console()


@app.command()
def analyze(
    log_file: Path = typer.Argument(
        ...,
        help="Путь к файлу логов",
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output", "-o",
        help="Файл для сохранения результатов (JSON)",
    ),
    format: str = typer.Option(
        "text",
        "--format", "-f",
        help="Формат вывода (text/json)",
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose", "-v",
        help="Подробный вывод",
    ),
) -> None:
    """
    Анализ файла логов и вывод статистики.
    """
    try:
        # Парсинг логов
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("[cyan]Парсинг логов...", total=None)

            parser = LogParser(log_file)
            entries = list(parser.parse_file())

            progress.update(task, completed=True)

        if not entries:
            console.print("[red]Не найдено валидных записей в логах[/red]")
            raise typer.Exit(1)

        if verbose:
            console.print(f"[green]Найдено {len(entries)} записей[/green]")

        # Анализ
        analyzer = LogAnalyzer()
        analyzer.add_entries(entries)
        stats = analyzer.calculate_statistics()

        # Вывод результатов
        exporter = StatisticsExporter()

        if format.lower() == "json":
            if output:
                exporter.to_json(stats, output)
                console.print(f"[green]Результаты сохранены в {output}[/green]")
            else:
                console.print_json(data=stats.model_dump())
        else:
            console.print(exporter.to_text(stats))

    except FileNotFoundError as e:
        console.print(f"[red]Ошибка: {e}[/red]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Неожиданная ошибка: {e}[/red]")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def watch(
    log_file: Path = typer.Argument(
        ...,
        help="Путь к файлу логов для отслеживания",
        exists=True,
    ),
    interval: int = typer.Option(
        5,
        "--interval", "-i",
        help="Интервал обновления в секундах",
    ),
) -> None:
    """
    Режим реального времени - отслеживание изменений в логе.
    """
    from time import sleep

    console.print("[yellow]Режим реального времени (Ctrl+C для выхода)[/yellow]")

    last_position = log_file.stat().st_size

    try:
        while True:
            current_position = log_file.stat().st_size

            if current_position > last_position:
                with open(log_file, 'r') as f:
                    f.seek(last_position)
                    new_lines = f.readlines()

                parser = LogParser(log_file)
                entries = []
                for line in new_lines:
                    entry = parser.parse_line(line)
                    if entry:
                        entries.append(entry)

                if entries:
                    analyzer = LogAnalyzer()
                    analyzer.add_entries(entries)
                    stats = analyzer.calculate_statistics()

                    # Очищаем экран и выводим новую статистику
                    console.clear()
                    console.print(StatisticsExporter.to_text(stats))

                last_position = current_position

            sleep(interval)

    except KeyboardInterrupt:
        console.print("\n[yellow]Завершение работы...[/yellow]")


@app.command()
def validate(
    log_file: Path = typer.Argument(
        ...,
        help="Путь к файлу логов для валидации",
        exists=True,
    ),
) -> None:
    """
    Проверка формата файла логов.
    """
    parser = LogParser(log_file)

    total_lines = 0
    valid_lines = 0

    with Progress() as progress:
        task = progress.add_task("[cyan]Валидация...", total=None)

        with open(log_file, 'r') as f:
            for line in f:
                total_lines += 1
                if parser.parse_line(line):
                    valid_lines += 1

                if total_lines % 1000 == 0:
                    progress.update(task, description=f"[cyan]Проверено {total_lines} строк")

    console.print(f"\n[bold]Результаты валидации:[/bold]")
    console.print(f"Всего строк: {total_lines}")
    console.print(f"Валидных записей: {valid_lines}")
    console.print(f"Процент валидных: {(valid_lines/total_lines)*100:.1f}%")


if __name__ == "__main__":
    app()