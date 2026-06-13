"""Main conversion orchestrator: .docx -> docx with native OMML equations."""

import os
import shutil
import tempfile
import zipfile
from lxml import etree

from .tokenizer import tknz
from .merger import mg
from .builder import build


def convert_paragraph(para_elem: etree.Element) -> bool:
    from .detector import find_segments
    from .builder import W

    runs = para_elem.findall(f".//{W}r")
    run_texts = []
    for r in runs:
        t_elem = r.find(f"{W}t")
        if t_elem is not None and t_elem.text:
            run_texts.append(t_elem.text)
        else:
            run_texts.append("")
    full_text = "".join(run_texts)
    if not full_text.strip():
        return False

    segments = find_segments(full_text)
    if not segments:
        return False

    for start, end in reversed(segments):
        formula_text = full_text[start:end]
        tokens = tknz(formula_text)
        merged = mg(tokens)
        omml = build(merged)

        seg_start, seg_end = _map_to_runs(run_texts, start, end)
        if seg_start is None:
            continue
        _replace_with_omml(para_elem, runs, seg_start, seg_end, omml)

    return True


def _map_to_runs(run_texts, char_start, char_end):
    offset = 0
    start_run = None
    end_run = None
    for i, text in enumerate(run_texts):
        run_len = len(text)
        if start_run is None and offset <= char_start < offset + run_len:
            start_run = i
        if offset <= char_end <= offset + run_len:
            end_run = i
            break
        offset += run_len
    if start_run is None:
        return None, None
    if end_run is None:
        end_run = len(run_texts) - 1
    return start_run, end_run


def _replace_with_omml(para_elem, runs, start_run, end_run, omm_para):
    if not runs or start_run >= len(runs):
        return
    target_run = runs[start_run]
    parent = target_run.getparent() if target_run.getparent() is not None else para_elem

    for child in list(omm_para):
        parent.insert(list(parent).index(target_run), child)

    for i in range(end_run, start_run - 1, -1):
        if i < len(runs) and runs[i].getparent() is not None:
            runs[i].getparent().remove(runs[i])


def convert_docx(input_path: str, output_path: str = None) -> str:
    if output_path is None:
        base_name, ext = os.path.splitext(input_path)
        output_path = f"{base_name}_converted{ext}"

    shutil.copy2(input_path, output_path)
    tmp_dir = tempfile.mkdtemp()

    try:
        with zipfile.ZipFile(output_path, "r") as zin:
            zin.extractall(tmp_dir)

        doc_path = os.path.join(tmp_dir, "word", "document.xml")
        if not os.path.exists(doc_path):
            raise FileNotFoundError("word/document.xml not found in the .docx archive.")

        tree = etree.parse(doc_path)
        root = tree.getroot()

        from .builder import W
        body = root.find(f"{W}body")
        if body is None:
            raise ValueError("No <w:body> found in document.xml.")

        paragraphs = body.findall(f".//{W}p")
        conversions = 0
        for p in paragraphs:
            if convert_paragraph(p):
                conversions += 1

        doc_bytes = etree.tostring(tree, xml_declaration=True, encoding="UTF-8", standalone=True)
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zout:
            for dirpath, _, filenames in os.walk(tmp_dir):
                for fn in filenames:
                    full = os.path.join(dirpath, fn)
                    arcname = os.path.relpath(full, tmp_dir)
                    zout.write(full, arcname)
            zout.writestr("word/document.xml", doc_bytes)

    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    print(f"Converted {conversions} formula segment(s). Output: {output_path}")
    return output_path
