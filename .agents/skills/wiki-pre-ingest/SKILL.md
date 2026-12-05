---
name: wiki-pre-ingest
description: Phase 1 (File Management & Digitization). Standardize filenames, place raw content, and digitize non-text assets (scanned PDFs, images) into high-fidelity Markdown sidecars.
---

# 🏛️ /wiki-pre-ingest

**Phase: File Management & Digitization (文件管理与物理数字化)**. 规范化文件名、整理物理存储，并将不可直读的原始素材（扫描版PDF、图片、音视频等）数字化为高保真 Markdown 旁路文件，确保认知加工前的物理一致性。

This command automates the "Pre-Ingest" phase defined in the system schema, extending it to support multimodal digitizing.

## 🛠️ Actions

### 1. File Placement & Management (物理整理)
- **Scan**: Monitors `raw/inbox/` for new files.
- **Move**: Transfers files to `raw/[Category]/YYYY/MM/DD/`.
  - **Date Rule**: Must use the **Source/Publication Date** (e.g., publication year for papers). Read the file header first to identify the correct date.
  - Valid Categories: `papers`, `transcripts`, `articles`, `journal`, `clippings`, `axioms`.
- **Standardize**: Renames files to `lowercase-kebab-case.ext`.
- **Persistent Naming (持久命名)**: Once a file is moved from `raw/inbox/` to its permanent path, avoid renaming it unnecessarily to preserve link integrity across `wiki/`.

### 2. Direct Physical Reading & Digitization (物理直读与数字化)
If the raw asset is a **non-text or scanned format** (e.g., scanned-image PDF, whiteboard photos, diagram screenshots), perform the following conversion before handing over to cognitive ingestion:
- **scanned-image PDF**:
  1. Convert PDF pages to high-resolution PNG images:
     `pdftoppm -png -r 150 <pdf_path> <scratch_path>/page`
  2. Use multimodal vision capabilities to read each PNG page sequentially.
  3. Transcribe a 100% faithful, high-fidelity Markdown document (`[filename].md`) in the **same directory** as the original PDF.
  4. Retain all original headers, academic citations, structural sections, and represent diagrams/formulas using clean Markdown syntax/LaTeX.
- **Image Sets / Media**: Perform high-fidelity OCR or transcriptions into a sidecar `.md` file in the same directory.
- **Review Gate**: Commit the sidecar `.md` file to Git and present it to the user for audit before proceeding to `wiki-ingest`.

### 3. Chronological Logging (日志记录)
- **Log**: Records the pre-ingestion and digitization event in `wiki/log.md`.

## 🧬 Principle
Ensures the physical integrity and textual legibility of the raw source layer before cognitive processing (`wiki-ingest`) begins.

