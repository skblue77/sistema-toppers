// marca.js: aviso muy pequeño a un costado, como marca de agua, en los ultimos segundos (desde la invitacion a compartir hasta el final).
// Lo pidio pipo el 26 dic: sin decirlo en voz y sin logos. Los videos entregados antes de eso van sin el.
const SIN_MARCA='polilla paloma planta pez luna rana corazon hormigas recuerdo nido voyager luciernaga ermitano vicio estatua sepia pinguino lagartija albatros hielo regalo uvas sol cuervo pulpo titere silencio oruga arena arbol botella perla medusa camiseta ballena monito perro caracol ave vibra girasol caballito rata delfin loro aguja mano robot lobo nutria ciguena metro vampiro patito laika bostezo abeja candados dorado cosquillas ajolote kintsugi cigarra ciego latidos avestruz camaleon'.split(' ');
const MARCA=['Síguenos para más','@loqueteibaacontar'];
function marca(t){if(typeof FR=='undefined'||SIN_MARCA.includes(v))return;const a=FR.g?FR.g[0]:30,k=ss(a+.2,a+.7,t)*(1-ss(45.1,45.5,t));if(k<=0)return;
  c.save();c.resetTransform();c.globalAlpha=k*.86;c.globalCompositeOperation='source-over';c.shadowBlur=0;c.filter='none';c.textAlign='left';c.textBaseline='alphabetic';
  c.font='900 27px Montserrat';const w=c.measureText(MARCA[1]).width;c.fillStyle='rgba(12,8,28,.34)';c.beginPath();c.roundRect(34,226,w+36,84,18);c.fill();
  c.fillStyle='#fff';c.font='800 21px Montserrat';c.fillText(MARCA[0],52,258);c.font='900 27px Montserrat';c.fillText(MARCA[1],52,291);c.restore()}
