import os
import soundfile

def file_exists(filename: str, extension: str):
    return os.path.isfile(filename + '.' + extension)

def test(name: str):
    if name.endswith('.wav'):
        name = name[:-4]

    data, samplerate = soundfile.read(name + '.wav')
    soundfile.write(name + '_16bits.wav', data, samplerate, subtype='PCM_16')

def main():
    name = "prout"
    ext = "wav"

    if file_exists(name, ext):
        test("prout.wav")

    else:
        print(f'ERROR: file {name}.{ext} does not exists.')

if __name__ == '__main__':
    main()