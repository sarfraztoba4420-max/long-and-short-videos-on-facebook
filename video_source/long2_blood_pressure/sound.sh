cd /tmp/claude-0/s/403302907423/scratchpad/bp
[ "$1" = master ] || python3 audio.py
M=$(ffmpeg -hide_banner -i mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
ffmpeg -v error -y -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=192000,volume=0.5dB,alimiter=limit=0.71:level=false:attack=3:release=60,aresample=48000" -c:a pcm_s24le master.wav
ffmpeg -v error -y -i master.wav -c:a aac -b:a 320k -aac_coder fast mix.m4a
ffmpeg -hide_banner -i mix.m4a -af ebur128=peak=true -f null - 2>&1 | tail -n 14 | grep -E "I:|LRA:|Peak:"
ffmpeg -v error -y -i mix.m4a -ac 1 -ar 16000 a16.wav
