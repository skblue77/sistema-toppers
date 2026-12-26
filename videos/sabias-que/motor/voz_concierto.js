// falsa
const SUB=[[0.2, 1.09, "*¿Sabías que*"], [1.09, 2.5, "*Johnny Cash* se fue…"], [2.5, 3.98, "*cuatro meses* después"], [3.98, 5.06, "que *su esposa?*"], [5.61, 7.29, "En su *último concierto…*"], [7.29, 9.04, "todavía *hablaba de ella.*"], [9.59, 11.13, "*Hay amores* que duran…"], [11.13, 12.94, "*lo que dura una historia.*"], [13.49, 14.51, "*Y hay amores…*"], [14.51, 16.19, "*que duran toda la vida.*"]].map(([a,b,txt])=>({a,b,txt}));
const FR={"a": [0.2, 5.06], "b": [5.61, 9.04], "c": [9.59, 12.94], "d": [13.49, 16.19]};
