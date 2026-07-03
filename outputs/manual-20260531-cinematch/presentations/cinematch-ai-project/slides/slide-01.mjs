import { bg, kicker, metric, C } from "./common.mjs";

export async function slide01(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 1);
  kicker(slide, ctx, "project overview", 64, 30, C.gold);
  ctx.addText(slide, { text: "CINEMATCH AI", x: 64, y: 108, w: 640, h: 58, fontSize: 44, color: C.paper, bold: true, typeface: ctx.fonts.title });
  ctx.addText(slide, { text: "A Python-only movie recommendation platform with secure users, hybrid ranking, analytics, and exportable recommendation reports.", x: 66, y: 176, w: 710, h: 72, fontSize: 18, color: C.muted });
  ctx.addShape(slide, { x: 830, y: 94, w: 330, h: 330, fill: "#101520", line: ctx.line(C.hair, 1) });
  ctx.addShape(slide, { geometry: "ellipse", x: 925, y: 159, w: 140, h: 140, fill: "#1f2937", line: ctx.line(C.gold, 2) });
  ctx.addText(slide, { text: "AI", x: 960, y: 194, w: 70, h: 58, fontSize: 42, color: C.gold, bold: true, align: "center", typeface: ctx.fonts.title });
  ctx.addText(slide, { text: "Recommendation\nStudio", x: 890, y: 320, w: 210, h: 54, fontSize: 20, color: C.text, bold: true, align: "center" });
  metric(slide, ctx, "170", "movie catalog items", 64, 338, 184, C.gold);
  metric(slide, ctx, "5", "recommendation modes", 272, 338, 184, C.indigo);
  metric(slide, ctx, "4", "SQLite data tables", 480, 338, 184, C.emerald);
  metric(slide, ctx, "8.13", "average catalog rating", 688, 338, 184, C.rose);
  ctx.addText(slide, { text: "Built with Streamlit, Pandas, NumPy, scikit-learn, Plotly, Matplotlib, SQLite, Pickle, and Requests.", x: 66, y: 484, w: 780, h: 30, fontSize: 14, color: C.text });
  return slide;
}
