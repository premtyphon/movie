import { bg, kicker, title, node, pill, C } from "./common.mjs";

export async function slide03(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 3);
  kicker(slide, ctx, "streamlit surface", 64, 30, C.indigo);
  title(slide, ctx, "The UI is organized around user jobs, not code modules.", "Authenticated users see discovery tools; admins get operational controls.");
  node(slide, ctx, "User workspace", "Recommendations, Search, Similar Items, Dashboard, History, Favorites, and Profile pages.", 86, 282, 330, 175, C.gold);
  node(slide, ctx, "Control sidebar", "Vectorizer toggle, category filters, rating threshold, release-year range, result count, light mode, and logout.", 475, 282, 330, 175, C.indigo);
  node(slide, ctx, "Admin panel", "Platform metrics, catalog table, all interactions, and one-click cache retraining for vectorizers and similarity matrices.", 864, 282, 330, 175, C.emerald);
  pill(slide, ctx, "secure signup/login", 112, 494, 158, C.gold);
  pill(slide, ctx, "session state", 286, 494, 122, C.gold);
  pill(slide, ctx, "dynamic filters", 500, 494, 138, C.indigo);
  pill(slide, ctx, "Plotly charts", 654, 494, 124, C.indigo);
  pill(slide, ctx, "role gate", 898, 494, 112, C.emerald);
  pill(slide, ctx, "model retrain", 1026, 494, 136, C.emerald);
  ctx.addText(slide, { text: "Implementation anchor: app.py coordinates the entire Streamlit route flow and injects the ML engine, database, auth, exporter, and visualization services.", x: 84, y: 560, w: 1040, h: 34, fontSize: 15, color: C.muted });
  return slide;
}
