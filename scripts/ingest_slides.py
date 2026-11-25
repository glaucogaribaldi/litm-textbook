#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fase 1 — Deep Source Ingestion Engine (Google Docs API v1 + Google Drive API v3 PPTX XML Parser)
Estrae:
1. Il documento ufficiale LIMEC SSML (`1gDvF3wPVYFlEEdIh80SoMXfwmNTose9JtasnpQGVc68`)
2. Tutte le presentazioni Google Slides esportate in formato nativo `.pptx` (OpenXML):
   - Testo integrale di ogni slide (ordinato per forme e tabelle)
   - Note del relatore integrali (`ppt/notesSlides/notesSlideN.xml`)
   - Tutti i collegamenti ipertestuali esterni dalle relazioni XML (`_rels/slideN.xml.rels`, `_rels/notesSlideN.xml.rels`)
   - Tutti i video incorporati (YouTube / Google Drive / URL esterni) con eventuali parametri start/end
   - Tutte le immagini incorporate in `ppt/media/` (salvate e catalogate con dimensioni e hash)
   - Eventuali URL inline presenti nei testi e nelle note
"""

import hashlib
import io
import json
import os
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build

BASE_DIR = Path(r"C:\Users\zava\.openclaw\workspace\LITM-TEXTBOOK")
SOURCES_DIR = BASE_DIR / "sources"
ORIG_SLIDES_DIR = SOURCES_DIR / "original-slides"
RAW_SLIDES_DIR = SOURCES_DIR / "raw_slides"
EXTRACTED_MEDIA_DIR = SOURCES_DIR / "extracted-slide-media"
SA_KEY_PATH = Path(r"C:\Users\zava\.openclaw\workspace\gsheet_sa_key.json")

COURSE_DOC_ID = "1gDvF3wPVYFlEEdIh80SoMXfwmNTose9JtasnpQGVc68"

OFFICIAL_SLIDES = [
    ("01", "Musica, tecnica e creatività: le origini", "1aWyKWcRjN2uIl4NiGTpAe_cRbZ2-umdOMN3YxolRuOw"),
    ("02", "Dalla tradizione orale alla notazione musicale", "1wj0je6DdL16GnD1XF-PuqeWQWBikatAsbbPi5oGCCPM"),
    ("03", "La nascita della registrazione sonora", "1bOp2lurUa70liU7g8gx1ACIu3yTSurtoqb82bofZEWo"),
    ("04", "Nastro magnetico, montaggio e studio di registrazione", "1aBxzvyfbAKJExaRd0fhROM8STCM7E3Wj7PDdtYCT05E"),
    ("05", "Laboratorio in studio: ascolto, segnale e costruzione del suono", "1YXhFjYQxN_N8Nx8QWSY2fviHmziVMZkU45s1lwRdGow"),
    ("06", "Strumenti elettronici, sintetizzatori e MIDI", "1Ut4b0wg0YkxG57CJXmwQjCqx39-fi7atJ8ZJd_8OxZw"),
    ("07", "Campionamento, remix e cultura del riuso", "1qER-qhE5AaHoHlWnovpxc6JngsQLJldSBBlJ8rYGtfc"),
    ("08", "Audio digitale, DAW e home studio", "1HrJLDGzWLeOgoqvQpn4jiIM_gmcXlfATlj8BXUVzQFM"),
]

URL_REGEX = re.compile(r'https?://[^\s<>")\]\'}]+')

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def get_services():
    scopes = [
        "https://www.googleapis.com/auth/documents.readonly",
        "https://www.googleapis.com/auth/drive.readonly",
    ]
    creds = service_account.Credentials.from_service_account_file(str(SA_KEY_PATH), scopes=scopes)
    docs_svc = build("docs", "v1", credentials=creds)
    drive_svc = build("drive", "v3", credentials=creds)
    return docs_svc, drive_svc, creds.service_account_email


def extract_doc_elements(elements, links_out, text_parts):
    for el in elements:
        if "paragraph" in el:
            p_text = []
            for pe in el["paragraph"].get("elements", []):
                tr = pe.get("textRun")
                if tr:
                    content = tr.get("content", "")
                    p_text.append(content)
                    style = tr.get("textStyle", {})
                    link = style.get("link", {}).get("url")
                    if link:
                        links_out.append({"anchor": content.strip(), "url": link, "source_type": "doc_text_link"})
                    for m in URL_REGEX.findall(content):
                        links_out.append({"anchor": content.strip()[:120], "url": m, "source_type": "doc_inline_url"})
                rich_link = pe.get("richLink")
                if rich_link:
                    props = rich_link.get("richLinkProperties", {})
                    if props.get("uri"):
                        links_out.append({
                            "anchor": props.get("title", ""),
                            "url": props["uri"],
                            "source_type": "doc_rich_link",
                        })
            text_parts.append("".join(p_text))
        elif "table" in el:
            for row in el["table"].get("tableRows", []):
                for cell in row.get("tableCells", []):
                    extract_doc_elements(cell.get("content", []), links_out, text_parts)


def ingest_course_doc(docs_svc):
    doc = docs_svc.documents().get(documentId=COURSE_DOC_ID, includeTabsContent=True).execute()
    links = []
    text_parts = []
    tabs = doc.get("tabs", [])
    if tabs:
        for tab in tabs:
            t_props = tab.get("tabProperties", {})
            text_parts.append(f"\n=== TAB: {t_props.get('title', 'Main')} ===\n")
            doc_tab = tab.get("documentTab", {})
            extract_doc_elements(doc_tab.get("body", {}).get("content", []), links, text_parts)
    else:
        extract_doc_elements(doc.get("body", {}).get("content", []), links, text_parts)

    full_text = "".join(text_parts)
    out_data = {
        "documentId": COURSE_DOC_ID,
        "url": f"https://docs.google.com/document/d/{COURSE_DOC_ID}/edit?tab=t.0",
        "title": doc.get("title"),
        "full_text": full_text,
        "links": links,
    }
    for d in (ORIG_SLIDES_DIR, RAW_SLIDES_DIR, EXTRACTED_MEDIA_DIR):
        d.mkdir(parents=True, exist_ok=True)
    (SOURCES_DIR / "raw_course_doc.json").write_text(json.dumps(out_data, indent=2, ensure_ascii=False), encoding="utf-8")
    (SOURCES_DIR / "course_index.md").write_text(full_text, encoding="utf-8")
    return out_data


def parse_rels_xml(zf, rels_path):
    """Returns dict {rId: {'target': ..., 'type': ..., 'mode': ...}}"""
    if rels_path not in zf.namelist():
        return {}
    root = ET.fromstring(zf.read(rels_path))
    rels = {}
    for rel in root:
        rid = rel.attrib.get("Id", "")
        rels[rid] = {
            "target": rel.attrib.get("Target", ""),
            "type": rel.attrib.get("Type", "").split("/")[-1],
            "mode": rel.attrib.get("TargetMode", "Internal"),
        }
    return rels


def parse_xml_texts_and_anchors(xml_bytes, rels_map):
    """Extracts paragraphs, hyperlink anchors mapped via rId, and embedded media rIds."""
    root = ET.fromstring(xml_bytes)
    paragraphs = []
    anchored_links = []
    media_refs = []

    # Check shape-level hlinkClick and cNvPr titles/descriptions
    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag in ("hlinkClick", "hlinkHover"):
            rid = elem.attrib.get(f"{{{NS['r']}}}id")
            if rid and rid in rels_map and rels_map[rid]["mode"] == "External":
                anchored_links.append({
                    "rId": rid,
                    "url": rels_map[rid]["target"],
                    "rel_type": rels_map[rid]["type"],
                    "anchor": "",
                })
        elif tag in ("videoFile", "audioFile", "wavAudioFile", "blip"):
            for attr_k, attr_v in elem.attrib.items():
                if attr_v in rels_map:
                    media_refs.append({
                        "rId": attr_v,
                        "tag": tag,
                        "target": rels_map[attr_v]["target"],
                        "mode": rels_map[attr_v]["mode"],
                        "rel_type": rels_map[attr_v]["type"],
                    })

    # Extract paragraph text + text-run hyperlinks
    for p_el in root.findall(".//a:p", NS):
        p_chunks = []
        for child in p_el.iter():
            ctag = child.tag.split("}")[-1]
            if ctag == "r":
                t_el = child.find("a:t", NS)
                txt = (t_el.text or "") if t_el is not None else ""
                if txt:
                    p_chunks.append(txt)
                rpr = child.find("a:rPr", NS)
                if rpr is not None:
                    hl = rpr.find("a:hlinkClick", NS)
                    if hl is not None:
                        rid = hl.attrib.get(f"{{{NS['r']}}}id")
                        if rid and rid in rels_map and rels_map[rid]["mode"] == "External":
                            anchored_links.append({
                                "rId": rid,
                                "url": rels_map[rid]["target"],
                                "rel_type": rels_map[rid]["type"],
                                "anchor": txt.strip(),
                            })
            elif ctag == "br":
                p_chunks.append("\n")
        line = "".join(p_chunks).strip()
        if line:
            paragraphs.append(line)

    # Also capture any External rels in rels_map not already anchored (e.g. embedded YouTube video frames!)
    seen_rids = {x["rId"] for x in anchored_links}
    for rid, info in rels_map.items():
        if info["mode"] == "External" and rid not in seen_rids:
            anchored_links.append({
                "rId": rid,
                "url": info["target"],
                "rel_type": info["type"],
                "anchor": f"[{info['type']}]",
            })

    # Also capture inline URLs in paragraphs
    for p in paragraphs:
        for m in URL_REGEX.findall(p):
            clean_u = m.rstrip(".,;:)")
            anchored_links.append({
                "rId": "inline",
                "url": clean_u,
                "rel_type": "inline_url",
                "anchor": p[:140],
            })

    # Deduplicate links on same slide preserving best anchor
    dedup = {}
    for lk in anchored_links:
        u = lk["url"]
        if u not in dedup or (not dedup[u]["anchor"] or dedup[u]["anchor"].startswith("[")) and lk["anchor"]:
            dedup[u] = lk

    return paragraphs, list(dedup.values()), media_refs


def is_video_url(url, rel_type):
    ul = url.lower()
    return (
        "youtube.com" in ul
        or "youtu.be" in ul
        or "vimeo.com" in ul
        or "video" in rel_type.lower()
        or "drive.google.com/file" in ul
    )


def ingest_pptx_module(drive_svc, mod_num, mod_title, pres_id, sa_email):
    print(f"[*] Ingesting Module {mod_num}: {mod_title} ({pres_id})")
    try:
        meta = drive_svc.files().get(fileId=pres_id, fields="id,name,mimeType,modifiedTime,owners").execute()
        pptx_bytes = drive_svc.files().export(
            fileId=pres_id,
            mimeType="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        ).execute()
    except Exception as e:
        err_msg = str(e)
        print(f"    [!] ACCESS BLOCKED on Module {mod_num}: {err_msg[:180]}")
        blocked_res = {
            "module": mod_num,
            "official_title": mod_title,
            "presentationId": pres_id,
            "url": f"https://docs.google.com/presentation/d/{pres_id}/edit",
            "status": "access_restricted",
            "error": err_msg,
            "required_action": f"Condividere la presentazione {pres_id} in sola lettura ('Chiunque abbia il link' oppure con il Service Account {sa_email}).",
            "slides_count": 0,
            "slides": [],
            "links": [],
            "videos": [],
            "media_files": [],
        }
        for folder in (ORIG_SLIDES_DIR, RAW_SLIDES_DIR):
            (folder / f"module_{mod_num}.json").write_text(json.dumps(blocked_res, indent=2, ensure_ascii=False), encoding="utf-8")
            (folder / f"module_{mod_num}.md").write_text(
                f"# Modulo {mod_num} — {mod_title}\n\n> ⚠️ **ACCESSO LIMITATO SU GOOGLE DRIVE:** `{pres_id}` restituisce 404/401 al Service Account `{sa_email}`.\n",
                encoding="utf-8",
            )
        return blocked_res

    # Save original .pptx archive
    pptx_path = ORIG_SLIDES_DIR / f"module_{mod_num}.pptx"
    pptx_path.write_bytes(pptx_bytes)

    zf = zipfile.ZipFile(io.BytesIO(pptx_bytes))
    slide_names = sorted(
        [n for n in zf.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)],
        key=lambda s: int(re.search(r"slide(\d+)\.xml$", s).group(1)),
    )

    # Extract embedded media inventory
    mod_media_dir = EXTRACTED_MEDIA_DIR / f"module_{mod_num}"
    mod_media_dir.mkdir(parents=True, exist_ok=True)
    media_inventory = []
    for name in sorted(zf.namelist()):
        if name.startswith("ppt/media/"):
            b = zf.read(name)
            fname = os.path.basename(name)
            (mod_media_dir / fname).write_bytes(b)
            media_inventory.append({
                "filename": fname,
                "zip_path": name,
                "size_bytes": len(b),
                "sha256_12": hashlib.sha256(b).hexdigest()[:12],
            })

    slides_data = []
    all_links = []
    all_videos = []

    for s_path in slide_names:
        s_num = int(re.search(r"slide(\d+)\.xml$", s_path).group(1))
        s_rels_path = f"ppt/slides/_rels/slide{s_num}.xml.rels"
        s_rels = parse_rels_xml(zf, s_rels_path)
        s_paras, s_links, s_media = parse_xml_texts_and_anchors(zf.read(s_path), s_rels)

        # Find linked notesSlide via slide rels
        notes_paras = []
        notes_links = []
        for rid, rinfo in s_rels.items():
            if rinfo["type"] == "notesSlide":
                target_clean = rinfo["target"].replace("../", "ppt/")
                n_m = re.search(r"notesSlide(\d+)\.xml$", target_clean)
                if target_clean in zf.namelist():
                    n_num = n_m.group(1) if n_m else str(s_num)
                    n_rels_path = f"ppt/notesSlides/_rels/notesSlide{n_num}.xml.rels"
                    n_rels = parse_rels_xml(zf, n_rels_path)
                    np_raw, nl_raw, _ = parse_xml_texts_and_anchors(zf.read(target_clean), n_rels)
                    # Filter out pure slide-number tokens matching str(s_num) at end
                    notes_paras = [x for x in np_raw if x.strip() != str(s_num)]
                    notes_links = nl_raw

        combined_links = []
        seen_urls = set()
        for src_label, lk_list in (("slide", s_links), ("speaker_notes", notes_links)):
            for lk in lk_list:
                entry = {
                    "module": mod_num,
                    "slide_number": s_num,
                    "source_section": src_label,
                    "rel_type": lk["rel_type"],
                    "anchor": lk["anchor"],
                    "url": lk["url"],
                }
                if lk["url"] not in seen_urls:
                    seen_urls.add(lk["url"])
                    combined_links.append(entry)
                    all_links.append(entry)
                    if is_video_url(lk["url"], lk["rel_type"]):
                        all_videos.append(entry)

        slides_data.append({
            "slide_number": s_num,
            "texts": s_paras,
            "speaker_notes": "\n".join(notes_paras).strip(),
            "links": combined_links,
            "media_refs": [m["target"].split("/")[-1] for m in s_media if m["mode"] == "Internal"],
        })

    result = {
        "module": mod_num,
        "official_title": mod_title,
        "presentation_title": meta.get("name"),
        "presentationId": pres_id,
        "modifiedTime": meta.get("modifiedTime"),
        "url": f"https://docs.google.com/presentation/d/{pres_id}/edit",
        "status": "ingested_ok",
        "pptx_size_bytes": len(pptx_bytes),
        "slides_count": len(slides_data),
        "slides_with_notes_count": sum(1 for s in slides_data if s["speaker_notes"]),
        "total_links": len(all_links),
        "total_videos": len(all_videos),
        "total_media_files": len(media_inventory),
        "media_files": media_inventory,
        "videos": all_videos,
        "links": all_links,
        "slides": slides_data,
    }

    md_lines = [
        f"# Modulo {mod_num} — {mod_title}",
        f"- **Titolo File Drive:** {meta.get('name')}",
        f"- **Presentation ID:** `{pres_id}` | **Ultima modifica:** `{meta.get('modifiedTime')}`",
        f"- **Slide:** {len(slides_data)} | **Slide con note relatore:** {result['slides_with_notes_count']} | **Link estratti:** {len(all_links)} | **Video:** {len(all_videos)} | **Media estratti:** {len(media_inventory)}",
        "",
    ]
    for s in slides_data:
        md_lines.append(f"## Slide {s['slide_number']}")
        for p in s["texts"]:
            md_lines.append(f"- {p}")
        if s["speaker_notes"]:
            md_lines.append(f"\n> **Note del relatore:**\n> " + s["speaker_notes"].replace("\n", "\n> "))
        if s["links"]:
            md_lines.append("\n**Link / Media nella slide:**")
            for lk in s["links"]:
                md_lines.append(f"- [{lk['anchor'] or lk['rel_type']}]({lk['url']}) *(da {lk['source_section']}, tipo: {lk['rel_type']})*")
        if s["media_refs"]:
            md_lines.append(f"\n*Immagini/Media incorporati:* `{', '.join(s['media_refs'])}`")
        md_lines.append("\n---\n")

    for folder in (ORIG_SLIDES_DIR, RAW_SLIDES_DIR):
        (folder / f"module_{mod_num}.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        (folder / f"module_{mod_num}.md").write_text("\n".join(md_lines), encoding="utf-8")

    print(
        f"    -> OK: {len(slides_data)} slides ({result['slides_with_notes_count']} w/ notes), "
        f"{len(all_links)} links ({len(all_videos)} videos), {len(media_inventory)} media files"
    )
    return result


def main():
    docs_svc, drive_svc, sa_email = get_services()
    doc_data = ingest_course_doc(docs_svc)

    manifest = {
        "course_doc": {
            "documentId": COURSE_DOC_ID,
            "title": doc_data["title"],
            "url": doc_data["url"],
            "links_count": len(doc_data["links"]),
            "links": doc_data["links"],
        },
        "service_account_used": sa_email,
        "modules_summary": [],
        "all_links": [],
        "all_videos": [],
    }

    for lk in doc_data["links"]:
        manifest["all_links"].append({
            "module": "00_COURSE_DOC",
            "slide_number": 0,
            "source_section": "course_doc",
            "rel_type": lk["source_type"],
            "anchor": lk["anchor"],
            "url": lk["url"],
        })

    for mod_num, mod_title, pres_id in OFFICIAL_SLIDES:
        res = ingest_pptx_module(drive_svc, mod_num, mod_title, pres_id, sa_email)
        manifest["modules_summary"].append({
            "module": mod_num,
            "official_title": mod_title,
            "presentation_title": res.get("presentation_title"),
            "presentationId": pres_id,
            "status": res["status"],
            "slides_count": res.get("slides_count", 0),
            "slides_with_notes_count": res.get("slides_with_notes_count", 0),
            "links_count": len(res.get("links", [])),
            "videos_count": len(res.get("videos", [])),
            "media_files_count": len(res.get("media_files", [])),
        })
        manifest["all_links"].extend(res.get("links", []))
        manifest["all_videos"].extend(res.get("videos", []))

    (SOURCES_DIR / "ingestion_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\n=== DEEP INGESTION SUMMARY ===")
    print(json.dumps({
        "total_links_extracted": len(manifest["all_links"]),
        "total_videos_extracted": len(manifest["all_videos"]),
        "modules": manifest["modules_summary"],
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
