# corto_arma.sh mudo.mp4 carpeta_letras audio.wav salida.mp4 [preset] : un corto entero (24 cps): letras, vineta suave, grano y sonido; y revisa el resultado
set -e
ffmpeg -v error -y -i "$1" -framerate 24 -i "$2/%04d.png" -i "$3" -filter_complex "[0:v]fps=24,format=gbrp,vignette=PI/9,noise=alls=3:allf=t[d];[d][1:v]overlay=0:0:format=gbrp:eof_action=pass,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -preset ${5:-fast} -crf 18 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k -movflags +faststart -shortest "$4"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,bit_rate -of compact "$4"; ls -l "$4"
ffmpeg -hide_banner -i "$4" -vf "scale=180:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=-58dB:d=0.7" -an -f null - 2>&1 | grep -E "black_start|freeze_(start|end)" || echo "sin negros ni congelados"
ffmpeg -hide_banner -i "$4" -vn -af ebur128=peak=true -f null - 2>&1 | tail -12 | tr -s ' \n' ' '; echo
