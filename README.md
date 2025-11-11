# Video Cutter

A command-line application to cut videos and convert them to MP3s.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/video-cutter.git
   cd video-cutter
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Cutting Videos

To cut a video, use the `cut` command:

```bash
python -m video_cutter.cli cut <video_path> <cuts_csv_path> <output_path>
```

- `<video_path>`: Path to the video file.
- `<cuts_csv_path>`: Path to the CSV file with cutting timestamps.
- `<output_path>`: Directory to save the cut videos.

The CSV file should have the following format:

```csv
filename,start_timestamp,end_timestamp
cut1,00:00:00,00:00:10
cut2,00:00:15,00:00:25
```

### Converting to MP3

To convert MP4 videos to MP3, use the `to-mp3` command:

```bash
python -m video_cutter.cli to-mp3 <input_path> <output_path>
```

- `<input_path>`: Directory with the MP4 files.
- `<output_path>`: Directory to save the MP3 files.

## Running Tests

To run the tests, use `pytest`:

```bash
pytest
```
