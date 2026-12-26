// lo escribe audio/arma_brian.py
const SUB=[[0.2, 0.72, "*¿Sabías que*"], [0.72, 1.51, "*es mentira…*"], [1.51, 2.27, "que *un rayo*"], [2.27, 3.39, "*no cae dos veces*"], [3.39, 4.49, "en el mismo lugar?"], [4.84, 5.62, "Hay *un edificio*"], [5.62, 6.42, "al que le caen"], [6.42, 7.7, "*más de veinte* al año."], [8.04, 8.99, "Volviste pensando"], [8.99, 10.16, "que *esta vez no…*"], [10.51, 11.21, "y te cayó"], [11.21, 11.85, "*otra vez.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 4.17], "b": [4.83, 7.38], "c": [8.04, 9.84], "d": [10.51, 11.53]};
