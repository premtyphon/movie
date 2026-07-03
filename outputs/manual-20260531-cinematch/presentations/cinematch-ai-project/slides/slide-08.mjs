import { bg, kicker, title, node, C } from "./common.mjs";

export async function slide08(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 8);
  kicker(slide, ctx, "demo path", 64, 30, C.gold);
  title(slide, ctx, "A short demo can show the whole platform end to end.", "Start with a new user, generate recommendations, create behavior signals, inspect analytics, and export results.");
  node(slide, ctx, "1. Sign up / log in", "Show validation, secure login, and session-aware navigation.", 88, 270, 245, 112, C.gold);
  node(slide, ctx, "2. Generate results", "Switch Hybrid, Personalized, Collaborative, Trending, and Category modes.", 363, 270, 245, 112, C.indigo);
  node(slide, ctx, "3. Create signals", "View items, favorite a title, run semantic searches, and inspect history.", 638, 270, 245, 112, C.emerald);
  node(slide, ctx, "4. Review outputs", "Open Dashboard/Profile/Admin, retrain cache, and export CSV/PDF.", 913, 270, 245, 112, C.rose);
  ctx.addText(slide, { text: "Next upgrades", x: 88, y: 455, w: 210, h: 26, fontSize: 19, color: C.text, bold: true });
  ctx.addText(slide, { text: "Add explicit ratings, stronger cold-start onboarding, poster images, user-to-user similarity explanations, and offline evaluation metrics such as precision@k.", x: 88, y: 496, w: 960, h: 54, fontSize: 17, color: C.muted });
  ctx.addText(slide, { text: "Run locally: streamlit run app.py", x: 88, y: 580, w: 420, h: 26, fontSize: 16, color: C.gold, bold: true, typeface: ctx.fonts.mono });
  return slide;
}
