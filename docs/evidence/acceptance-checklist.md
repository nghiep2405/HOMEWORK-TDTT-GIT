# A05 — Bảng kiểm tích hợp StudyHub

**Ngày kiểm tra:** 29/11/2026.  
**Phạm vi:** `HOMEWORK-TDTT-GIT-main (1).zip`, snapshot main tại `22776b2dd9739261400f1a7bb336fe8b82517540`.  
**Trạng thái:** Đạt kiểm tra tĩnh mã nguồn và ví dụ Python; chưa nghiệm thu trên GitHub Pages.

## 1. Kết quả kiểm tra bản main

| Hạng mục | Kết quả | Ghi chú |
|---|---|---|
| `index.html` | Đạt | Trang chủ có nội dung, link Thực hành đã trở về `practice.html`. |
| `roadmap.html` | Đạt | Lộ trình học có nội dung; liên kết `python.html#loops` có đích. |
| `python.html` | Đạt | Có 3 mục kiến thức và ví dụ. |
| `practice.html` | Đạt | Có 3 bài tập, ví dụ và gợi ý giải. |
| `resources.html` | Đạt | Có 4 nguồn học và mô tả. Chưa kiểm tra HTTP của từng nguồn ngoài. |
| `about.html` | Đạt | Đủ 5 thành viên, thông tin khớp kế hoạch, có liên kết GitHub và repository. |
| Navigation | Đạt tĩnh | Mỗi trang có navigation tới đủ 6 trang. |
| CSS | Đạt tĩnh | Cả 6 trang cùng trỏ tới `assets/css/style.css`, file tồn tại. |
| Tham chiếu nội bộ | Đạt | 62 tham chiếu href/src nội bộ (13+14+8+10+10+7); không có đích hoặc anchor bị thiếu. |
| Marker conflict | Đạt | Không có marker conflict trong 6 HTML. |
| Revert | Đạt tĩnh | Link `practice-broken.html` không còn trong `index.html`; `practice.html` tồn tại. |
| README / REPORT | Có file | Các file tồn tại, bản nguồn README vẫn ghi trạng thái khởi tạo; Nghiệp cập nhật trước release. |
| GitHub Pages | Chưa xác nhận | Chưa truy cập được URL dự kiến bằng công cụ kiểm tra; không kết luận website bị lỗi hoặc chưa deploy. |

Phương pháp: phân tích HTML bằng BeautifulSoup, kiểm tra từng đường dẫn nội bộ và ID anchor, kiểm tra navigation và CSS tồn tại; chạy 3 đoạn ví dụ Python và so sánh với output ghi trong trang. Không phải kiểm thử trình duyệt hay HTTP trên Pages.

## 2. Ví dụ Python và bài tập

| Kiểm tra | Kết quả thực tế | Đánh giá |
|---|---|---|
| Biến và kiểu dữ liệu | Môn học: Tư duy tính toán; Tổng số tuần: 15; Điểm mục tiêu: 8.5 | Khớp output |
| Điều kiện, điểm 7.5 | Xếp loại: Khá | Khớp output |
| Vòng lặp | Tổng các số từ 1 đến 5 là: 15 | Khớp output |
| Tổng hai số | 7 + 5 = 12; (-4) + (-6) = -10 | Đúng |
| Chẵn/lẻ | 8 và 0 chẵn; -3 và -5 lẻ | Đúng |
| Tổng từ 1 đến n | n = 1, 5, 10 → 1, 15, 55 | Đúng |

Ba bài tập được đối chiếu bằng phép tính tương ứng với gợi ý, không phải chạy một chương trình lời giải hoàn chỉnh do Trực cung cấp (trang chỉ có gợi ý).

## 3. Minh chứng Git

- [PR #5](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5) đã merge.
- [PR #8](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/8) tạo lỗi và [PR #9](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/9) revert đã merge.
- [Output Git cá nhân](git-nhutanh.txt), [output revert](revert.txt).

## 4. Nghiệm thu chính thức sau deploy

- [x] Bản main có đủ 6 trang và nội dung.
- [x] Link lỗi được revert; mã nguồn không còn marker conflict trong 6 HTML.
- [x] Kiểm tra tĩnh navigation, CSS, anchor và ví dụ Python.
- [ ] Lấy URL Pages thật từ Nghiệp; mở đủ 6 trang, bấm navigation, xác nhận CSS hiển thị.
- [ ] Xác nhận link Thực hành hoạt động trên trình duyệt tại URL Pages.
- [ ] Đối chiếu các nguồn ngoài, README, REPORT và link minh chứng trên bản công khai.
- [ ] Ghi ngày kiểm tra, URL Pages thực tế và kết quả; cập nhật mục 2.5 của REPORT.

**Kết luận:** Kiểm tra tĩnh trên bản main đạt. A05 chỉ hoàn tất chính thức khi kiểm tra website công khai và lưu kết quả thật.
