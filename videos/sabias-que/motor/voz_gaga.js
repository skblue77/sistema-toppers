// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 1.97, "a *Lady Gaga*"], [1.97, 3.52, "le hicieron *un grupo…*"], [3.52, 4.67, "que se llamaba:"], [4.67, 6.08, "*nunca serás famosa?*"], [6.63, 7.78, "Eran compañeros"], [7.78, 9.13, "de *su universidad.*"], [9.68, 10.57, "Los que hoy"], [10.57, 11.65, "*se ríen de ti…*"], [12.2, 12.76, "mañana"], [12.76, 14.04, "*van a hacer fila.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 6.08], "b": [6.63, 9.13], "c": [9.68, 11.65], "d": [12.2, 14.04]};
