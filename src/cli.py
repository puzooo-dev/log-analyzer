from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from src.analyzer import LogAnalyzer
from src.parser import LogParser
from src.utils import StatisticsExporter

app = typer.Typer(
    name="log-analyzer",
    help="Web server log analyzer",
    add_completion=False,
)
console = Console()


@app.command()
def analyze(
    log_file: Path = typer.Argument(
        ...,
        help="Path to the log file",
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file for saving results (JSON)",
    ),
    format: str = typer.Option(
        "text",
        "--format",
        "-f",
        help="Output format (text/json)",
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Verbose output",
    ),
) -> None:
    """
    Analyze log file and display statistics.
    """
    try:
        # Parsing logs
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("[cyan]Parsing logs...", total=None)

            parser = LogParser(log_file)
            entries = list(parser.parse_file())

            progress.update(task, completed=True)

        if not entries:
            console.print("[red]No valid log entries found[/red]")
            raise typer.Exit(1)

        if verbose:
            console.print(f"[green]Found {len(entries)} entries[/green]")

        # Analysis
        analyzer = LogAnalyzer()
        analyzer.add_entries(entries)
        stats = analyzer.calculate_statistics()

        # Output results
        exporter = StatisticsExporter()

        if format.lower() == "json":
            if output:
                exporter.to_json(stats, output)
                console.print(f"[green]Results saved to {output}[/green]")
            else:
                console.print_json(data=stats.model_dump())
        else:
            console.print(exporter.to_text(stats))

    except FileNotFoundError as e:
        console.print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Unexpected error: {e}[/red]")
        if verbose:
            console.print_exception()
        raise typer.Exit(1)


@app.command()
def watch(
    log_file: Path = typer.Argument(
        ...,
        help="Path to the log file to monitor",
        exists=True,
    ),
    interval: int = typer.Option(
        5,
        "--interval",
        "-i",
        help="Update interval in seconds",
    ),
) -> None:
    """
    Real-time mode - monitor log file changes.
    """
    from time import sleep

    console.print("[yellow]Real-time mode (Ctrl+C to exit)[/yellow]")

    last_position = log_file.stat().st_size

    try:
        while True:
            current_position = log_file.stat().st_size

            if current_position > last_position:
                with open(log_file, "r") as f:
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

                    # Clear screen and print updated statistics
                    console.clear()
                    console.print(StatisticsExporter.to_text(stats))

                last_position = current_position

            sleep(interval)

    except KeyboardInterrupt:
        console.print("\n[yellow]Shutting down...[/yellow]")


@app.command()
def validate(
    log_file: Path = typer.Argument(
        ...,
        help="Path to the log file for validation",
        exists=True,
    ),
) -> None:
    """
    Validate log file format.
    """
    parser = LogParser(log_file)

    total_lines = 0
    valid_lines = 0

    with Progress() as progress:
        task = progress.add_task("[cyan]Validating...", total=None)

        with open(log_file, "r") as f:
            for line in f:
                total_lines += 1
                if parser.parse_line(line):
                    valid_lines += 1

                if total_lines % 1000 == 0:
                    progress.update(task, description=f"[cyan]Processed {total_lines} lines")

    console.print("\n[bold]Validation results:[/bold]")
    console.print(f"Total lines: {total_lines}")
    console.print(f"Valid entries: {valid_lines}")
    console.print(f"Valid percentage: {(valid_lines/total_lines)*100:.1f}%")


if __name__ == "__main__":
    app()
