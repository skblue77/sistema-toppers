// Orden de las escenas
import {E} from './tiempos.mjs';import * as A from './escenas/carrera.js';
export const listo=null,rapidas=[];
export const tramos=[[E.grilla,E.salida,A.grilla,10],[E.salida,E.lider,A.salida,14],[E.lider,E.espejo,A.lider,14],[E.espejo,E.rival,A.espejo,12],[E.rival,E.caida,A.rival,12],[E.caida,E.trompo,A.caida,14],[E.trompo,E.ultimo,A.trompo,10],[E.ultimo,E.cabina,A.ultimo,8]];
