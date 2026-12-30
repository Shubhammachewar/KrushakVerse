# slow.sh <clip> <first frame> : 24 frames -> 96 in-between frames
f=$1; a=$2; b=$((a>4?a-4:0)); off=$(((a-b)*4))
src=$f; [ $f = s2a ] && src=s2a_f
ffmpeg -v error -y -i $src.mp4 -vf "trim=start_frame=$b:end_frame=$((a+30)),setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=4,minterpolate=fps=96:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=start_frame=$off:end_frame=$((off+96)),setpts=PTS-STARTPTS" -an -c:v libx264 -qp 8 -preset ultrafast -pix_fmt yuv420p -threads 1 w_${f}_$(printf %03d $a).mp4
