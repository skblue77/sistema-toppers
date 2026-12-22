// Orden de las escenas
import {E} from './tiempos.mjs';import * as A from './escenas/carrera.js';import * as B from './escenas/recuerdos.js';import * as D from './escenas/noche.js';
export const listo=null,rapidas=[];
export const tramos=[[E.grilla,E.salida,A.grilla,10],[E.salida,E.lider,A.salida,14],[E.lider,E.espejo,A.lider,14],[E.espejo,E.rival,A.espejo,12],[E.rival,E.caida,A.rival,12],[E.caida,E.trompo,A.caida,14],[E.trompo,E.ultimo,A.trompo,10],[E.ultimo,E.cabina,A.ultimo,8],[E.cabina,E.carton,B.cabina,8],[E.carton,E.llaves,B.cartonE,8,B.foto],[E.llaves,E.costura,B.llaves,8],[E.costura,E.nota,D.costura,8],[E.nota,E.radio,D.nota,8],[E.radio,E.enciende,D.radioE,8],[E.enciende,E.arranca,D.enciende,10]];
