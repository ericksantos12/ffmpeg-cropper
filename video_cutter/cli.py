import click
from rich.console import Console
from rich.traceback import install

from video_cutter.logic import ffmpeg_cut, ffmpeg_mp4_to_mp3

install()
console = Console()

@click.group()
def cli():
    pass

@cli.command()
@click.argument('video_path', type=click.Path(exists=True))
@click.argument('cuts_csv_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
def cut(video_path, cuts_csv_path, output_path):
    """Cuts a video based on a CSV file."""
    try:
        ffmpeg_cut(video_path, cuts_csv_path, output_path)
        console.print("[bold green]Video cutting complete![/bold green]")
    except Exception as e:
        console.print(f"[bold red]An error occurred: {e}[/bold red]")

@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
def to_mp3(input_path, output_path):
    """Converts all MP4 files in a directory to MP3."""
    try:
        ffmpeg_mp4_to_mp3(input_path, output_path)
        console.print("[bold green]MP3 conversion complete![/bold green]")
    except Exception as e:
        console.print(f"[bold red]An error occurred: {e}[/bold red]")

if __name__ == '__main__':
    cli()
