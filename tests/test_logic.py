import os
import subprocess
from unittest.mock import MagicMock, patch
import pytest
from video_cutter.logic import create_dir, ffmpeg_cut, ffmpeg_mp4_to_mp3

@pytest.fixture
def mock_subprocess_run():
    with patch('subprocess.run') as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        yield mock_run

def test_create_dir(tmp_path):
    d = tmp_path / "test_dir"
    assert not d.exists()
    create_dir(str(d))
    assert d.exists()

def test_ffmpeg_cut(tmp_path, mock_subprocess_run):
    video_path = "test.mp4"
    cuts_csv_path = tmp_path / "cuts.csv"
    output_path = tmp_path / "output"

    with open(cuts_csv_path, "w") as f:
        f.write("filename,start,end\n")
        f.write("cut1,00:00:00,00:00:01\n")

    ffmpeg_cut(video_path, str(cuts_csv_path), str(output_path))

    mock_subprocess_run.assert_called_once()
    assert "ffmpeg" in mock_subprocess_run.call_args[0][0]

def test_ffmpeg_cut_failure(tmp_path, mock_subprocess_run):
    video_path = "test.mp4"
    cuts_csv_path = tmp_path / "cuts.csv"
    output_path = tmp_path / "output"

    with open(cuts_csv_path, "w") as f:
        f.write("filename,start,end\n")
        f.write("cut1,00:00:00,00:00:01\n")

    mock_subprocess_run.return_value = MagicMock(returncode=1, stderr=b"Error")

    with pytest.raises(Exception):
        ffmpeg_cut(video_path, str(cuts_csv_path), str(output_path))

def test_ffmpeg_mp4_to_mp3(tmp_path, mock_subprocess_run):
    input_path = tmp_path / "input"
    output_path = tmp_path / "output"
    os.mkdir(input_path)

    with open(input_path / "test.mp4", "w") as f:
        f.write("test")

    ffmpeg_mp4_to_mp3(str(input_path), str(output_path))

    mock_subprocess_run.assert_called_once()
    assert "ffmpeg" in mock_subprocess_run.call_args[0][0]

def test_ffmpeg_mp4_to_mp3_failure(tmp_path, mock_subprocess_run):
    input_path = tmp_path / "input"
    output_path = tmp_path / "output"
    os.mkdir(input_path)

    with open(input_path / "test.mp4", "w") as f:
        f.write("test")

    mock_subprocess_run.return_value = MagicMock(returncode=1, stderr=b"Error")

    with pytest.raises(Exception):
        ffmpeg_mp4_to_mp3(str(input_path), str(output_path))
