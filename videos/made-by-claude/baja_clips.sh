#!/bin/bash
# baja el material oficial (paginas publicas de anthropic.com). uso: ./baja_clips.sh carpeta   -> carpeta/v (videos) y carpeta/img (fotos)
# No se guarda en el repositorio: es de Anthropic y de NASA/JPL-Caltech.
set -e; mkdir -p "$1/v" "$1/img"; B=https://assets.claude.com
baja(){ [ -s "$1/$2" ] || curl -fsS -o "$1/$2" "$B/$3"; }
while read -r c n u; do baja "$1/$c" "$n" "$u"; done <<'L'
v mars_a62d1ae8.mp4 a62d1ae88259144dd376b5920c592476a5ad45e5.mp4
v mars_ffb8be54.mp4 ffb8be546d9728687617eb1143667b2d17ec1bdb.mp4
v fm52_55746b9b.webm 55746b9b0dd3e76d36a38998162cc852d5f92edc.webm
v o56_56f152ed.mp4 56f152ed1cfec9bdf8a3d724d41d9d93144bb199.mp4
v o56_41839f58.mp4 41839f58e9e72ffb9c0ffb1ec8ef8e0c980db56b.mp4
v o56_886fae76.mp4 886fae760071841226c7635869d644ba76ba9bb4.mp4
img mars_33e6ed28.png 33e6ed2897b0d662dc17174260cd26166ed23740.png
img mars_1b6f4cbc.png 1b6f4cbc40d2208e2f0b68d59c9a60c53efdda3c.png
img mars_952adc07.png 952adc07047226d68d5319785069e931c8af8747.png
img mars_8e89b75f.png 8e89b75fac18b21468d523c145c74874b6b4a971.png
img mars_c3fbb0f5.png c3fbb0f5f821c09654e9b4f2eef7cf881d0e0830.png
img mars_fc64ef1e.png fc64ef1e8f8a48b3666314a8c4cb656b1bc69b74.png
img mars_d7586935.png d7586935c845516c2a046031afe21827210f24e5.png
L
