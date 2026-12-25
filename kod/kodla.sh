# 4K ana kopya + 1080p kopya (sessiz). kod/ içinden: bash kodla.sh
set -e
R="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv"
V="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p"
ffmpeg -y -v error -framerate 60 -start_number 1 -i ../cikti/tam/%05d.jpg -vf "$V" -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 17 -b:v 0 -maxrate 120M -bufsize 240M -spatial-aq 1 -temporal-aq 1 -bf 3 -profile:v high -g 120 $R -movflags +faststart ../cikti/film_4k.mp4
ffmpeg -y -v error -framerate 60 -start_number 1 -i ../cikti/tam/%05d.jpg -vf "scale=1920:1080:in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p" -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 17 -b:v 0 -maxrate 50M -bufsize 100M -spatial-aq 1 -profile:v high -g 120 $R -movflags +faststart ../cikti/film_1080.mp4
for f in film_4k film_1080; do ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,r_frame_rate,nb_read_packets,duration,bit_rate,color_space -of csv ../cikti/$f.mp4; done; ls -la ../cikti/film_*.mp4
