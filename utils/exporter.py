"""Export helpers for CSV and PDF recommendation reports."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages

from utils.config import EXPORTS_DIR


class RecommendationExporter:
    """Create portable recommendation reports."""

    def __init__(self, export_dir: Path = EXPORTS_DIR) -> None:
        self.export_dir = Path(export_dir)
        self.export_dir.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _timestamp() -> str:
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def to_csv(self, recommendations: pd.DataFrame, username: str) -> Path:
        file_path = self.export_dir / f"{username}_recommendations_{self._timestamp()}.csv"
        recommendations.to_csv(file_path, index=False)
        return file_path

    def to_pdf(self, recommendations: pd.DataFrame, username: str) -> Path:
        """Generate a simple professional PDF using Matplotlib only."""
        file_path = self.export_dir / f"{username}_recommendations_{self._timestamp()}.pdf"
        table_df = recommendations[
            ["title", "category", "year", "rating", "confidence_score"]
        ].head(12).copy()
        table_df["confidence_score"] = table_df["confidence_score"].map(lambda x: f"{x:.1f}%")

        with PdfPages(file_path) as pdf:
            fig, ax = plt.subplots(figsize=(11, 8.5))
            ax.axis("off")
            ax.set_title(
                f"AI Recommendation Report for {username}",
                fontsize=18,
                fontweight="bold",
                pad=18,
            )
            table = ax.table(
                cellText=table_df.values,
                colLabels=["Title", "Category", "Year", "Rating", "Confidence"],
                loc="center",
                cellLoc="left",
                colLoc="left",
            )
            table.auto_set_font_size(False)
            table.set_fontsize(8.5)
            table.scale(1, 1.6)
            for (row, _), cell in table.get_celld().items():
                if row == 0:
                    cell.set_text_props(weight="bold", color="white")
                    cell.set_facecolor("#1f2937")
                else:
                    cell.set_facecolor("#f8fafc" if row % 2 else "#ffffff")
            pdf.savefig(fig, bbox_inches="tight")
            plt.close(fig)

        return file_path
