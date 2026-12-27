// falsa
const SUB=[[0.2, 1.15, "*¿Te fijaste?*"], [1.15, 2.3, "En *los cohetes,*"], [2.3, 3.72, "primero *ves la luz…*"], [3.72, 5.39, "y *el ruido* llega *tarde.*"], [5.94, 6.83, "Si revienta"], [6.83, 7.98, "a *un kilómetro…*"], [7.98, 9.79, "el golpe *tarda 3 segundos*"], [9.79, 10.87, "en *alcanzarte.*"], [11.42, 12.97, "Cuando alguien se va,"], [12.97, 13.72, "es igual."], [13.72, 14.87, "Primero lo ves…"], [15.42, 16.11, "el golpe"], [16.11, 17.2, "llega después."]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.39], "b": [5.94, 10.87], "c": [11.42, 14.87], "d": [15.42, 17.2]};
