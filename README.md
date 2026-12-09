# Chuẩn hoá dữ liệu

`normalize_vdr.py` chuyển dữ liệu văn bản gốc thành các cặp câu dùng để huấn luyện:

```json
{"input": "Day la mot cuon sach", "target": "Đây là một cuốn sách"}
```

## Quy trình

1. Đọc `dataset.txt` bằng mã hóa UTF-8.
2. Loại bỏ ký tự BOM `\ufeff`.
3. Chuẩn hoá Unicode về dạng NFC.
4. Loại bỏ toàn bộ nội dung nằm trong dấu ngoặc vuông `[...]`.
5. Chuyển dấu gạch nối `-` thành dòng mới.
6. Chuyển các ký tự trong `SPLIT_CHARS` thành dòng mới:

   ```text
   " “ ” ‘ ’ ' % ( ) + , . / ? ! – — ; : =
   ```

7. Xoá các ký hiệu rác trong `DELETE_CHARS`:

   ```text
   ¹ ² ³ ⁰ ⁴ ⁵ ⁶ ⁷ ⁸ ⁹ ° # & * ` ´ …
   ```

8. Gộp các khoảng trắng liên tiếp thành một khoảng trắng và loại bỏ khoảng trắng ở đầu/cuối dòng.
9. Chỉ giữ các dòng có ít nhất 3 từ.
10. Bỏ dấu khỏi mỗi dòng để tạo `input`.
11. Bỏ qua dòng nếu độ dài thay đổi sau khi bỏ dấu.
12. Lưu các cặp hợp lệ vào `train_data.json`:

   - `input`: câu không dấu, giữ nguyên chữ hoa và chữ số.
   - `target`: câu gốc có dấu.

## Quy tắc bỏ dấu

- Chuyển chuỗi sang Unicode NFD.
- Loại bỏ các dấu thanh kết hợp.
- Chuyển `đ` thành `d` và `Đ` thành `D`.

## Chạy script

Đặt dữ liệu gốc vào `dataset.txt` rồi chạy:

```bash
python normalize_vdr.py
```

Script in ra số cặp câu đã tạo, số dòng bị bỏ qua do lệch độ dài, kích thước vocab và độ dài câu lớn nhất!

