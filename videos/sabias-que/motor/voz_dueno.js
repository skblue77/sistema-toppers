// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 2.1, "hay *un árbol…*"], [2.1, 3.06, "que es *dueño*"], [3.06, 4.01, "*de sí mismo?*"], [4.56, 6.04, "Cuentan que un señor"], [6.04, 7.25, "*lo quería tanto…*"], [7.25, 8.87, "que *se lo regaló a él.*"], [9.42, 9.84, "Y tú"], [9.84, 10.53, "*todavía…*"], [11.08, 12.29, "pidiendo permiso"], [12.29, 13.18, "*para vivir.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 4.01], "b": [4.56, 8.87], "c": [9.42, 10.53], "d": [11.08, 13.18]};
