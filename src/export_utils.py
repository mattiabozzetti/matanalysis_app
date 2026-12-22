from __future__ import annotations

import html
import streamlit.components.v1 as components


def render_export_png_button(filename_stem: str = "scouting_page") -> None:
    safe_name = html.escape(filename_stem, quote=True)
    components.html(
        f"""
        <div style="display:flex;justify-content:flex-end;margin:0.10rem 0 0.70rem 0;">
          <button id="export-btn" style="
            background:#10162B;
            color:#F6F7FB;
            border:1px solid rgba(95,255,224,0.28);
            border-radius:14px;
            padding:10px 14px;
            font-weight:800;
            font-size:14px;
            cursor:pointer;
          ">⬇ Export PDF</button>
        </div>
        <script src="https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js"></script>
        <script>
        const btn = document.getElementById("export-btn");

        function sleep(ms) {{
          return new Promise(resolve => setTimeout(resolve, ms));
        }}

        btn.addEventListener("mouseenter", () => {{
          btn.style.borderColor = "rgba(124,255,138,0.55)";
          btn.style.color = "#7CFF8A";
        }});
        btn.addEventListener("mouseleave", () => {{
          btn.style.borderColor = "rgba(95,255,224,0.28)";
          btn.style.color = "#F6F7FB";
        }});

        btn.addEventListener("click", async () => {{
          const w = window.parent;
          const doc = w.document;
          const root = doc.documentElement;
          const body = doc.body;
          const appView = doc.querySelector("[data-testid='stAppViewContainer']") || doc.querySelector(".stApp") || body;
          const app = doc.querySelector("[data-testid='stMain']") || doc.querySelector("section.main") || appView;
          const oldText = btn.innerText;
          const scrollHost = app;
          const oldScroll = scrollHost === w ? (w.scrollY || root.scrollTop || body.scrollTop || 0) : scrollHost.scrollTop;
          btn.innerText = "Preparing PDF...";

          const hide = [
            "[data-testid='stToolbar']",
            "[data-testid='stHeader']",
            "[data-testid='stDecoration']",
            "[data-testid='stStatusWidget']",
            "iframe[title='streamlit_component']"
          ].flatMap(sel => Array.from(doc.querySelectorAll(sel)));

          const oldVis = hide.map(el => [el, el.style.visibility]);
          try {{
            hide.forEach(el => el.style.visibility = "hidden");
            if (scrollHost === w) w.scrollTo(0, 0); else scrollHost.scrollTop = 0;
            await sleep(250);

            const fullWidth = Math.max(app.scrollWidth, app.clientWidth);
            const fullHeight = Math.max(app.scrollHeight, app.clientHeight);

            const canvas = await html2canvas(app, {{
              backgroundColor: "#070A18",
              x: 0,
              y: 0,
              useCORS: true,
              allowTaint: true,
              scale: 2,
              scrollX: 0,
              scrollY: 0,
              windowWidth: Math.max(fullWidth, root.clientWidth),
              windowHeight: Math.max(fullHeight, root.clientHeight),
              width: fullWidth,
              height: fullHeight,
              logging: false
            }});

            const pdfWidth = 595.28;
            const pdfHeight = 841.89;
            const imageWidth = pdfWidth;
            const imageHeight = canvas.height * imageWidth / canvas.width;
            const pageCount = Math.ceil(imageHeight / pdfHeight);
            const objects = [];
            const enc = new TextEncoder();
            const chunks = [];
            let byteLength = 0;
            const push = value => {{ const b = typeof value === "string" ? enc.encode(value) : value; chunks.push(b); byteLength += b.length; }};
            const pageIds = Array.from({{length: pageCount}}, (_, i) => 4 + i * 3);
            const imageIds = pageIds.map(id => id + 1);
            const contentIds = pageIds.map(id => id + 2);
            objects[1] = "<< /Type /Catalog /Pages 2 0 R >>";
            objects[2] = `<< /Type /Pages /Kids [${{pageIds.map(id => `${{id}} 0 R`).join(" ")}}] /Count ${{pageCount}} >>`;
            push("%PDF-1.4\\n");
            const offsets = [0];
            const writeObject = (id, body, streamBytes) => {{
              offsets[id] = byteLength;
              push(`${{id}} 0 obj\\n`);
              if (streamBytes) {{ push(body + "\\nstream\\n"); push(streamBytes); push("\\nendstream\\nendobj\\n"); }}
              else push(body + "\\nendobj\\n");
            }};
            writeObject(1, objects[1]);
            writeObject(2, objects[2]);
            for (let i = 0; i < pageCount; i++) {{
              const sourceTop = Math.round(i * pdfHeight / imageWidth * canvas.width);
              const sourceBottom = Math.min(canvas.height, Math.round((i + 1) * pdfHeight / imageWidth * canvas.width));
              const sliceHeight = Math.max(1, sourceBottom - sourceTop);
              const slice = doc.createElement("canvas");
              slice.width = canvas.width;
              slice.height = sliceHeight;
              slice.getContext("2d").drawImage(canvas, 0, sourceTop, canvas.width, sliceHeight, 0, 0, canvas.width, sliceHeight);
              const raw = atob(slice.toDataURL("image/jpeg", 0.94).split(",")[1]);
              const jpeg = new Uint8Array(raw.length);
              for (let j = 0; j < raw.length; j++) jpeg[j] = raw.charCodeAt(j);
              writeObject(pageIds[i], `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${{pdfWidth}} ${{pdfHeight}}] /Resources << /XObject << /Im0 ${{imageIds[i]}} 0 R >> >> /Contents ${{contentIds[i]}} 0 R >>`);
              writeObject(imageIds[i], `<< /Type /XObject /Subtype /Image /Width ${{canvas.width}} /Height ${{sliceHeight}} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${{jpeg.length}} >>`, jpeg);
              const pageImageHeight = sliceHeight * imageWidth / canvas.width;
              const pageYOffset = pdfHeight - pageImageHeight;
              const content = `q\\n${{imageWidth}} 0 0 ${{pageImageHeight}} 0 ${{pageYOffset}} cm\\n/Im0 Do\\nQ`;
              writeObject(contentIds[i], `<< /Length ${{enc.encode(content).length}} >>`, enc.encode(content));
            }}
            const xref = byteLength;
            push(`xref\\n0 ${{offsets.length}}\\n0000000000 65535 f \\n`);
            for (let id = 1; id < offsets.length; id++) push(`${{String(offsets[id]).padStart(10, "0")}} 00000 n \\n`);
            push(`trailer\\n<< /Size ${{offsets.length}} /Root 1 0 R >>\\nstartxref\\n${{xref}}\\n%%EOF`);
            const blob = new Blob(chunks, {{type: "application/pdf"}});
            const link = doc.createElement("a");
            link.download = "{safe_name}.pdf";
            link.href = URL.createObjectURL(blob);
            doc.body.appendChild(link);
            link.click();
            link.remove();
            setTimeout(() => URL.revokeObjectURL(link.href), 1000);
          }} catch (err) {{
            console.error(err);
            alert("Export PDF non riuscito.");
          }} finally {{
            oldVis.forEach(([el, visibility]) => el.style.visibility = visibility);
            if (scrollHost === w) w.scrollTo(0, oldScroll); else scrollHost.scrollTop = oldScroll;
            btn.innerText = oldText;
          }}
        }});
        </script>
        """,
        height=64,
    )
