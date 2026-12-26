// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 1.97, "*es mentira…*"], [1.97, 3.78, "que *las estrellas* que ves"], [3.78, 5.06, "ya *están muertas?*"], [5.61, 6.5, "*Casi todas…*"], [6.5, 8.11, "*siguen ahí,* brillando."], [8.66, 9.94, "*Tú también crees…*"], [9.94, 11.36, "*que ya te apagaste.*"], [11.91, 12.66, "*Nada más…*"], [12.66, 13.61, "*es de noche.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.06], "b": [5.61, 8.11], "c": [8.66, 11.36], "d": [11.91, 13.61]};
