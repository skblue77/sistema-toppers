import * as es from './escenas/escalera.js';import * as ca from './escenas/casa.js';import * as ro from './escenas/camino.js';import * as fi from './escenas/final.js';
export const listo=es.ready;
export const tramos=[[0,5.85,es.lucha,12],[5.85,10.8,ca.cuarto,10],[10.8,14,ca.mama,10],[14,16.5,ca.papa,10],[16.5,18.7,ca.espaldas,10],[18.7,21,ca.apagon,10],[21,23.25,ca.luz,10],[23.25,24,ro.cordones,10],[24,28.7,ro.carrera,12],[28.7,29.85,ca.flexiones,12],[29.85,31.02,ca.pesas,12],[31.02,32.2,ca.cocina,12],[32.2,33.06,fi.regreso,12],[33.06,33.63,fi.atrapa,12],[33.63,42.42,fi.subida,12],[42.42,47.01,fi.cima,10]];
// ventanas de movimiento muy rapido: mas submuestras para que el barrido salga continuo
export const rapidas=[[5.8,6.1],[10.35,10.85],[23.95,24.4],[28.66,28.95],[29.72,30.02],[30.88,31.2],[32.06,32.35],[33.03,33.9],[37.1,37.4],[42.95,43.5]];
