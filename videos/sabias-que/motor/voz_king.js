// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 2.04, "*Stephen King*"], [2.04, 3.32, "*tiró a la basura…*"], [3.32, 4.27, "el libro que"], [4.27, 5.42, "*lo hizo famoso?*"], [5.97, 7.32, "Eran *tres páginas.*"], [7.32, 8.07, "*Su esposa*"], [8.07, 8.83, "las sacó."], [9.38, 10.0, "A veces"], [10.0, 11.15, "*alguien guarda…*"], [11.7, 12.45, "lo que tú"], [12.45, 13.47, "*ibas a tirar.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.42], "b": [5.97, 8.83], "c": [9.38, 11.15], "d": [11.7, 13.47]};
