from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from datetime import datetime
import os

console = Console()


def print_report(analysis: dict) -> None:
    """Print a formatted report to the terminal."""

    if not analysis:
        console.print("[red]No log entries found![/red]")
        return

    # Header
    console.print(Panel.fit(
        "[bold cyan]📊 Log Analysis Report[/bold cyan]",
        border_style="cyan"
    ))

    # Summary table
    table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="white")

    table.add_row("Total Entries", str(analysis["total_entries"]))
    table.add_row("Start Time", str(analysis["start_time"]))
    table.add_row("End Time", str(analysis["end_time"]))
    table.add_row("Duration", str(analysis["duration"]))
    table.add_row("[red]Errors[/red]", str(analysis["error_count"]))
    table.add_row("[yellow]Warnings[/yellow]", str(analysis["warning_count"]))
    table.add_row("[bold red]Criticals[/bold red]", str(analysis["critical_count"]))

    console.print(table)

    # Top errors
    if analysis["top_errors"]:
        console.print("\n[bold red]🔴 Top Errors:[/bold red]")
        for i, (msg, count) in enumerate(analysis["top_errors"], 1):
            console.print(f"  {i}. ([red]{count}x[/red]) {msg}")

    # Warnings
    if analysis["warnings"]:
        console.print("\n[bold yellow]⚠️  Warnings:[/bold yellow]")
        for w in analysis["warnings"][:5]:
            console.print(f"  • {w.timestamp} — {w.message}")


def save_report(analysis: dict, output_path: str) -> None:
    """Save the report as a text file."""

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("LOG ANALYSIS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Total Entries : {analysis['total_entries']}\n")
        f.write(f"Errors        : {analysis['error_count']}\n")
        f.write(f"Warnings      : {analysis['warning_count']}\n")
        f.write(f"Criticals     : {analysis['critical_count']}\n")
        f.write(f"Start Time    : {analysis['start_time']}\n")
        f.write(f"End Time      : {analysis['end_time']}\n")
        f.write(f"Duration      : {analysis['duration']}\n\n")

        if analysis["top_errors"]:
            f.write("TOP ERRORS:\n")
            for i, (msg, count) in enumerate(analysis["top_errors"], 1):
                f.write(f"  {i}. ({count}x) {msg}\n")

    console.print(f"\n[green]✅ Report saved to: {output_path}[/green]")
