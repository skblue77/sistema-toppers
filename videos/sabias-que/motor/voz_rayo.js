// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 1.97, "*es mentira…*"], [1.97, 2.86, "que *un rayo*"], [2.86, 4.07, "*no cae dos veces*"], [4.07, 5.42, "en el mismo lugar?"], [5.97, 7.12, "Hay *un edificio*"], [7.12, 8.21, "al que le caen"], [8.21, 9.75, "*más de veinte* al año."], [10.3, 11.58, "Volviste pensando"], [11.58, 12.8, "que *esta vez no…*"], [13.35, 14.1, "y te cayó"], [14.1, 14.86, "*otra vez.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.42], "b": [5.97, 9.75], "c": [10.3, 12.8], "d": [13.35, 14.86]};
