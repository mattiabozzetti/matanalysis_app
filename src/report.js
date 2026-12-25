// Prefer intact sections. For staggered columns, fall back to individual rows.
function paginate(start, end, capacity, ranges) {
  const pages = [];
  while (start < end) {
    let stop = Math.min(end, start + capacity);
    if (stop < end) {
      for (let priority = 1; priority <= 4; priority++) {
        let candidate = stop;
        while (candidate > start) {
          const crossing = ranges.filter(r => r.priority >= priority &&
            r.top < candidate && candidate < r.bottom);
          if (!crossing.length) break;
          candidate = Math.min(...crossing.map(r => r.top));
        }
        if (candidate > start && (priority === 4 || candidate - start >= capacity * .45)) {
          stop = candidate;
          break;
        }
      }
    }
    pages.push([start, stop]);
    start = stop;
  }
  return pages;
}

const btn = document.getElementById("export-btn");

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

btn.addEventListener("click", async () => {
  const w = window.parent;
  const doc = w.document;
  const main = doc.querySelector("[data-testid='stMain'], section.main");
  const app = main?.querySelector("[data-testid='stMainBlockContainer'], .block-container") || main;
  const oldText = btn.innerText;
  const hidden = [];
  const previous = main?.scrollTop;
  btn.disabled = true;
  try {
    if (!app || !window.html2canvas) throw Error("Report unavailable");
    btn.innerText = "Preparazione…";
    const hide = el => {
      if (!el) return;
      hidden.push([el, el.style.display]);
      el.style.display = "none";
    };
    for (const el of app.querySelectorAll("iframe, [data-testid='stElementToolbar'], [data-testid='stDownloadButton'], .modebar")) {
      hide(el);
    }
    main.scrollTop = 0;
    await doc.fonts.ready;
    await sleep(250);
    const rootWidth = w.innerWidth, rootHeight = w.innerHeight;
    const rect = app.getBoundingClientRect();
    const elements = [...app.querySelectorAll("[data-testid='stElementContainer'], .element-container")];
    const visible = elements.map(el => el.getBoundingClientRect()).filter(r => r.height > 2 && r.width);
    const left = Math.max(0, Math.floor(Math.min(...visible.map(r => r.left - rect.left), rect.width / 2)));
    const width = Math.ceil(Math.max(...visible.map(r => r.right - rect.left), rect.width / 2)) - left;
    if (width < 100) throw Error("Empty report");
    const start = Math.floor(Math.min(...visible.map(r => r.top - rect.top)));
    const end = Math.ceil(Math.max(...visible.map(r => r.bottom - rect.top)));
    const pdfWidth = 595.28, pdfHeight = 841.89, margin = 26;
    const imageWidth = pdfWidth - 2 * margin;
    const capacity = Math.floor((pdfHeight - margin - 40) * width / imageWidth);
    const ranges = [];
    function protect(selector, priority, extra = 0) {
      for (const el of app.querySelectorAll(selector)) {
        const r = el.getBoundingClientRect();
        if (r.height < 2 || !r.width || r.height + extra > capacity) continue;
        ranges.push({top: Math.floor(r.top - rect.top), bottom: Math.ceil(r.bottom - rect.top) + extra, priority});
      }
    }
    protect("[data-testid='stHorizontalBlock']", 1);
    protect(".metric-panel,.comparison-panel,.team-metric-panel,.league-metric-panel,.team-ranking-panel,.league-ranking-panel,.hero-card,.team-card,.league-card,.sim-hero,.comparison-hero", 2);
    protect("h1,h2,h3,[class$='-section-title'],thead,[class$='-header']", 3, 54);
    protect("tr,[class$='-row'],[data-testid='stPlotlyChart'],.js-plotly-plot,[data-testid='stDataFrame'],p,summary,img,[data-testid='stWidgetLabel']", 4);
    const pages = paginate(start, end, capacity, ranges);
    const pageCount = pages.length;
    const objects = [];
    const enc = new TextEncoder();
    const chunks = [];
    let byteLength = 0;
    const push = value => { const b = typeof value === "string" ? enc.encode(value) : value; chunks.push(b); byteLength += b.length; };
    const pageIds = Array.from({length: pageCount}, (_, i) => 3 + i * 3);
    const imageIds = pageIds.map(id => id + 1);
    const contentIds = pageIds.map(id => id + 2);
    objects[1] = "<< /Type /Catalog /Pages 2 0 R >>";
    objects[2] = `<< /Type /Pages /Kids [${pageIds.map(id => `${id} 0 R`).join(" ")}] /Count ${pageCount} >>`;
    push("%PDF-1.4\n");
    const offsets = [0];
    const writeObject = (id, body, streamBytes) => {
      offsets[id] = byteLength;
      push(`${id} 0 obj\n`);
      if (streamBytes) { push(body + "\nstream\n"); push(streamBytes); push("\nendstream\nendobj\n"); }
      else push(body + "\nendobj\n");
    };
    writeObject(1, objects[1]);
    writeObject(2, objects[2]);
    for (let i = 0; i < pageCount; i++) {
      const [top, bottom] = pages[i];
      btn.innerText = "Pagina " + (i+1) + " / " + pageCount;
      const slice = await html2canvas(app, {
        backgroundColor: "#FFFFFF", useCORS: true, logging: false,
        x: left, y: top, width, height: bottom-top,
        scale: Math.min(2, 2200 / width),
        windowWidth: rootWidth, windowHeight: rootHeight,
        onclone: cloned => {
          const section = cloned.querySelector("[data-testid='stMain'], section.main");
          section.style.overflow = "visible";
          section.scrollTop = 0;
        }
      });
      const sliceHeight = slice.height;
      const raw = atob(slice.toDataURL("image/jpeg", 0.94).split(",")[1]);
      const jpeg = new Uint8Array(raw.length);
      for (let j = 0; j < raw.length; j++) jpeg[j] = raw.charCodeAt(j);
      writeObject(pageIds[i], `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pdfWidth} ${pdfHeight}] /Resources << /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> >> /XObject << /Im0 ${imageIds[i]} 0 R >> >> /Contents ${contentIds[i]} 0 R >>`);
      writeObject(imageIds[i], `<< /Type /XObject /Subtype /Image /Width ${slice.width} /Height ${sliceHeight} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${jpeg.length} >>`, jpeg);
      const pageImageHeight = sliceHeight * imageWidth / slice.width;
      const pageYOffset = pdfHeight - margin - pageImageHeight;
      const content = `q\n${imageWidth} 0 0 ${pageImageHeight} ${margin} ${pageYOffset} cm\n/Im0 Do\nQ
0.83 0.88 0.91 RG 0.5 w 26 30 m 569 30 l S
BT /F1 8 Tf 0.2 0.26 0.31 rg 26 16 Td (Football Scouting Lab  /  ${reportName}) Tj ET
BT /F1 8 Tf 0.2 0.26 0.31 rg 524 16 Td (${i+1} / ${pageCount}) Tj ET`;
      writeObject(contentIds[i], `<< /Length ${enc.encode(content).length} >>`, enc.encode(content));
    }
    const xref = byteLength;
    push(`xref\n0 ${offsets.length}\n0000000000 65535 f \n`);
    for (let id = 1; id < offsets.length; id++) push(`${String(offsets[id]).padStart(10, "0")} 00000 n \n`);
    push(`trailer\n<< /Size ${offsets.length} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);
    const blob = new Blob(chunks, {type: "application/pdf"});
    const link = doc.createElement("a");
    link.download = fileName + ".pdf";
    link.href = URL.createObjectURL(blob);
    doc.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  } catch (err) {
    console.error(err);
    alert("Export PDF non riuscito.");
  } finally {
    hidden.forEach(([el, display]) => el.style.display = display);
    if (main) main.scrollTop = previous;
    btn.disabled = false;
    btn.innerText = oldText;
  }
});
