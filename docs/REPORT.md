# Báo cáo Homework 07 — Git & GitHub

**Dự án:** StudyHub — Cẩm nang Tư duy tính toán và Python cơ bản.
**Cập nhật:** 29/11/2026; kiểm tra mã nguồn tại `19b2fc0`.
**Trạng thái:** Website đã triển khai; đang hoàn thiện báo cáo và chuẩn bị release. Chưa có tag `v1.0.0`.

Đây là bản tổng hợp từ Git, GitHub và kiểm tra website thật. Nội dung nhiệm vụ và minh chứng đã được điền trước; mỗi thành viên đọc, đối chiếu phần của mình, điền ô tên xác nhận và tự commit trực tiếp trên `main`. Ô tên và commit xác nhận được phân biệt với tên tác giả đã có trong lịch sử Git. Mã P01–P15 là mã kế hoạch; số PR GitHub thực tế được ghi riêng.

## 1. Project Overview

### 1.1. Sản phẩm và công nghệ

StudyHub gồm 6 trang HTML tiếng Việt, một file CSS chung, không có backend hoặc bước build. Sinh viên có thể đọc lộ trình, học Python qua ví dụ và tự giải bài tập. Git/GitHub được dùng để quản lý commit, branch, PR, review, conflict, revert và phát hành.

- [Repository](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT) · [Website](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/) · [README](../README.md) · [CHANGELOG](../CHANGELOG.md).
- [Deployment thành công](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46264259909) tại SHA `19b2fc0e54b8f776eb21be6f8c857a673e0bff93`.
- Mở `index.html` để xem local; chạy ví dụ Python trên máy riêng.

### 1.2. Thành viên

Nhóm 5 người được phép tham gia theo xác nhận của nhóm trưởng.

