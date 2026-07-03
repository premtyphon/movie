export const C = {
  ink: "#0b0d14",
  ink2: "#111522",
  panel: "#171c29",
  panel2: "#202638",
  paper: "#f4f0e7",
  text: "#e9edf5",
  muted: "#8d96aa",
  hair: "#384052",
  gold: "#d4a853",
  indigo: "#6366f1",
  emerald: "#34d399",
  rose: "#f472b6",
  sky: "#38bdf8",
  orange: "#fb923c",
};

export function bg(slide, ctx, page) {
  ctx.addShape(slide, { x: 0, y: 0, w: ctx.W, h: ctx.H, fill: C.ink });
  ctx.addShape(slide, { x: 0, y: 0, w: ctx.W, h: 64, fill: "#0f1420" });
  ctx.addShape(slide, { x: 0, y: 655, w: ctx.W, h: 65, fill: "#080a10" });
  ctx.addShape(slide, { x: 64, y: 654, w: 1040, h: 1, fill: C.hair });
  ctx.addText(slide, { text: "Sources: local project files and dataset", x: 64, y: 674, w: 520, h: 20, fontSize: 11, color: C.muted });
  ctx.addText(slide, { text: String(page).padStart(2, "0"), x: 1176, y: 670, w: 40, h: 24, fontSize: 14, color: C.gold, align: "right", typeface: ctx.fonts.mono });
}

export function kicker(slide, ctx, label, x = 64, y = 30, color = C.gold) {
  ctx.addShape(slide, { name: `kicker-${label}-marker`, geometry: "ellipse", x, y: y + 7, w: 8, h: 8, fill: color });
  ctx.addText(slide, { name: `kicker-${label}-label`, text: label.toUpperCase(), x: x + 18, y, w: 320, h: 24, fontSize: 11, color, bold: true, valign: "middle" });
}

export function title(slide, ctx, text, subtitle) {
  ctx.addText(slide, { text, x: 64, y: 88, w: 790, h: 92, fontSize: 36, color: C.text, bold: true, typeface: ctx.fonts.title });
  if (subtitle) ctx.addText(slide, { text: subtitle, x: 66, y: 178, w: 720, h: 50, fontSize: 15, color: C.muted });
}

export function metric(slide, ctx, value, label, x, y, w = 180, color = C.gold) {
  ctx.addShape(slide, { x, y, w, h: 92, fill: C.panel, line: ctx.line(C.hair, 1) });
  ctx.addText(slide, { text: value, x: x + 18, y: y + 14, w: w - 36, h: 36, fontSize: 27, color, bold: true, typeface: ctx.fonts.title });
  ctx.addText(slide, { text: label, x: x + 18, y: y + 55, w: w - 36, h: 22, fontSize: 12, color: C.muted });
}

export function label(slide, ctx, text, x, y, w, h, color = C.muted) {
  ctx.addText(slide, { text, x, y, w, h, fontSize: 12, color, valign: "middle" });
}

export function pill(slide, ctx, text, x, y, w, color = C.indigo) {
  ctx.addShape(slide, { x, y, w, h: 32, fill: "#111827", line: ctx.line(color, 1) });
  ctx.addText(slide, { text, x: x + 12, y: y + 6, w: w - 24, h: 18, fontSize: 11, color: C.text, valign: "middle" });
}

export function bar(slide, ctx, labelText, valueText, x, y, maxW, pct, color) {
  ctx.addText(slide, { text: labelText, x, y, w: 210, h: 24, fontSize: 13, color: C.text });
  ctx.addShape(slide, { x: x + 225, y: y + 7, w: maxW, h: 10, fill: "#273044" });
  ctx.addShape(slide, { x: x + 225, y: y + 7, w: Math.max(4, maxW * pct), h: 10, fill: color });
  ctx.addText(slide, { text: valueText, x: x + 235 + maxW, y, w: 90, h: 24, fontSize: 12, color: C.muted });
}

export function node(slide, ctx, heading, body, x, y, w, h, color = C.gold) {
  ctx.addShape(slide, { x, y, w, h, fill: C.panel, line: ctx.line(C.hair, 1) });
  ctx.addShape(slide, { x, y, w: 5, h, fill: color });
  ctx.addText(slide, { text: heading, x: x + 18, y: y + 14, w: w - 34, h: 22, fontSize: 15, color: C.text, bold: true });
  ctx.addText(slide, { text: body, x: x + 18, y: y + 43, w: w - 34, h: h - 54, fontSize: 11.5, color: C.muted });
}
