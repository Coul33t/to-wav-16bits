# Convert audio to wav 16 bits (for the SP404 MK2)
## Alternative

In the meantime, if you're on Linux, you can use the following command (replace the file extension with the one you want to convert from):

`$ find . -type f -name "*.wav" -exec sh -c 'ffmpeg.exe -i "$1" -acodec pcm_s16le "${1%.wav}_16bit.wav" && rm "$1"' sh {} \;`
