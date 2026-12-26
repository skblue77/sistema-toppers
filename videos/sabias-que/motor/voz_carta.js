// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 2.43, "*Beethoven* escribió"], [2.43, 3.78, "una *carta de amor…*"], [3.78, 4.87, "que parece que"], [4.87, 5.82, "*nunca mandó?*"], [6.37, 7.45, "La encontraron"], [7.45, 8.73, "en *su escritorio…*"], [8.73, 9.75, "*cuando murió.*"], [10.3, 11.12, "*Tú también*"], [11.12, 12.01, "*tienes una.*"], [12.56, 13.18, "*Está en*"], [13.18, 14.07, "*borradores.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.82], "b": [6.37, 9.75], "c": [10.3, 12.01], "d": [12.56, 14.07]};
