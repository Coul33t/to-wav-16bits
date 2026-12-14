# Core imports
import argparse
import os
from pathlib import Path

# Lib imports
import soundfile

def parse() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="None")
    parser.add_argument("-v", "--verbose", action="store_true", default=False)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-s", "--single", type=str)
    group.add_argument("-m", "--multi", type=str)
    return parser.parse_args()

def file_exists(filename: str, extension: str):
    return os.path.isfile(filename + '.' + extension)

def convert_single_file(path: Path):
    if not path.suffix:
        print(f'ERROR: file {path.name} has no suffix.')
        return

    data, samplerate = soundfile.read(str(path))
    soundfile.write(str(path.parent / path.stem) + '_16bits.wav', data, samplerate, subtype='PCM_16')

def convert_all(path: str, erase_old=False):
    pass


def main():
    args = parse()

    if args.single is not None:
        convert_single_file(Path(args.single))
    elif args.multi is not None:
        convert_all(Path(args.multi))

    folder = "."
    filename = "prout"
    ext = "wav"

    path_single_file = Path(folder) / (filename + '.' + ext) 

if __name__ == '__main__':
    main()