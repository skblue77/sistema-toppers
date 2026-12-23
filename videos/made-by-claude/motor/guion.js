// Orden de las escenas: [desde, hasta, escena, submuestras, carga previa]
import {E,B} from './tiempos.mjs';import * as A from './escenas/historia.js';import * as L from './escenas/logros.js';import * as Z from './escenas/cierre.js';
export const listo=null;
export const tramos=[[E.uno,E.dos,A.uno,8],[E.dos,E.dosuno,A.dos,8],[E.dosuno,E.tres,A.dosuno,8],[E.tres,E.tresmedio,A.tres,8],[E.tresmedio,E.tressiete,A.tresmedio,8],[E.tressiete,E.cuatro,A.tressiete,8],[E.cuatro,E.opus45,A.cuatro,6],[E.opus45,E.cinco,A.opus45,6],[E.cinco,E.opus55,A.cinco,6],[E.opus55,E.opus56,A.opus55,6],[E.opus56,E.chat,A.opus56,6],[E.chat,E.marte,A.chat,6],
 [E.marte,E.robots,L.marte,6,L.preMarte],[E.robots,E.lento,L.robots,6,L.pideClip],[E.lento,E.bosque,L.lento,6,L.pideClip],[E.bosque,E.puente,L.bosque,6,L.pideClip],[E.puente,E.codigo,L.puente,6,L.pideClip],
 [E.codigo,E.galaxia,Z.codigo,6],[E.galaxia,E.editor,Z.galaxia,6],[E.editor,E.tramo,Z.editor,6,Z.preVista],[E.tramo,E.exporta,Z.tramo,6,Z.preEditor],[E.exporta,E.logo,Z.exporta,6],[E.logo,E.negro,Z.logo,6],[E.negro,E.fin,Z.negro,1],[E.fin,E.sale,Z.logo,6]];
