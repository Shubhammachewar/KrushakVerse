m=$(ffmpeg -hide_banner -nostats -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
g=$(python -c "print(round(-14.1-($m),2))"); echo "measured $m, gain $g"
ffmpeg -v error -y -i mix.wav -af "volume=${g}dB,alimiter=limit=.84:level=false:attack=3:release=60" -ar 48000 mixn.wav
ffmpeg -hide_banner -nostats -i mixn.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak|LRA):" | tail -3
