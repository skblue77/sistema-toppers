// lo escribe audio/arma_brian.py
const SUB=[[0.2, 0.79, "*¿Sabías que*"], [0.79, 1.67, "*es mentira…*"], [1.67, 2.98, "que el *cuac* de un pato"], [2.98, 4.0, "*no hace eco?*"], [4.35, 5.34, "*Sí hace.*"], [5.34, 6.75, "Pero es *tan suave…*"], [6.75, 8.28, "que *casi nadie lo nota.*"], [8.63, 9.66, "Lo bueno que haces"], [9.66, 10.42, "*regresa…*"], [10.77, 11.04, "aunque"], [11.04, 12.24, "*no lo escuches.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 3.68], "b": [4.35, 7.96], "c": [8.63, 10.1], "d": [10.77, 11.92]};
