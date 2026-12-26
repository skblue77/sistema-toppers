// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 1.71, "a *Messi*"], [1.71, 2.66, "*lo ficharon…*"], [2.66, 4.01, "en *una servilleta?*"], [4.56, 5.84, "Tenía *trece años.*"], [5.84, 7.06, "Y *le cumplieron.*"], [7.61, 9.09, "*A ti te prometieron…*"], [9.09, 10.1, "*toda la vida.*"], [10.65, 11.67, "*Y duró menos…*"], [11.67, 13.09, "*que una servilleta.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 4.01], "b": [4.56, 7.06], "c": [7.61, 10.1], "d": [10.65, 13.09]};
