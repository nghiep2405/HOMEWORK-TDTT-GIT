# Bảng kiểm tích hợp và GitHub Pages

**Ngày kiểm tra:** 29/11/2026. **SHA:** `2f962a28cb8404f9c019d93a9bbdd00a545f1fe3`.
**Nguồn:** File được tải trực tiếp từ [GitHub Pages](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/); [workflow thành công](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46272108565).

## Phạm vi và kết quả

Đã tải và phân tích nội dung được phục vụ trên Pages, so sánh với nguồn local, chạy ví dụ Python và đối chiếu dữ liệu mẫu bài tập. Đây là kiểm tra HTTP/tĩnh; chưa ghi nhận một lượt kiểm thử trực quan toàn bộ trang của Nhựt Anh.

| Tài nguyên | HTTP | Nội dung |
|---|---|---|
| [index.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/index.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [roadmap.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/roadmap.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [python.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/python.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [practice.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/practice.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [resources.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/resources.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [about.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/about.html) | HTTP 200 | Khớp mã nguồn `2f962a2` |
| [assets/css/style.css](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/assets/css/style.css) | HTTP 200 | Khớp mã nguồn `2f962a2` |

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
| Tài liệu | Đã đối chiếu link nội bộ và minh chứng của bản chuẩn bị phát hành |

Chi tiết máy đọc được: [pages-check.json](pages-check.json). Trạng thái GitHub: [github-audit.json](github-audit.json).

## Phần người thực hiện cần xác nhận

- Nhựt Anh mở lần lượt 6 trang trên trình duyệt, bấm navigation, xác nhận CSS và nội dung hiển thị đúng; tự ghi kết quả và thời điểm vào phần báo cáo của mình.
- Vũ/Trực xác nhận kết quả tự chạy ví dụ và kiểm tra bài tập của mình khi đóng góp báo cáo.
- Cả nhóm tự đối chiếu thông tin cá nhân; Nghiệp chốt liên kết minh chứng trong bản nộp.
- Annotated tag `v1.0.0` đã được đối chiếu local/remote trong minh chứng phát hành.

**Kết luận:** Bản `2f962a2` đã deploy thành công và đạt các kiểm tra HTTP/tĩnh nêu trên. Các xác nhận trực quan chưa có nguồn ghi nhận được giữ riêng với kết quả HTTP/tĩnh; tag đã được xác minh riêng trong minh chứng phát hành.

## Kết quả xác minh phát hành

Tag [v1.0.0](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/tree/v1.0.0) tại `225b3e870f3453cefdba283a13e80a66d82944f3`; [deployment phát hành](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46274302494) thành công. [Output đối chiếu](release.txt).
