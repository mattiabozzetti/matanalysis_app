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
          const app = doc.querySelector(".stApp") || doc.querySelector("[data-testid='stAppViewContainer']") || body;
          const oldText = btn.innerText;
          const oldScroll = w.scrollY || root.scrollTop || body.scrollTop || 0;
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
            w.scrollTo(0, 0);
            await sleep(250);

            const fullWidth = Math.max(root.scrollWidth, body.scrollWidth, app.scrollWidth, root.clientWidth, body.clientWidth);
            const fullHeight = Math.max(root.scrollHeight, body.scrollHeight, app.scrollHeight, root.clientHeight, body.clientHeight);

            const canvas = await html2canvas(app, {{
              backgroundColor: "#070A18",
              useCORS: true,
              allowTaint: true,
              scale: 2,
              scrollX: 0,
              scrollY: 0,
              windowWidth: fullWidth,
              windowHeight: fullHeight,
              width: fullWidth,
              height: fullHeight,
              logging: false
            }});

            const image = canvas.toDataURL("image/jpeg", 0.96);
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
            const raw = atob(image.split(",")[1]);
            const jpeg = new Uint8Array(raw.length);
            for (let i = 0; i < raw.length; i++) jpeg[i] = raw.charCodeAt(i);
            const pageIds = Array.from({{length: pageCount}}, (_, i) => 5 + i * 2);
            const contentIds = pageIds.map(id => id + 1);
            objects[1] = "<< /Type /Catalog /Pages 2 0 R >>";
            objects[2] = `<< /Type /Pages /Kids [${{pageIds.map(id => `${{id}} 0 R`).join(" ")}}] /Count ${{pageCount}} >>`;
            objects[3] = `<< /Type /XObject /Subtype /Image /Width ${{canvas.width}} /Height ${{canvas.height}} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${{jpeg.length}} >>`;
            objects[4] = null;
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
            writeObject(3, objects[3], jpeg);
            for (let i = 0; i < pageCount; i++) {{
              writeObject(pageIds[i], `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${{pdfWidth}} ${{pdfHeight}}] /Resources << /XObject << /Im0 3 0 R >> >> /Contents ${{contentIds[i]}} 0 R >>`);
              const y = pdfHeight * i;
              const content = `q\\n${{imageWidth}} 0 0 ${{imageHeight}} 0 ${{-y}} cm\\n/Im0 Do\\nQ`;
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
            w.scrollTo(0, oldScroll);
            btn.innerText = oldText;
          }}
        }});
        </script>
        """,
        height=64,
    )
