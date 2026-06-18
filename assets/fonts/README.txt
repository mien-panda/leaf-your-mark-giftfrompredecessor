Font "Sego" (font hiển thị cho các title) không có sẵn trên Google Fonts.

Cách thêm:
1. Tải file font Sego (.ttf/.otf, có cả bản Regular và Italic nếu có) từ
   nguồn bạn tin tưởng (vd. exfont.com, freefontdl.com) — nhớ kiểm tra
   điều khoản license trước khi dùng, đặc biệt nếu site sẽ public.
2. Đặt file vào thư mục này, ví dụ:
     Sego-Regular.ttf
     Sego-Italic.ttf
3. Mở css/style.css, bỏ comment khối @font-face ở đầu file và đổi tên
   file cho khớp với file bạn vừa thêm.
4. (Khuyến khích) Convert sang .woff2 để tải nhanh hơn — có thể dùng
   công cụ online như cloudconvert.com hoặc fonttools.

Trong lúc chưa có file font thật, trang web sẽ tạm dùng "Playfair Display"
(tải từ Google Fonts) làm fallback — trông gần giống để bạn xem trước bố cục.
