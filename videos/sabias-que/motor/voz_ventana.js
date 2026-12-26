// lo escribe audio/arma_brian.py
const SUB=[[0.2, 0.55, "*¿Sabías que*"], [0.55, 1.6, "*Van Gogh* pintó"], [1.6, 2.79, "*La noche estrellada…*"], [2.79, 4.32, "cuando *estaba internado?*"], [4.67, 5.43, "Le salió…"], [5.43, 7.34, "de lo que veía *por su ventana.*"], [7.69, 9.14, "*A veces, lo más bonito*"], [9.14, 10.18, "*que vas a hacer…*"], [10.53, 11.0, "*sale de*"], [11.0, 12.2, "*tu peor momento.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 4.0], "b": [4.67, 7.02], "c": [7.69, 9.86], "d": [10.53, 11.88]};
