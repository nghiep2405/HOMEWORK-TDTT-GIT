# StudyHub — Homework TDTT Git

Cẩm nang Tư duy tính toán và Python cơ bản dành cho sinh viên mới học lập trình. Website dùng HTML/CSS thuần; sản phẩm phục vụ thực hành Git và GitHub.

- **Website:** [https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/)
- **Repository:** [https://github.com/nghiep2405/HOMEWORK-TDTT-GIT](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT)
- **Báo cáo:** [docs/REPORT.md](docs/REPORT.md)
- **Kiểm tra tích hợp:** [acceptance-checklist.md](docs/evidence/acceptance-checklist.md)

## Trạng thái

Đã phát hành [v1.0.0](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/tree/v1.0.0) tại commit `225b3e8`; annotated tag đã có trên GitHub và [deployment phát hành](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46274302494) thành công. Website có 6 trang; các kiểm tra HTTP/tĩnh được lưu cùng báo cáo. Main có thể có thêm commit tài liệu minh chứng sau tag.

## Nội dung website

| Trang | Nội dung |
|---|---|
| [index.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/index.html) | Giới thiệu và hướng dẫn bắt đầu |
| [roadmap.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/roadmap.html) | 5 bước học |
| [python.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/python.html) | Biến, điều kiện, vòng lặp; ví dụ và output |
| [practice.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/practice.html) | 3 bài tập, ví dụ, gợi ý và trường hợp biên |
| [resources.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/resources.html) | 4 nguồn học Python |
| [about.html](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/about.html) | Thông tin và GitHub của 5 thành viên |

## Thành viên

Nhóm 5 người được phép tham gia theo xác nhận của nhóm trưởng.

| Thành viên | MSSV | GitHub | Đóng góp chính |
|---|---|---|---|
| Nguyễn An Nghiệp | 23127234 | [nghiep2405](https://github.com/nghiep2405) | Nền tảng, homepage, điều phối, Pages và tổng hợp |
| Lê Vĩnh Trọng | 25127247 | [levinhtrong2605-blue](https://github.com/levinhtrong2605-blue) | Lộ trình học, review P01, conflict A |
| Nguyễn Thiên Vũ | 25127557 | [nguyenthienvu9565](https://github.com/nguyenthienvu9565) | Python, review roadmap, giải quyết conflict |
| Nguyễn Trọng Trực | 25127535 | [nguyentrongtruc22-ship-it](https://github.com/nguyentrongtruc22-ship-it) | Bài tập, review Python, tạo commit lỗi |
| Lê Đặng Nhựt Anh | 25127264 | [ldnanh2517](https://github.com/ldnanh2517) | Tài nguyên, giới thiệu nhóm, revert, bảng kiểm |

## Xem và làm việc local

```powershell
git clone https://github.com/nghiep2405/HOMEWORK-TDTT-GIT.git
Set-Location HOMEWORK-TDTT-GIT
```

Mở `index.html` trong trình duyệt. Không cần cài thư viện hoặc chạy build. Mã Python trong tài liệu cần chạy bằng Python trên máy người học.

Mỗi thành viên cấu hình Git identity riêng, làm việc trên feature branch và tích hợp qua PR được review. Dùng **Create a merge commit** để giữ commit cá nhân. Ba commit phát triển của mỗi người được dùng chung cho Task 1 và Task 2.

Riêng phần xác nhận báo cáo cá nhân, nhóm thống nhất chỉnh `docs/REPORT.md` và commit trực tiếp trên `main`, lần lượt từng người bằng tài khoản của mình.

## Minh chứng và báo cáo

- [Lịch sử Git](docs/evidence/history.txt), [PR/review/deployment](docs/evidence/github-audit.json).
- [Conflict](docs/evidence/conflict/conflict.txt), [revert](docs/evidence/revert.txt), [kiểm tra Pages](docs/evidence/pages-check.json).
- [Ảnh triển khai và homepage](docs/images/deploy.png).
- [Nhiệm vụ và phần xác nhận báo cáo của từng người](docs/REPORT.md).
- [Changelog](CHANGELOG.md).

Minh chứng được trích từ thao tác và lịch sử thật. Bảng tác giả báo cáo được đối chiếu theo commit; tên được điền trong bản tổng hợp không thay thế commit cá nhân.

Minh chứng phát hành: [release.txt](docs/evidence/release.txt), [release.json](docs/evidence/release.json).
