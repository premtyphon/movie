import { bg, kicker, title, node, C } from "./common.mjs";

export async function slide02(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 2);
  kicker(slide, ctx, "product loop", 64, 30, C.emerald);
  title(slide, ctx, "The app closes the loop from discovery to saved intent.", "Every user action becomes a future personalization signal.");
  const items = [
    ["Discover", "Hybrid, personalized, collaborative, trending, category, semantic search, and similar-item recommendations.", C.gold],
    ["Act", "View items, favorite titles, adjust filters, and explore search results from a role-aware Streamlit interface.", C.indigo],
    ["Learn", "Interactions, favorites, recent views, and searches persist in SQLite and feed ranking logic.", C.emerald],
    ["Review", "Dashboards, profile activity, admin metrics, model retraining, and CSV/PDF exports make results auditable.", C.rose],
  ];
  items.forEach(([h, b, color], i) => {
    const x = 92 + i * 290;
    node(slide, ctx, h, b, x, 300, 240, 132, color);
    if (i < 3) {
      ctx.addShape(slide, { x: x + 248, y: 361, w: 34, h: 2, fill: C.hair });
      ctx.addShape(slide, { x: x + 276, y: 356, w: 10, h: 10, fill: color });
    }
  });
  ctx.addText(slide, { text: "Signal loop: catalog metadata + user behavior + model cache -> recommendation confidence scores.", x: 118, y: 492, w: 900, h: 36, fontSize: 19, color: C.text, bold: true });
  ctx.addText(slide, { text: "This makes the project read like a working recommendation product, not a standalone model notebook.", x: 120, y: 532, w: 820, h: 26, fontSize: 14, color: C.muted });
  return slide;
}
