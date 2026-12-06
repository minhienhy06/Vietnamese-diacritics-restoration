"""
normalize_vdr.py
Chuẩn hoá "dataset.txt" -> train_data.json
  - Bỏ dấu câu, ký hiệu, số mũ, BOM
  - GIỮ: chữ cái (hoa/thường/có dấu), dấu cách, chữ số 0-9
  - input = target bỏ dấu (giữ nguyên chữ hoa + chữ số)
  - Bỏ những dòng không căn thẳng hàng (thay vì crash)
"""

import json
import re
import unicodedata

SRC = "dataset.txt"
OUT = "train_data.json"

# --------------------------------------------------------------------- config
# -> thay bằng XUỐNG DÒNG (tách câu)
SPLIT_CHARS = "\"“”‘’'%()+,./?!–—;:="

# -> xoá hẳn (ký hiệu định dạng, không phải số thật)
DELETE_CHARS = "¹²³⁰⁴⁵⁶⁷⁸⁹°#&*`´…"

# GIỮ: chữ cái, dấu cách " ", chữ số 0-9
# ---------------------------------------------------------------------


def bo_dau(text: str) -> str:
    """Bỏ dấu tiếng Việt, giữ nguyên chữ hoa và chữ số."""
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    # đ / Đ KHÔNG bị NFD tách -> thay tay
    return text.replace("đ", "d").replace("Đ", "D")


# 1. đọc + bỏ BOM + NFC
text = open(SRC, encoding="utf-8").read().replace("\ufeff", "")
raw = unicodedata.normalize("NFC", text)

# 2. xoá cụm [ ... ]
raw = re.sub(r"\[[^\]]*\]", " ", raw)

# 3. gạch nối -> xuống dòng
raw = raw.replace("-", "\n")

# 4. dấu câu / ký hiệu -> xuống dòng
raw = re.sub("[" + re.escape(SPLIT_CHARS) + "]", "\n", raw)

# 5. xoá ký hiệu rác (0-9 không bị đụng)
raw = re.sub("[" + re.escape(DELETE_CHARS) + "]", "", raw)

# 6. tách dòng, gộp khoảng trắng, lọc câu ngắn
sentences = []
for line in raw.splitlines():
    line = re.sub(r"\s+", " ", line).strip()
    if line and len(line.split()) >= 3:
        sentences.append(line)

# 7. tạo cặp, bỏ dòng lệch độ dài (không crash)
data = []
skipped = 0
for s in sentences:
    inp = bo_dau(s)
    if len(inp) != len(s):
        skipped += 1
        continue
    data.append({"input": inp, "target": s})

# 8. ghi file
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 9. báo cáo
chars = sorted({c for x in data for c in x["target"]} | {c for x in data for c in x["input"]})
lengths = [len(x["target"]) for x in data]
print(f"Đã tạo {len(data)} cặp câu -> {OUT}")
print(f"bỏ qua (lệch độ dài): {skipped}")
print(f"vocab: {len(chars)}  |  max length: {max(lengths)}")

for x in data[:3]:
    print("  in :", x["input"][:90])
    print("  out:", x["target"][:90])
