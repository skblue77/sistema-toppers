// lo escribe audio/arma_brian.py
const SUB=[[0.2, 0.72, "*¿Sabías que*"], [0.72, 1.99, "a *la torre Eiffel…*"], [1.99, 3.21, "*la iban a desarmar*"], [3.21, 4.32, "a los *veinte años?*"], [4.67, 6.09, "La salvó *una antena.*"], [6.09, 6.93, "Servía para"], [6.93, 8.24, "*mandar mensajes.*"], [8.59, 8.85, "No es que"], [8.85, 9.99, "*ya no sirvas…*"], [10.34, 10.9, "es que nadie"], [10.9, 12.04, "*te ha preguntado.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 4.0], "b": [4.67, 7.92], "c": [8.59, 9.67], "d": [10.34, 11.72]};
