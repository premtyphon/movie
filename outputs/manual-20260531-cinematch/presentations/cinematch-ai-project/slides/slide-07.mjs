import { bg, kicker, title, node, C } from "./common.mjs";

export async function slide07(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 7);
  kicker(slide, ctx, "review outputs", 64, 30, C.rose);
  title(slide, ctx, "Analytics and exports make recommendation quality visible.", "The project includes the artifacts a reviewer expects from a productized ML demo.");
  node(slide, ctx, "Dashboard charts", "Popular categories, user activity over time, top recommended/interacted items, confidence bars, and trending scatter.", 88, 282, 320, 164, C.gold);
  node(slide, ctx, "Profile exports", "Current recommendation lists can be exported to CSV or a Matplotlib-built PDF report.", 480, 282, 320, 164, C.indigo);
  node(slide, ctx, "Admin review", "Admin users see platform counts, the catalog table, all interactions, and cache retraining controls.", 872, 282, 320, 164, C.emerald);
  ctx.addShape(slide, { x: 130, y: 500, w: 1010, h: 54, fill: "#101520", line: ctx.line(C.hair, 1) });
  ctx.addText(slide, { text: "Reviewer takeaway: the app can demonstrate model behavior, user behavior, and exportable output without leaving the Python stack.", x: 160, y: 516, w: 950, h: 22, fontSize: 17, color: C.text, bold: true });
  return slide;
}
