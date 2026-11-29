# Bảng kiểm tích hợp và GitHub Pages

**Ngày kiểm tra:** 29/11/2026. **SHA:** `19b2fc0e54b8f776eb21be6f8c857a673e0bff93`.
**Nguồn:** File được tải trực tiếp từ [GitHub Pages](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/); [workflow thành công](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46264259909).

## Phạm vi và kết quả

Đã tải và phân tích nội dung được phục vụ trên Pages, so sánh với nguồn local, chạy ví dụ Python và đối chiếu dữ liệu mẫu bài tập. Đây là kiểm tra HTTP/tĩnh; chưa ghi nhận một lượt kiểm thử trực quan toàn bộ trang của Nhựt Anh.

| Tài nguyên | HTTP | Nội dung |
|---|---|---|
| [index.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/index.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [roadmap.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/roadmap.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [python.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/python.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [practice.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/practice.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [resources.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/resources.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [about.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/about.html) | HTTP 200 | Khớp mã nguồn `19b2fc0` |
| [assets/css/style.css](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/assets/css/style.css) | HTTP 200 | Khớp mã nguồn `19b2fc0` |

| Kiểm tra | Kết quả |
|---|---|
| 6 trang có nội dung riêng, không còn shell | Đạt |
| 36 liên kết navigation; đúng mục đang mở | Đạt |
| 62 tham chiếu nội bộ, gồm CSS và anchor | Đạt, không thiếu đích |
| Cấu trúc HTML, ID/ARIA, marker conflict | Đạt |
| 3 ví dụ Python | Chạy trực tiếp code trong trang; output khớp cả 3 |
| 3 bài tập | 10 trường hợp tính toán theo gợi ý đạt; không có chương trình lời giải hoàn chỉnh trong HTML để chạy |
| Thông tin nhóm | Đúng 5 tên, MSSV và GitHub đã đối chiếu với kế hoạch |
| Revert | Hai commit còn trong main; file sau revert khớp trước lỗi; link đã phục hồi |
| Tài liệu | Link nội bộ và minh chứng sẽ được kiểm tra lại sau lần cập nhật tài liệu này |

Chi tiết máy đọc được: [pages-check.json](pages-check.json). Trạng thái GitHub: [github-audit.json](github-audit.json).

## Phần người thực hiện cần xác nhận

- Nhựt Anh mở lần lượt 6 trang trên trình duyệt, bấm navigation, xác nhận CSS và nội dung hiển thị đúng; tự ghi kết quả và thời điểm vào phần báo cáo của mình.
- Vũ/Trực xác nhận kết quả tự chạy ví dụ và kiểm tra bài tập của mình khi đóng góp báo cáo.
- Cả nhóm tự đối chiếu thông tin cá nhân; Nghiệp chốt liên kết minh chứng trong bản nộp.
- Sau P14, kiểm tra deployment của SHA mới trước khi tạo tag.

**Kết luận:** Bản `19b2fc0` đã deploy thành công và đạt các kiểm tra HTTP/tĩnh nêu trên. Việc tự xác nhận của các thành viên, P14 và tag còn chờ; không đánh dấu thay cho người chưa thực hiện.
