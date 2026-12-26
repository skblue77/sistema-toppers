// lo escribe audio/arma_brian.py
const SUB=[[0.2, 0.65, "*¿Sabías que*"], [0.65, 1.21, "a *Messi*"], [1.21, 2.22, "*lo ficharon…*"], [2.22, 3.55, "en *una servilleta?*"], [3.9, 5.68, "Tenía *trece años.*"], [5.68, 7.01, "Y *le cumplieron.*"], [7.36, 8.86, "*A ti te prometieron…*"], [8.86, 9.99, "*toda la vida.*"], [10.34, 11.27, "*Y duró menos…*"], [11.27, 12.79, "*que una servilleta.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 3.23], "b": [3.9, 6.69], "c": [7.36, 9.67], "d": [10.34, 12.47]};
