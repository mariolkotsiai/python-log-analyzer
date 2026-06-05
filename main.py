import click
from src.parser import parse_log_file
from src.analyzer import analyze_logs
from src.reporter import print_report, save_report


@click.command()
@click.argument("logfile", type=click.Path(exists=True))
@click.option("--output", "-o", default=None, help="Save report to a file")
@click.option("--save", "-s", is_flag=True, help="Auto-save report to reports/ folder")
def main(logfile: str, output: str, save: bool):
    """
    🔍 Python Log Analyzer — Analyze log files and generate reports.

    LOGFILE: Path to the log file to analyze.
    """

    click.echo(f"\n📂 Analyzing: {logfile}\n")

    # Parse
    entries = parse_log_file(logfile)

    if not entries:
        click.echo("❌ No valid log entries found. Check the log format.")
        return

    # Analyze
    analysis = analyze_logs(entries)

    # Print report
    print_report(analysis)

    # Save if requested
    if save:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"reports/report_{timestamp}.txt"
        save_report(analysis, output_path)
    elif output:
        save_report(analysis, output)


if __name__ == "__main__":
    main()