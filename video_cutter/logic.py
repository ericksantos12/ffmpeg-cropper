import os
import subprocess

def create_dir(path):
    if not os.path.exists(path):
        os.mkdir(path)

def ffmpeg_cut(video_path, cuts_csv_path, output_path):
    create_dir(output_path)
    with open(cuts_csv_path) as f:
        # Skip header
        f.readline()
        for line in f.readlines():
            filename, start, end = line.strip().split(',')
            output_video_path = os.path.join(output_path, filename + ".mp4")

            if not os.path.isfile(output_video_path):
                cmd = ["ffmpeg", "-i", video_path, "-ss", start, "-to", end, "-c", "copy", output_video_path]
                result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                if result.returncode != 0:
                    raise Exception(f"ffmpeg failed for {output_video_path}: {result.stderr.decode()}")

def ffmpeg_mp4_to_mp3(input_path, output_path):
    create_dir(output_path)
    for filename in os.listdir(input_path):
        if filename.endswith(".mp4"):
            input_video_path = os.path.join(input_path, filename)
            output_audio_path = os.path.join(output_path, filename[:-4] + ".mp3")

            if not os.path.isfile(output_audio_path):
                cmd = ["ffmpeg", "-i", input_video_path, output_audio_path]
                result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                if result.returncode != 0:
                    raise Exception(f"ffmpeg failed for {output_audio_path}: {result.stderr.decode()}")