| Thành viên | MSSV | GitHub | Đóng góp chính |
|---|---|---|---|
| Nguyễn An Nghiệp | 23127234 | [nghiep2405](https://github.com/nghiep2405) | Nền tảng, homepage, điều phối, Pages và tổng hợp |
| Lê Vĩnh Trọng | 25127247 | [levinhtrong2605-blue](https://github.com/levinhtrong2605-blue) | Lộ trình học, review P01, conflict A |
| Nguyễn Thiên Vũ | 25127557 | [nguyenthienvu9565](https://github.com/nguyenthienvu9565) | Python, review roadmap, giải quyết conflict |
| Nguyễn Trọng Trực | 25127535 | [nguyentrongtruc22-ship-it](https://github.com/nguyentrongtruc22-ship-it) | Bài tập, review Python, tạo commit lỗi |
| Lê Đặng Nhựt Anh | 25127264 | [ldnanh2517](https://github.com/ldnanh2517) | Tài nguyên, giới thiệu nhóm, revert, bảng kiểm |

## 2. Team Contributions

### 2.1. Commit phát triển và PR

| Member | Contributions | Ba commit phát triển | PR tính năng |
|---|---|---|---|
| Nguyễn An Nghiệp | Nền tảng, homepage, điều phối, Pages và tổng hợp | [`49fef3f`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/49fef3ff08bd69a872122cf82626f664f1222ea4), [`5d37fdc`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5d37fdca8e2d9b0d83dbf689b98957032821fba8), [`69b367f`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/69b367fb069e4c9d9202ad89e17687d05fc14cfd) | [#1](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1) |
| Lê Vĩnh Trọng | Lộ trình học, review P01, conflict A | [`6283e36`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/6283e3690ed24e365ab1c52fd3b943134c43ba0a), [`4c2e3bf`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/4c2e3bf651b9fddd23cb42ee3df5a523b9fc8c91), [`6c8fa87`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/6c8fa87b3af891390847d191f192c9d1245625f0) | [#3](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3) |
| Nguyễn Thiên Vũ | Python, review roadmap, giải quyết conflict | [`86d12b5`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/86d12b51dee1658d924a381d1433a46ee03d7419), [`1dc6479`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/1dc6479843484f1bb600ef8cc210fe83f0f7080c), [`5415d4a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5415d4aa63744f53afb35c4d557fba546440b52d) | [#4](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4) |
| Nguyễn Trọng Trực | Bài tập, review Python, tạo commit lỗi | [`2cb2dfd`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2cb2dfda21a7f689cb124436978515fab3609b00), [`f596b48`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/f596b48fe7612ab06ad49f9d716af4a784553916), [`808c430`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/808c430473758790b7e1f4048ec74eb797285b4d) | [#2](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2) |
| Lê Đặng Nhựt Anh | Tài nguyên, giới thiệu nhóm, revert, bảng kiểm | [`047ff47`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/047ff47d82fb8110e45380bb75d6ee122348a203), [`6f39c31`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/6f39c31e5df21a0c217b5ba003e2080dab411cd5), [`a00219a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a00219aef425257990c4618058ca279f86e5fc89) | [#5](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5) |

Cùng ba commit được dùng cho Task 1 và Task 2, không cộng thành sáu commit. Nhựt Anh dùng hai tên author `Le Dang Nhut Anh` và `ldnanh2517` với cùng email; thống kê theo người, không sửa lại lịch sử.

### 2.2. Nền tảng, trang chủ, triển khai và tổng hợp

**Người ghi tên xác nhận phần báo cáo:** Nguyễn An Nghiệp.

**Nhiệm vụ và kết quả:** Khởi tạo tài liệu/cấu hình; phát triển khung 6 trang, CSS, nội dung homepage và navigation qua PR #1; bổ sung transcript Git. Đã submit review ở PR #2, #5, #6, điều phối tích hợp conflict/revert và triển khai Pages bằng tài khoản `nghiep2405`. Bản tổng hợp ghi nhận 6 trang và CSS trả HTTP 200, 62 tham chiếu nội bộ hợp lệ và 3 ví dụ Python cho output đúng.

**Phần báo cáo phụ trách:** Tổng quan, bảng đóng góp, Task 1/3/6/7, lịch sử Git, minh chứng deploy và tổng hợp nghiệm thu. Chốt README/CHANGELOG, ngày phát hành, tag và minh chứng sau tag theo trình tự mục 3.7.

### 2.3. Lộ trình học và nhánh conflict A

**Người ghi tên xác nhận phần báo cáo:** ____________________.

**Nhiệm vụ và kết quả:** Hoàn thiện `roadmap.html` qua PR #3 với 5 bước học: tư duy tính toán, thuật toán, Python, điều kiện/vòng lặp và thực hành. Mỗi bước có gợi ý; các liên kết tới Python, bài tập và anchor `python.html#loops` có đích hợp lệ trong bản kiểm tra. Đã approve PR #1.

**Phần conflict:** Tạo heading A “StudyHub — Học Python từng bước” tại [`a93a37a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a93a37a0499a3fe70774a0ff8d925f024dc0f482) từ nền chung `a05f957`; PR #7 được merge trước nhánh B. Đây là thay đổi có chủ đích để thực hành conflict.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, Task 2 và phần tạo A trong Task 4; ba commit tại mục 2.1, PR #3/#7 và review PR #1. Transcript Git cá nhân chưa có trong bộ file hiện tại; bổ sung nguồn gốc nếu còn.

### 2.4. Python cơ bản và giải quyết conflict

**Người ghi tên xác nhận phần báo cáo:** Nguyễn Thiên Vũ.

**Nhiệm vụ và kết quả:** Hoàn thiện biến, điều kiện và vòng lặp trong `python.html` qua PR #4, gồm code, output và anchor `loops`; approve PR #3. Kiểm tra tự động chạy trực tiếp ba đoạn code trong trang cho kết quả khớp: thông tin môn học, xếp loại Khá và tổng từ 1 đến 5 bằng 15.

**Phần conflict:** Tạo heading B “StudyHub — Bắt đầu hành trình lập trình” tại [`fc22e96`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fc22e9672113b9cb38d5693182a0c3a555c9c47b) từ cùng nền `a05f957`. Sau khi A merge, `git merge origin/main` phát sinh conflict trong `<h1>`; sửa về tiêu đề thống nhất và tạo merge commit [`5f8eba0`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5f8eba0f147447f1f4f9e3371526aa8bba82813d), tích hợp qua PR #6. Có ảnh trước/sau và output tại mục 3.4.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, ví dụ Python và diễn biến xử lý Task 4. Transcript Git cá nhân chưa có trong bộ file hiện tại; bổ sung nguồn gốc nếu còn.

### 2.5. Bài tập và commit lỗi navigation

**Người ghi tên xác nhận phần báo cáo:** ____________________.

**Nhiệm vụ và kết quả:** Hoàn thiện `practice.html` qua PR #2 với 3 bài tính tổng hai số, kiểm tra chẵn/lẻ và tổng từ 1 đến n; có ví dụ, gợi ý và trường hợp biên. Bản kiểm tra đã đối chiếu 10 trường hợp tính toán theo gợi ý; đây không phải kết quả chạy một chương trình lời giải hoàn chỉnh do trang chỉ cung cấp gợi ý. Đã approve PR #4; có [transcript Git](evidence/git-truc.txt).

**Phần revert:** Tạo commit thường [`2c6a1cb`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2c6a1cbaaddb995501f1f160b781233159b45f05), đổi link `practice.html` thành `practice-broken.html` không tồn tại; tích hợp qua PR #8 để người khác thực hành revert. Sau commit `fbc3eb2`, link được khôi phục; file homepage khớp bản trước lỗi và trang thực hành trên Pages trả HTTP 200.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, phạm vi bài tập và phần tạo lỗi trong Task 5; minh chứng tại mục 3.5. Kết quả kiểm tra tự động được ghi riêng với việc thành viên tự chạy hoặc kiểm tra trực quan.

### 2.6. Tài nguyên, giới thiệu nhóm, revert và tích hợp

**Người ghi tên xác nhận phần báo cáo:** ____________________.

**Nhiệm vụ và kết quả:** Hoàn thiện `resources.html` với 4 nguồn học và `about.html` với đúng 5 tên/MSSV/GitHub qua PR #5; bổ sung bảng kiểm qua PR #10. Có [transcript Git](evidence/git-nhutanh.txt).

**Phần revert:** Dùng `git revert` đúng commit thường `2c6a1cb`, tạo [`fbc3eb2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fbc3eb2ad2d956942c9222d44434822488414c1a) và tích hợp qua PR #9. Cả hai commit còn trong lịch sử, hai author khác nhau; đối chiếu file xác nhận thay đổi lỗi đã được đảo chính xác.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, phần hoàn tác Task 5 và bảng kiểm tích hợp. Kết quả HTTP/tĩnh trên Pages đã có ở mục 3.6; lượt kiểm tra trực quan 6 trang của thành viên chưa được ghi nhận. Snapshot 10 PR chưa có submitted review của tài khoản `ldnanh2517`; cập nhật link thật sau khi thực hiện review được giao, gồm P15.

## 3. Implementation and Evidence

### 3.1. Task 1 — Repository and Commits

**Work completed:** Repo public `https://github.com/nghiep2405/HOMEWORK-TDTT-GIT`; bootstrap [`e52fe01`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/e52fe01865166e1d4e7ec7f8c2d7de9b70825879) gồm README, CHANGELOG, REPORT, `.gitignore`, `.gitattributes`, `.nojekyll`. Cả 5 thành viên có ít nhất 3 commit phát triển đúng author, đã giữ trong lịch sử `main`.

**Evidence:** Bảng commit mục 2.1; [lịch sử Git](evidence/history.txt); transcript [Nghiệp](evidence/git-nghiep.txt), [Trực](evidence/git-truc.txt), [Nhựt Anh](evidence/git-nhutanh.txt).

**Result:** Đạt về repository và commit. Chưa có transcript clone/config/lệnh Git của Trọng và Vũ trong bộ file hiện tại; lịch sử commit không thay thế minh chứng các thao tác chưa được ghi lại.

### 3.2. Task 2 — Working with Branches

**Work completed:** Mỗi thành viên phát triển và push nhánh tính năng riêng, tích hợp qua PR.

| Thành viên | Nhánh | PR thực tế |
|---|---|---|
| Nguyễn An Nghiệp | `feature/site-foundation` | [#1](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1) — merged |
| Lê Vĩnh Trọng | `feature/learning-roadmap` | [#3](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3) — merged |
| Nguyễn Thiên Vũ | `feature/python-basics` | [#4](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4) — merged |
| Nguyễn Trọng Trực | `feature/practice-exercises` | [#2](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2) — merged |
| Lê Đặng Nhựt Anh | `feature/resources-and-team` | [#5](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5) — merged |

**Evidence:** URL PR, ba commit/người tại mục 2.1 và remote branches trong [history.txt](evidence/history.txt).

**Result:** Đủ 5 feature branches chính; clone/identity có transcript cho 3 người, còn cần Trọng/Vũ bổ sung nguồn thật nếu có.

### 3.3. Task 3 — Pull Requests and Reviews

**Work completed:** 10 PR đã merge; 6 PR có submitted review. Các PR tính năng và bài conflict/revert đều giữ commit gốc bằng merge commit.

| Mã kế hoạch | PR GitHub | Tác giả | Submitted review thực tế | Trạng thái |
|---|---|---|---|---|
| P01 | [#1](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1) | nghiep2405 | [levinhtrong2605-blue: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096962591); [levinhtrong2605-blue: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096978047); [levinhtrong2605-blue: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096996234) | Merged |
| P04 | [#2](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2) | nguyentrongtruc22-ship-it | [nghiep2405: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2#pullrequestreview-6097342925) | Merged |
| P02 | [#3](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3) | levinhtrong2605-blue | [nguyenthienvu9565: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3#pullrequestreview-6097409720) | Merged |
| P03 | [#4](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4) | nguyenthienvu9565 | [nguyentrongtruc22-ship-it: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4#pullrequestreview-6097968918) | Merged |
| P05 | [#5](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5) | ldnanh2517 | [nghiep2405: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5#pullrequestreview-6100612108) | Merged |
| P07 | [#6](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/6) | nguyenthienvu9565 | [nghiep2405: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/6#pullrequestreview-6102363286) | Merged |
| P06 | [#7](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/7) | levinhtrong2605-blue | Không có submitted review | Merged |
| P08 | [#8](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/8) | nguyentrongtruc22-ship-it | Không có submitted review | Merged |
| P09 | [#9](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/9) | ldnanh2517 | Không có submitted review | Merged |
| Bổ sung bảng kiểm | [#10](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/10) | ldnanh2517 | Không có submitted review | Merged |

**Evidence:** Link PR/review trong bảng; [snapshot GitHub API](evidence/github-audit.json).

**Result:** Vượt mức tối thiểu 4 PR merge và 3 PR được review. Phân công review thực tế có khác kế hoạch: Nghiệp approve B (#6), A (#7) chưa có submitted review; Nhựt Anh cần hoàn thành mục tiêu review cá nhân. Chưa có ảnh `pr-review.png`; có thể chụp PR #1 với trạng thái Merged và approval của Trọng.

### 3.4. Task 4 — Merge Conflict

**Work completed:** Trọng và Vũ cùng xuất phát từ [`a05f957`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a05f957a5baa4bf1dd67cf132bfc8e551a2a9c1c), sửa cùng dòng `<h1>` theo hai hướng. Nhánh A [`a93a37a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a93a37a0499a3fe70774a0ff8d925f024dc0f482) được merge qua PR #7 trước. Vũ merge `origin/main` vào B [`fc22e96`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fc22e9672113b9cb38d5693182a0c3a555c9c47b), xử lý conflict tại [`5f8eba0`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5f8eba0f147447f1f4f9e3371526aa8bba82813d) rồi tích hợp qua PR #6.

**Evidence:** [Output và SHA conflict](evidence/conflict/conflict.txt); hai ảnh dưới đây. Tiêu đề cuối là “StudyHub — Cẩm nang Tư duy tính toán và Python”.

![Conflict trước xử lý](images/conflict-before.jpg)

![Sau khi tạo merge commit giải quyết conflict](images/conflict-after.jpg)

**Result:** Hai tác giả, cùng nền, conflict thật và merge giải quyết đều có minh chứng; mã website hiện tại không còn marker conflict.

### 3.5. Task 5 — Reverting a Commit

**Work completed:** Trực đổi link `practice.html` thành `practice-broken.html` tại [`2c6a1cb`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2c6a1cbaaddb995501f1f160b781233159b45f05), merge qua PR #8. Nhựt Anh dùng `git revert` đúng commit thường, tạo [`fbc3eb2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fbc3eb2ad2d956942c9222d44434822488414c1a) và merge qua PR #9. Đây là tên file lỗi thực tế, khác ví dụ `practise.html` trong kế hoạch.

**Evidence:** [Output hai commit và kết quả đối chiếu](evidence/revert.txt); [PR lỗi](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/8), [PR revert](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/9).

**Result:** Cả hai commit còn trong `main`; `index.html` sau revert khớp từng byte với bản trước lỗi và với bản `main` được kiểm tra. Link đã trở lại `practice.html`; trang thực hành trên Pages trả HTTP 200.

### 3.6. Task 6 — Deployment and Release

**Work completed:** Xuất bản từ `main` và `/(root)` với `.nojekyll`. Workflow [pages build and deployment](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46264259909) thành công lúc **29/11/2026 19:49:49 UTC+7**, SHA `19b2fc0e54b8f776eb21be6f8c857a673e0bff93`. Cả 6 HTML và CSS trả HTTP 200, nội dung khớp mã nguồn local.

**Evidence:** [Kết quả HTTP/nội dung](evidence/pages-check.json), [deployment và SHA](evidence/github-audit.json), ảnh ghép dưới đây gồm lượt chạy thành công và homepage trên URL công khai. Một ảnh ghép được dùng cho cả hai nội dung minh chứng, không tạo hai bản trùng nhau.

![Deployment thành công và homepage công khai](images/deploy.png)

**Result:** Đã triển khai và kiểm tra bản website hiện tại. **Chưa tạo tag `v1.0.0`**; phần release chỉ hoàn tất sau khi P14 được review/merge, deployment tương ứng thành công và tag đã push. P15 sẽ bổ sung output tag cùng SHA thực tế.

### 3.7. Task 7 — Project Report

**Work completed:** Báo cáo có ba phần Project Overview, Team Contributions, Implementation and Evidence; đã tổng hợp nhiệm vụ, kết quả và SHA/PR/review/deployment thật. README liên kết trực tiếp tới báo cáo.

**Evidence:** File này và [history.txt](evidence/history.txt). Snapshot lịch sử hiện chỉ có bootstrap sửa REPORT; việc đã điền nội dung hoặc ô tên trong bản nháp chưa được tính là commit báo cáo đã hoàn tất.

**Result:** Nội dung từng nhiệm vụ đã điền sẵn tại mục 2.2–2.6. Theo thống nhất mới của nhóm, các lượt xác nhận báo cáo cá nhân trước đây mang mã P10–P13 được cập nhật trực tiếp trên `main`, không tạo nhánh hay PR báo cáo riêng. Các PR tính năng/conflict/revert đã thực hiện vẫn được giữ đúng lịch sử.

#### 3.7.1. Cách từng người xác nhận báo cáo

1. Nghiệp commit/push bản tổng hợp này lên `main` trước. Các thành viên còn lại thực hiện tuần tự để tránh ghi đè cùng một file.
2. Mỗi người đăng nhập GitHub của mình, mở `docs/REPORT.md` trên `main`, đọc phần nhiệm vụ được giao và đối chiếu minh chứng. Chỉnh lại nội dung nếu có điểm khác thực tế hoặc có kết quả kiểm tra mới.
3. Điền họ tên vào đúng ô **Người ghi tên xác nhận phần báo cáo**; chọn **Commit changes → Commit directly to the main branch**. Mỗi người tự tạo commit bằng tài khoản/identity của mình.
4. Người tiếp theo tải lại bản `main` mới nhất rồi mới chỉnh. Sau cùng, đối chiếu lịch sử REPORT để ghi nhận các commit báo cáo thật.

| Lượt xác nhận | Mục cần điền tên | Nhiệm vụ đã điền trước | Minh chứng cần đối chiếu |
|---|---|---|---|
| Nghiệp | 2.2 — đã điền Nguyễn An Nghiệp | Nền tảng, homepage, Task 1/3/6/7 và tổng hợp | PR #1/#2/#5/#6, transcript, deployment và bảng kiểm |
| Trọng | 2.3 — để trống tên | Roadmap, Task 2 và conflict A | Ba commit roadmap, PR #3/#7, review PR #1, SHA nền/A |
| Vũ | 2.4 — đã điền Nguyễn Thiên  | Python và giải quyết Task 4 | Ba commit Python, PR #4/#6, review PR #3, SHA B/merge và ảnh conflict |
| Trực | 2.5 — để trống tên | Bài tập và tạo lỗi Task 5 | Ba commit bài tập, PR #2/#8, review PR #4, SHA lỗi và link sau revert |
| Nhựt Anh | 2.6 — để trống tên | Tài nguyên, nhóm, revert và tích hợp | PR #5/#9/#10, SHA revert, bảng kiểm và review mới nếu đã thực hiện |

#### 3.7.2. Minh chứng còn cần bổ sung

- Trọng/Vũ: bổ sung transcript gốc thành `docs/evidence/git-trong.txt` và `git-vu.txt` nếu còn; nếu không có, giữ rõ giới hạn minh chứng. Không suy ra output clone/config từ commit.
- Nghiệp: chụp PR #1 có trạng thái Merged và approval của Trọng, lưu `docs/images/pr-review.png`, rồi chèn ảnh vào Task 3.
- Nhựt Anh: bổ sung kết quả tự kiểm tra trực quan 6 trang và URL submitted review sau khi thực hiện. Việc điền tên không thay đổi trạng thái các thao tác chưa có minh chứng.

#### 3.7.3. Chuẩn bị release và minh chứng sau tag

1. Sau các lượt commit báo cáo cá nhân trên `main`, Nghiệp cập nhật `history.txt`, bảng PR/review và các trạng thái còn chờ theo kết quả thật.
2. Chuẩn bị P14: chốt phần Nghiệp, README, REPORT và chuyển nội dung phù hợp từ `Unreleased` sang `[1.0.0]` với ngày phát hành thực tế. Trực review P14 trước khi tích hợp.
3. Đợi deployment của SHA đã chốt thành công và kiểm tra website, rồi mới tạo annotated tag `v1.0.0` và push.
4. P15 ghi output push tag, SHA và deployment thực tế, cập nhật Task 6; Nhựt Anh review. Giữ tag ở SHA phát hành, các minh chứng bổ sung sau tag chỉ cập nhật tài liệu trên `main`.

### 3.8. Đối chiếu trước khi chốt release

| Hạng mục | Trạng thái |
|---|---|
| 6 trang; navigation; CSS; ví dụ Python | Đạt kiểm tra HTTP/tĩnh trên bản đã deploy |
| 3 commit phát triển/người; 5 feature branches | Đạt |
| Ít nhất 4 PR merge và 3 PR được review | Đạt: 10 PR merge, 6 PR có submitted review |
| Conflict và revert của các tác giả khác nhau | Đạt, có SHA và minh chứng |
| Submitted review của Nhựt Anh | Chưa có trong snapshot; thực hiện ở PR được giao tiếp theo |
| Transcript Trọng/Vũ | Chưa có trong bộ minh chứng hiện tại |
| Ảnh PR có review và merged | Cần chụp PR #1; có URL approval thật trong bảng |
| Đóng góp REPORT bằng commit riêng của từng người | Chờ thực hiện |
| P14, annotated tag `v1.0.0`, P15 | Chờ sau các lượt commit xác nhận báo cáo trên main |

Bảng [acceptance-checklist.md](evidence/acceptance-checklist.md) mô tả đúng phạm vi kiểm tra HTTP/tĩnh; không suy diễn thành kiểm thử trực quan của từng thành viên. Sau các commit tài liệu, cập nhật snapshot lịch sử khi chốt bản nộp; không di chuyển tag để thêm minh chứng sau phát hành.
