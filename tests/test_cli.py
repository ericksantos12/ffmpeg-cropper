from click.testing import CliRunner
from unittest.mock import patch
import pytest
from video_cutter.cli import cli

@pytest.fixture
def runner():
    return CliRunner()

@patch('video_cutter.cli.ffmpeg_cut')
def test_cut_command(mock_ffmpeg_cut, runner, tmp_path):
    video_path = "test.mp4"
    cuts_csv_path = tmp_path / "cuts.csv"
    output_path = tmp_path / "output"

    with open(cuts_csv_path, "w") as f:
        f.write("filename,start,end\n")
        f.write("cut1,00:00:00,00:00:01\n")

    # Create a dummy video file
    with open(video_path, "w") as f:
        f.write("test")

    result = runner.invoke(cli, ['cut', video_path, str(cuts_csv_path), str(output_path)])

    assert result.exit_code == 0
    assert "Video cutting complete!" in result.output
    mock_ffmpeg_cut.assert_called_once_with(video_path, str(cuts_csv_path), str(output_path))

@patch('video_cutter.cli.ffmpeg_mp4_to_mp3')
def test_to_mp3_command(mock_ffmpeg_mp4_to_mp3, runner, tmp_path):
    input_path = tmp_path / "input"
    output_path = tmp_path / "output"

    input_path.mkdir()

    result = runner.invoke(cli, ['to-mp3', str(input_path), str(output_path)])

    assert result.exit_code == 0
    assert "MP3 conversion complete!" in result.output
    mock_ffmpeg_mp4_to_mp3.assert_called_once_with(str(input_path), str(output_path))
