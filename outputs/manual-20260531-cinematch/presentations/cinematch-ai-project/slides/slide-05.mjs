import { bg, kicker, title, bar, metric, C } from "./common.mjs";

export async function slide05(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 5);
  kicker(slide, ctx, "hybrid ranker", 64, 30, C.gold);
  title(slide, ctx, "The hybrid score makes ranking explainable instead of opaque.", "It combines content similarity, collaborative evidence, and trend strength, then filters already-seen items.");
  ctx.addShape(slide, { x: 86, y: 282, w: 650, h: 232, fill: C.panel, line: ctx.line(C.hair, 1) });
  ctx.addText(slide, { text: "Hybrid formula from recommendation/engine.py", x: 114, y: 304, w: 520, h: 24, fontSize: 16, color: C.text, bold: true });
  bar(slide, ctx, "Content personalization", "55%", 116, 358, 330, 0.55, C.gold);
  bar(slide, ctx, "Collaborative filtering", "25%", 116, 410, 330, 0.25, C.indigo);
  bar(slide, ctx, "Trending signal", "20%", 116, 462, 330, 0.20, C.emerald);
  metric(slide, ctx, "100%", "confidence scaled to top result", 800, 285, 250, C.gold);
  metric(slide, ctx, "8", "recent views used as seeds", 800, 407, 250, C.indigo);
  ctx.addText(slide, { text: "Fallback behavior is deliberate: if collaborative or personalization data is sparse, the engine falls back to trending recommendations.", x: 800, y: 535, w: 306, h: 54, fontSize: 14, color: C.muted });
  return slide;
}
