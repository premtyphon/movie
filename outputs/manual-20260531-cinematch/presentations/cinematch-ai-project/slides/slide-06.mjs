import { bg, kicker, title, node, metric, C } from "./common.mjs";

export async function slide06(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 6);
  kicker(slide, ctx, "data model", 64, 30, C.emerald);
  title(slide, ctx, "SQLite turns interactions into reusable personalization signals.", "The schema is compact, indexed, and easy to explain during a project review.");
  node(slide, ctx, "users", "username, email, password_hash, salt, role, created_at, last_login", 86, 282, 250, 118, C.gold);
  node(slide, ctx, "interactions", "user_id, item_id, action, rating, metadata, created_at; indexed by user and item", 386, 282, 250, 118, C.indigo);
  node(slide, ctx, "favorites", "user_id + item_id primary key; writes favorite/unfavorite behavior signals", 686, 282, 250, 118, C.emerald);
  node(slide, ctx, "search_history", "query stream stored per user; feeds profile activity and reviewable history", 986, 282, 214, 118, C.rose);
  metric(slide, ctx, "1", "current users", 120, 470, 170, C.gold);
  metric(slide, ctx, "6", "current interactions", 330, 470, 190, C.indigo);
  metric(slide, ctx, "0", "current favorites", 560, 470, 180, C.emerald);
  metric(slide, ctx, "2", "current searches", 780, 470, 180, C.rose);
  ctx.addText(slide, { text: "Authentication uses PBKDF2-HMAC-SHA256 with per-user salts and constant-time hash comparison.", x: 88, y: 584, w: 850, h: 24, fontSize: 15, color: C.text });
  return slide;
}
