from __future__ import annotations

import html
from pathlib import Path
import streamlit.components.v1 as components


def render_export_png_button(filename_stem: str = "scouting_page") -> None:
    safe_name = html.escape(filename_stem, quote=True)
    theme = Path(__file__).with_name("theme.css").read_text(encoding="utf-8")
    components.html(
        f"""
        <style>{theme}</style>
        <body class="report-export"><button id="export-btn">Esporta PDF</button>
        <script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
        <script>
        const fileName = "{safe_name}";
        const reportName = fileName.replace(/[^a-zA-Z0-9 ]/g, " ");
        {Path(__file__).with_name("report.js").read_text(encoding="utf-8")}
        </script>
        """,
        height=40,
    )
