# Leaf Your Mark

Website tĩnh (HTML/CSS/JS thuần, không cần build tool) — 1 homepage + 9 subpage
(EwA, iGV, oGV, iGTe, oGTa, Brande, BD, FnL, TM) dùng chung 1 khung thiết kế,
chỉ khác màu sắc (monochrome theo màu gốc của mỗi team) và số lượng phần
sharing / card message.

## Cấu trúc thư mục

```
index.html              ← Homepage
pages/
  ewa.html  igv.html  ogv.html  igte.html  ogta.html
  brande.html  bd.html  fnl.html  tm.html
css/
  style.css             ← biến màu chung, typography, nav, footer (dùng cho cả 10 trang)
  home.css              ← riêng cho homepage (hero, lá thư, leaf-links)
  subpage.css           ← riêng cho 9 subpage (hero gradient, sharing, ting-ting cards)
js/
  main.js               ← toggle menu mobile + lật card message
assets/
  images/                ← bạn để ảnh thật vào đây
  fonts/                 ← bạn để file font "Sego" vào đây (xem README.txt trong đó)
generate_pages.py        ← script đã dùng để tạo 9 file trong pages/ (xem bên dưới)
```

## Xem trước trên máy

Mở trực tiếp `index.html` bằng VS Code Live Server (extension), hoặc chạy:

```
python3 -m http.server 8000
```

rồi vào `http://localhost:8000` trên trình duyệt. (Mở file .html trực tiếp
bằng cách double-click cũng được, nhưng dùng server sẽ giống môi trường
GitHub Pages thật hơn.)

## Cách chỉnh sửa cho rẻ & nhanh

- **Đổi màu một trang**: mỗi subpage có một khối `<style>` nhỏ ngay đầu file
  (trong `<head>`), chỉ cần đổi các giá trị `--accent`, `--accent-dark`,
  `--accent-light`, `--accent-lighter`, `--page-bg`, `--page-text`. Không cần
  sửa CSS dùng chung.
- **Đổi màu chủ đạo homepage**: sửa 5 biến `--eaef9d / --c1d95c / --80b155 /
  --498428 / --336a29` ở đầu `css/style.css`.
- **Đổi nội dung**: tìm các comment `<!-- TODO ... -->` trong từng file HTML —
  đó là toàn bộ chỗ cần điền: tiêu đề, subtitle, nội dung lá thư, RollCall,
  sharing, message từ predecessor.
- **Thêm ảnh thật**: xem `assets/images/README.txt`.
- **Thêm font Sego thật**: xem `assets/fonts/README.txt`.

Nếu muốn nhờ Claude chỉnh tiếp, bạn chỉ cần nói rõ file + phần cần đổi
(ví dụ: "đổi --accent của tm.html sang #123456" hoặc "sửa lại đoạn sharing
thứ 2 trong igv.html") — vậy Claude chỉ cần sửa đúng đoạn đó, không phải
viết lại toàn bộ trang, nên sẽ tốn ít token hơn.

## Về script generate_pages.py

Vì 9 subpage giống nhau gần như hoàn toàn về cấu trúc, mình tạo chúng từ một
template chung bằng script Python này (chỉ chạy 1 lần để xuất ra file tĩnh).
Bạn không cần chạy lại script này — chỉ cần sửa trực tiếp từng file trong
`pages/` như HTML thường. Script này được giữ lại trong repo để tham khảo,
bạn có thể xoá nếu không cần.

## Đưa lên GitHub Pages

1. Tạo repo mới trên GitHub, push toàn bộ thư mục này lên (giữ nguyên cấu trúc).
2. Vào **Settings → Pages** của repo, chọn branch (thường là `main`) và folder
   `/ (root)`, Save.
3. Sau vài phút, trang sẽ có ở `https://<username>.github.io/<repo-name>/`.

## Còn thiếu / cần bạn điền

- Tiêu đề & subtitle thật cho homepage
- Ảnh hero + ảnh sharing thật (9 trang)
- Lời nhắn trong lá thư (~200-300 chữ)
- RollCall (2 dòng) cho từng subpage
- Nội dung sharing thật cho từng Team Leader
- Message thật (~100-150 chữ) cho từng card "Ting ting!"
- File font Sego thật (nếu muốn đúng 100% với mockup)
