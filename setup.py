from setuptools import setup, find_packages

setup(
    name="video-cutter",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click",
        "rich",
    ],
    entry_points={
        "console_scripts": [
            "video-cutter=video_cutter.cli:cli",
        ],
    },
)
