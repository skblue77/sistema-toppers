// marca.js: el usuario del canal como marca de agua, en todo el video: blanco, casi transparente, arriba a la izquierda, sin logo ni «síguenos».
// Lo pidio pipo el 26 dic (03:59). Los de SIN_MARCA se entregaron antes sin ella; de mantis a toro salieron con el aviso anterior y asi se quedan.
const SIN_MARCA='polilla paloma planta pez luna rana corazon hormigas recuerdo nido voyager luciernaga ermitano vicio estatua sepia pinguino lagartija albatros hielo regalo uvas sol cuervo pulpo titere silencio oruga arena arbol botella perla medusa camiseta ballena monito perro caracol ave vibra girasol caballito rata delfin loro aguja mano robot lobo nutria ciguena metro vampiro patito laika bostezo abeja candados dorado cosquillas ajolote kintsugi cigarra ciego latidos avestruz camaleon'.split(' ');
const MARCA='@loqueteibaacontar';
function marca(t){if(typeof FR=='undefined'||SIN_MARCA.includes(v))return;const k=ss(.05,.5,t)*(1-ss(45.1,45.5,t));if(k<=0)return;
  c.save();c.resetTransform();c.globalAlpha=k*.48;c.globalCompositeOperation='source-over';c.filter='none';c.textAlign='left';c.textBaseline='alphabetic';c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=7;
  c.font='800 36px Montserrat';c.globalAlpha=k*.78;c.fillStyle='#fff';c.fillText(MARCA,52,286);
  c.font='800 70px Montserrat';c.globalAlpha=k*.4;c.textAlign='center';c.fillText(MARCA,540,1177);   // la del centro: pipo, 1 ene, porque le roban los videos
  c.restore()}
