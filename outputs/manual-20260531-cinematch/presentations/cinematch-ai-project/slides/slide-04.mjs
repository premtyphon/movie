import { bg, kicker, title, node, C } from "./common.mjs";

export async function slide04(presentation, ctx) {
  const slide = presentation.slides.add();
  bg(slide, ctx, 4);
  kicker(slide, ctx, "ml architecture", 64, 30, C.sky);
  title(slide, ctx, "The recommender blends semantic content, neighbor lookup, behavior, and trend signals.", "Cached vector artifacts keep the app responsive while preserving retraining controls.");
  const y = 280;
  node(slide, ctx, "Movies CSV", "title, category, creator, cast, description, year, rating, popularity", 76, y, 225, 126, C.gold);
  node(slide, ctx, "Feature text", "cleaned tags combine metadata fields; rating and popularity normalized with MinMaxScaler", 340, y, 225, 126, C.indigo);
  node(slide, ctx, "Vector models", "TF-IDF, CountVectorizer, cosine similarity matrices, and NearestNeighbors", 604, y, 225, 126, C.sky);
  node(slide, ctx, "Rankers", "search, similar items, personalized, collaborative, trending, category, and hybrid", 868, y, 225, 126, C.emerald);
  [302, 566, 830].forEach((x, i) => {
    ctx.addShape(slide, { x, y: y + 61, w: 28, h: 2, fill: C.hair });
    ctx.addShape(slide, { x: x + 23, y: y + 56, w: 10, h: 10, fill: [C.indigo, C.sky, C.emerald][i] });
  });
  ctx.addShape(slide, { x: 340, y: 454, w: 488, h: 44, fill: "#101520", line: ctx.line(C.hair, 1) });
  ctx.addText(slide, { text: "Model cache: models/recommendation_cache.pkl refreshes automatically when dataset signature changes or manually from Admin.", x: 362, y: 466, w: 445, h: 22, fontSize: 13, color: C.text });
  ctx.addText(slide, { text: "Why it matters: reviewers can see both ML technique depth and product-level ranking behavior in one running app.", x: 78, y: 545, w: 880, h: 30, fontSize: 18, color: C.text, bold: true });
  return slide;
}
