# Báo cáo Homework 07 — Git & GitHub

**Dự án:** StudyHub — Cẩm nang Tư duy tính toán và Python cơ bản.
**Cập nhật:** 29/11/2026; main đã đồng bộ tại `2f962a2`.
**Trạng thái:** Website đã triển khai; đang hoàn thiện báo cáo và chuẩn bị release. Chưa có tag `v1.0.0`.

Đây là bản tổng hợp từ Git, GitHub và kiểm tra website thật. Nhiệm vụ, minh chứng và tên đã được tổng hợp đầy đủ. Các commit REPORT thực tế được liệt kê ở mục 3.7; việc điền tên trong bản tổng hợp không được tính thành commit của người khác. Các PR được dẫn bằng số và URL GitHub thực tế.

## 1. Project Overview

### 1.1. Sản phẩm và công nghệ

StudyHub gồm 6 trang HTML tiếng Việt, một file CSS chung, không có backend hoặc bước build. Sinh viên có thể đọc lộ trình, học Python qua ví dụ và tự giải bài tập. Git/GitHub được dùng để quản lý commit, branch, PR, review, conflict, revert và phát hành.

- [Repository](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT) · [Website](https://nghiep2405.github.io/HOMEWORK-TDTT-GIT/) · [README](../README.md) · [CHANGELOG](../CHANGELOG.md).
- [Deployment main gần nhất](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46272108565) tại SHA `2f962a28cb8404f9c019d93a9bbdd00a545f1fe3`; mã HTML/CSS không đổi so với bản kiểm tra ban đầu `19b2fc0`.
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

**Phần báo cáo phụ trách:** Tổng quan, bảng đóng góp, Task 1/3/6/7, lịch sử Git, minh chứng deploy và tổng hợp nghiệm thu.

### 2.3. Lộ trình học và nhánh conflict A

**Người ghi tên xác nhận phần báo cáo:** Lê Vĩnh Trọng.

**Nhiệm vụ và kết quả:** Hoàn thiện `roadmap.html` qua PR #3 với 5 bước học: tư duy tính toán, thuật toán, Python, điều kiện/vòng lặp và thực hành. Mỗi bước có gợi ý; các liên kết tới Python, bài tập và anchor `python.html#loops` có đích hợp lệ trong bản kiểm tra. Đã approve PR #1.

**Phần conflict:** Tạo heading A “StudyHub — Học Python từng bước” tại [`a93a37a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a93a37a0499a3fe70774a0ff8d925f024dc0f482) từ nền chung `a05f957`; PR #7 được merge trước nhánh B. Đây là thay đổi có chủ đích để thực hành conflict.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, Task 2 và phần tạo A trong Task 4; ba commit tại mục 2.1, PR #3/#7 và review PR #1. Transcript của Trọng chưa có trong bộ file hiện tại; bổ sung nguồn gốc nếu còn.

### 2.4. Python cơ bản và giải quyết conflict

**Người ghi tên xác nhận phần báo cáo:** Nguyễn Thiên Vũ.

**Nhiệm vụ và kết quả:** Hoàn thiện biến, điều kiện và vòng lặp trong `python.html` qua PR #4, gồm code, output và anchor `loops`; approve PR #3. Kiểm tra tự động chạy trực tiếp ba đoạn code trong trang cho kết quả khớp: thông tin môn học, xếp loại Khá và tổng từ 1 đến 5 bằng 15.

**Phần conflict:** Tạo heading B “StudyHub — Bắt đầu hành trình lập trình” tại [`fc22e96`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fc22e9672113b9cb38d5693182a0c3a555c9c47b) từ cùng nền `a05f957`. Sau khi A merge, `git merge origin/main` phát sinh conflict trong `<h1>`; sửa về tiêu đề thống nhất và tạo merge commit [`5f8eba0`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5f8eba0f147447f1f4f9e3371526aa8bba82813d), tích hợp qua PR #6. Có ảnh trước/sau và output tại mục 3.4.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, ví dụ Python và diễn biến xử lý Task 4. [Transcript của Vũ](evidence/git-vu.txt) đã được bổ sung trong commit [`0199ba5`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/0199ba5cb2ff12a5609c4aa8d8124513151615d4) của Trực; Vũ có commit REPORT riêng [`2f962a2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2f962a28cb8404f9c019d93a9bbdd00a545f1fe3).

### 2.5. Bài tập và commit lỗi navigation

**Người ghi tên xác nhận phần báo cáo:** Nguyễn Trọng Trực.

**Nhiệm vụ và kết quả:** Hoàn thiện `practice.html` qua PR #2 với 3 bài tính tổng hai số, kiểm tra chẵn/lẻ và tổng từ 1 đến n; có ví dụ, gợi ý và trường hợp biên. Bản kiểm tra đã đối chiếu 10 trường hợp tính toán theo gợi ý; đây không phải kết quả chạy một chương trình lời giải hoàn chỉnh do trang chỉ cung cấp gợi ý. Đã approve PR #4; có [transcript Git](evidence/git-truc.txt).

**Phần revert:** Tạo commit thường [`2c6a1cb`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2c6a1cbaaddb995501f1f160b781233159b45f05), đổi link `practice.html` thành `practice-broken.html` không tồn tại; tích hợp qua PR #8 để người khác thực hành revert. Sau commit `fbc3eb2`, link được khôi phục; file homepage khớp bản trước lỗi và trang thực hành trên Pages trả HTTP 200.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, phạm vi bài tập và phần tạo lỗi trong Task 5; minh chứng tại mục 3.5. Kết quả kiểm tra tự động được ghi riêng với việc thành viên tự chạy hoặc kiểm tra trực quan.

### 2.6. Tài nguyên, giới thiệu nhóm, revert và tích hợp

**Người ghi tên xác nhận phần báo cáo:** Lê Đặng Nhựt Anh.

**Nhiệm vụ và kết quả:** Hoàn thiện `resources.html` với 4 nguồn học và `about.html` với đúng 5 tên/MSSV/GitHub qua PR #5; bổ sung bảng kiểm qua PR #10. Có [transcript Git](evidence/git-nhutanh.txt).

**Phần revert:** Dùng `git revert` đúng commit thường `2c6a1cb`, tạo [`fbc3eb2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fbc3eb2ad2d956942c9222d44434822488414c1a) và tích hợp qua PR #9. Cả hai commit còn trong lịch sử, hai author khác nhau; đối chiếu file xác nhận thay đổi lỗi đã được đảo chính xác.

**Phần báo cáo xác nhận:** Đóng góp cá nhân, phần hoàn tác Task 5 và bảng kiểm tích hợp. Kết quả HTTP/tĩnh trên Pages đã có ở mục 3.6; lượt kiểm tra trực quan 6 trang của thành viên chưa được ghi nhận. Snapshot 10 PR chưa có submitted review của tài khoản `ldnanh2517`; trạng thái review được ghi theo snapshot API thực tế.

## 3. Implementation and Evidence

### 3.1. Task 1 — Repository and Commits

**Work completed:** Repo public `https://github.com/nghiep2405/HOMEWORK-TDTT-GIT`; bootstrap [`e52fe01`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/e52fe01865166e1d4e7ec7f8c2d7de9b70825879) gồm README, CHANGELOG, REPORT, `.gitignore`, `.gitattributes`, `.nojekyll`. Cả 5 thành viên có ít nhất 3 commit phát triển đúng author, đã giữ trong lịch sử `main`.

**Evidence:** Bảng commit mục 2.1; [lịch sử Git](evidence/history.txt); transcript [Nghiệp](evidence/git-nghiep.txt), [Vũ](evidence/git-vu.txt), [Trực](evidence/git-truc.txt), [Nhựt Anh](evidence/git-nhutanh.txt).

**Result:** Đạt về repository và commit. Chưa có transcript clone/config/lệnh Git của Trọng trong bộ file hiện tại; lịch sử commit không thay thế minh chứng các thao tác chưa được ghi lại.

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

**Result:** Đủ 5 feature branches chính; clone/identity có transcript cho 4 người, còn cần Trọng bổ sung nguồn thật nếu có.

### 3.3. Task 3 — Pull Requests and Reviews

**Work completed:** 10 PR đã merge; 6 PR có submitted review. Các PR tính năng và bài conflict/revert đều giữ commit gốc bằng merge commit.

| PR GitHub | Tác giả | Submitted review thực tế | Trạng thái |
|---|---|---|---|
| [#1](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1) | nghiep2405 | [levinhtrong2605-blue: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096962591); [levinhtrong2605-blue: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096978047); [levinhtrong2605-blue: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/1#pullrequestreview-6096996234) | Merged |
| [#2](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2) | nguyentrongtruc22-ship-it | [nghiep2405: COMMENTED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/2#pullrequestreview-6097342925) | Merged |
| [#3](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3) | levinhtrong2605-blue | [nguyenthienvu9565: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/3#pullrequestreview-6097409720) | Merged |
| [#4](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4) | nguyenthienvu9565 | [nguyentrongtruc22-ship-it: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/4#pullrequestreview-6097968918) | Merged |
| [#5](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5) | ldnanh2517 | [nghiep2405: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/5#pullrequestreview-6100612108) | Merged |
| [#6](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/6) | nguyenthienvu9565 | [nghiep2405: APPROVED](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/6#pullrequestreview-6102363286) | Merged |
| [#7](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/7) | levinhtrong2605-blue | Không có submitted review | Merged |
| [#8](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/8) | nguyentrongtruc22-ship-it | Không có submitted review | Merged |
| [#9](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/9) | ldnanh2517 | Không có submitted review | Merged |
| [#10](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/10) | ldnanh2517 | Không có submitted review | Merged |

**Evidence:** Link PR/review trong bảng; [snapshot GitHub API](evidence/github-audit.json).

**Result:** Vượt mức tối thiểu 4 PR merge và 3 PR được review. Nghiệp approve B (#6), A (#7) chưa có submitted review. Snapshot chưa ghi nhận submitted review của Nhựt Anh; ảnh `pr-review.png` chưa có trong bộ file, các URL review thật đã được dẫn ở bảng trên.

### 3.4. Task 4 — Merge Conflict

**Work completed:** Trọng và Vũ cùng xuất phát từ [`a05f957`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a05f957a5baa4bf1dd67cf132bfc8e551a2a9c1c), sửa cùng dòng `<h1>` theo hai hướng. Nhánh A [`a93a37a`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/a93a37a0499a3fe70774a0ff8d925f024dc0f482) được merge qua PR #7 trước. Vũ merge `origin/main` vào B [`fc22e96`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fc22e9672113b9cb38d5693182a0c3a555c9c47b), xử lý conflict tại [`5f8eba0`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/5f8eba0f147447f1f4f9e3371526aa8bba82813d) rồi tích hợp qua PR #6.

**Evidence:** [Output và SHA conflict](evidence/conflict/conflict.txt); hai ảnh dưới đây. Tiêu đề cuối là “StudyHub — Cẩm nang Tư duy tính toán và Python”.

![Conflict trước xử lý](images/conflict-before.jpg)

![Sau khi tạo merge commit giải quyết conflict](images/conflict-after.jpg)

**Result:** Hai tác giả, cùng nền, conflict thật và merge giải quyết đều có minh chứng; mã website hiện tại không còn marker conflict.

### 3.5. Task 5 — Reverting a Commit

**Work completed:** Trực đổi link `practice.html` thành `practice-broken.html` tại [`2c6a1cb`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2c6a1cbaaddb995501f1f160b781233159b45f05), merge qua PR #8. Nhựt Anh dùng `git revert` đúng commit thường, tạo [`fbc3eb2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/fbc3eb2ad2d956942c9222d44434822488414c1a) và merge qua PR #9. Đây là tên file lỗi ghi nhận trong commit thực tế.

**Evidence:** [Output hai commit và kết quả đối chiếu](evidence/revert.txt); [PR lỗi](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/8), [PR revert](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/pull/9).

**Result:** Cả hai commit còn trong `main`; `index.html` sau revert khớp từng byte với bản trước lỗi và với bản `main` được kiểm tra. Link đã trở lại `practice.html`; trang thực hành trên Pages trả HTTP 200.

### 3.6. Task 6 — Deployment and Release

**Work completed:** Xuất bản từ `main` và `/(root)` với `.nojekyll`. [Deployment đầu tiên](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46264259909) thành công tại `19b2fc0`. [Deployment main gần nhất](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/actions/runs/46272108565) thành công lúc **29/11/2026 21:19:00 UTC+7**, SHA `2f962a28cb8404f9c019d93a9bbdd00a545f1fe3`. Đã kiểm tra lại: cả 6 HTML và CSS trả HTTP 200, nội dung khớp mã nguồn local; mã website không đổi qua các commit báo cáo.

**Evidence:** [Kết quả HTTP/nội dung](evidence/pages-check.json), [deployment và SHA](evidence/github-audit.json), ảnh ghép dưới đây ghi nhận deployment đầu tiên và homepage công khai. Trạng thái deployment mới hơn được chứng minh riêng bằng URL/SHA và snapshot API, không gán ảnh cũ cho lượt chạy mới.

![Deployment thành công và homepage công khai](images/deploy.png)

**Result:** Website đã triển khai và kiểm tra thành công. Tài liệu phát hành được hoàn thiện trực tiếp trên `main`. **Chưa tạo tag `v1.0.0`**; trạng thái tag chỉ được cập nhật sau khi đã tạo và push thật.

### 3.7. Task 7 — Project Report

**Work completed:** Báo cáo có ba phần chính, đầy đủ nhiệm vụ, tên thành viên và SHA/PR/review/deployment thật. Nghiệp đã push bản tổng hợp, sau đó Trực, Nhựt Anh và Vũ có các commit bổ sung trực tiếp trên `main`. Các ô tên còn lại được điền theo phân công, không thay đổi tác giả lịch sử.

**Evidence:** [Lịch sử REPORT trên GitHub](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commits/main/docs/REPORT.md), [history.txt](evidence/history.txt) và bảng commit sau bootstrap:

| Thành viên | Commit REPORT thực tế | Nội dung |
|---|---|---|
| Nguyễn An Nghiệp | [`06b8f00`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/06b8f0077b8a50b937eef844cef4a9ef39f2b2d1) | Tổng hợp REPORT, README, CHANGELOG và minh chứng |
| Nguyễn Trọng Trực | [`0199ba5`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/0199ba5cb2ff12a5609c4aa8d8124513151615d4) | Sửa REPORT và bổ sung transcript của Vũ |
| Lê Đặng Nhựt Anh | [`380fcfe`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/380fcfe8deef5377fd12b1ffe183ecc0fb61d783) | Cập nhật phần xác nhận của mình |
| Nguyễn Thiên Vũ | [`2f962a2`](https://github.com/nghiep2405/HOMEWORK-TDTT-GIT/commit/2f962a28cb8404f9c019d93a9bbdd00a545f1fe3) | Chỉnh phần báo cáo của mình |
| Lê Vĩnh Trọng | Chưa có commit REPORT riêng trong snapshot | Tên và nội dung phần 2.3 được điền trong bản tổng hợp theo phân công |

**Result:** Đã có 4 commit báo cáo sau bootstrap từ 4 tác giả, đạt tối thiểu 3 commit báo cáo. Trọng chưa có commit REPORT riêng trong snapshot; tên được điền bởi người tổng hợp không thay thế commit đó. Các phần báo cáo cá nhân được cập nhật trực tiếp trên `main` theo thống nhất của nhóm.
