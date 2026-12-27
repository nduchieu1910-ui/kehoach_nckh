# A — Trưởng nhóm: hướng dẫn chi tiết từng việc

**Vai trò:** điều phối, thủ tục, đạo đức và dữ liệu thật, thiết kế và phân tích pilot (RQ3), viết và ghép báo cáo, bài báo 1.

**Nguyên tắc riêng của A:** A là người duy nhất giữ bảng nối bí danh với người thật. A duyệt PR code mô phỏng của C và code chẩn đoán của D, để hai người không đọc code của nhau.

Mỗi việc dưới đây có năm phần: **Ý tưởng** (vì sao làm), **Cách làm** (từng bước), **Sản phẩm**, **Xong khi**, **Lỗi hay gặp**.

---

## Tuần 0 (29/12 – 03/01)

### A0.1 Họp rà soát tình trạng thật

**Ý tưởng.** Lịch giả định các nhiệm vụ 1.5–3.4 đã xong, nhưng trên repo mới thấy sản phẩm của 1.4. Nếu cứ lên lịch theo giả định sai, đến tuần 2 cả nhóm mới phát hiện thiếu `items_v1.csv` hay `run_sim.py` thì không còn thời gian sửa.

**Cách làm.**
1. Trước buổi họp, tạo issue "Rà soát tình trạng 29/12" với bảng dưới. Mỗi người tự điền phần của mình.

   | Mã | Việc | Người | Tình trạng (Xong / Dở / Chưa) | Bằng chứng (link file, PR) | Còn thiếu gì | Ước tính giờ còn lại |
   | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
   | 1.5 | Sổ mã Q-matrix | C | | | | |
   | 1.6 | M1, hàm tìm nút gốc | D | | | | |
   | … | (mọi mã từ 1.5 đến 3.7) | | | | | |

2. **Họp 45 phút.** Đi qua từng dòng. Quy tắc: "Xong" phải mở được bằng chứng ngay trong buổi họp, không thì ghi "Dở".
3. Sau họp, A tính tổng giờ còn lại của từng người so với số giờ có trong tuần 0–2 (tuần thi chỉ tính khoảng 6 giờ/tuần). Ai vượt quá thì chuyển việc theo thứ tự:
   - chuyển việc cho người đang rảnh nhất có kỹ năng gần;
   - nếu không ai rảnh, cắt theo mục "Nếu vẫn bị chậm" trong lịch tuần.
4. Sửa lịch tuần và ghi chú thay đổi vào issue.

**Sản phẩm:** issue rà soát đã điền đủ; lịch tuần đã chỉnh (nếu cần).
**Xong khi:** mọi mã có tình trạng kèm bằng chứng; không ai có số giờ còn lại vượt số giờ có.
**Lỗi hay gặp:** chấp nhận "xong 90%". Một việc chỉ có Xong hoặc Dở.

### A0.2 Gửi GVHD danh sách dạng bài (cùng B)

**Ý tưởng.** Lớp dạng bài là thay đổi sau đóng băng `graph-v1`. GVHD duyệt danh sách thì kết quả gắn vai trò và kappa mới có giá trị.

**Cách làm.**
1. Đợi B duyệt xong 9 cảnh báo (B0.1), lấy bản `problem_types_v0.csv` mới nhất.
2. Xuất file Excel cho GVHD dễ đọc, gồm các cột `problem_id`, `name_vi`, `description`, `example`, `source`. Thêm cột `Ý kiến GVHD` với ba lựa chọn: Giữ / Sửa / Bỏ.
3. Email theo khung:
   - **Tiêu đề:** [NCKH CTDL&GT] Xin thầy/cô duyệt danh sách 45 dạng bài cho lớp dạng bài
   - **Đoạn 1:** vì sao thêm lớp dạng bài; trích 2 câu từ Đ3b ("chương để dạy, dạng bài để kiểm tra").
   - **Đoạn 2:** 18 dạng lấy từ slide môn học, 27 dạng do nhóm đề xuất. Xin thầy/cô xem kỹ 27 dạng đề xuất và bổ sung dạng hay gặp trong đề thi cũ.
   - **Đoạn 3:** hạn mong muốn (03/01) và lý do: tuần 1 nhóm phải gắn vai trò.
4. Nếu đến 03/01 chưa có trả lời, nhắn ngắn qua kênh GVHD hay dùng. C và B vẫn gắn vai trò trên bản nháp trong lúc chờ.

**Sản phẩm:** email đã gửi; file Excel trong `docs/gvhd/`.
**Xong khi:** có email trả lời của GVHD (lưu PDF vào `docs/gvhd/`).

### A0.3 Báo cáo tiến độ giữa kỳ (3.6)

**Ý tưởng.** Hội đồng cần thấy kế hoạch được điều chỉnh có lý do, không phải bị trễ.

**Cách làm.**
1. Lấy mẫu báo cáo tiến độ của trường. Nếu trường không có mẫu, dùng khung sau:
   1. Thông tin đề tài.
   2. Nội dung đã thực hiện, theo mã nhiệm vụ, kèm sản phẩm.
   3. Kết quả sơ bộ: RQ1 (bảng mốc của D), RQ2 (nếu E có).
   4. **Điều chỉnh so với thuyết minh**, mỗi điều chỉnh có lý do:
      - Thêm lớp dạng bài: một dạng bài lấy khái niệm từ nhiều chương, và nhiều dạng bài dùng chung một chương. Số liệu: 25/45 dạng bắc qua ≥ 2 chương; 44 khái niệm dùng chung.
      - M2 chạy theo cụm dạng bài thay vì theo chương: các khái niệm cùng được kiểm tra trong một dạng bài phải nằm cùng một mô hình.
      - Cắt RQ4 và rút pilot còn 7 ngày: hạn nộp thực tế là 28/02.
   5. Rủi ro và cách xử lý (lấy từ mục "Chưa kiểm chứng" của lịch tuần).
   6. Kế hoạch đến khi nộp: dán bảng tổng của lịch tuần.
2. Gửi bản nháp cho nhóm đọc chéo trước 03/01.

**Sản phẩm:** `report/bao-cao-tien-do.docx`.
**Lỗi hay gặp:** viết "đang hoàn thiện" mà không có số liệu. Mỗi mục "đã làm" cần một con số hoặc một link.

### A0.4 Hỏi trường các thủ tục còn thiếu

Gửi phòng quản lý khoa học (hoặc người phụ trách NCKH của khoa) **một email gồm 4 câu hỏi**:
1. Quyết định giao đề tài đã ban hành chưa?
2. Đề tài có cần hội đồng đạo đức duyệt phiếu đồng ý không?
3. Báo cáo tổng kết nộp bản cứng hay online, cần mấy bản, GVHD ký trước bao nhiêu ngày?
4. Mẫu báo cáo tổng kết là mẫu nào?

Ghi câu trả lời vào issue "Thủ tục". **Câu trả lời của câu 1 và 2 quyết định đợt khảo sát 1 có chạy được ngày 18/01 hay không.**

---

## Tuần 1 (04/01 – 10/01, thi)

### A1.1 Nộp báo cáo tiến độ
Sửa theo góp ý của nhóm, gửi GVHD ký, nộp trước hạn. Lưu bản đã ký vào `docs/thu-tuc/`.

### A1.2 Gói khảo sát đợt 1

**Ý tưởng.** Đợt 1 cần dữ liệu đủ tốt để làm ba việc: kiểm tra cạnh tiên quyết, chạy chẩn đoán trên dữ liệu thật, và làm hồ sơ chấm mù. Gói khảo sát phải xong trước khi C đưa đề lên ngày 18/01.

**Cách làm.**
1. **Phiếu đồng ý online.** Trang đầu của form, sinh viên phải tích "Tôi đồng ý" mới đi tiếp. Phiếu nêu đủ:
   - mục đích nghiên cứu;
   - phải làm gì: một đề khoảng 50 phút;
   - tham gia tự nguyện, không ảnh hưởng điểm học phần;
   - quyền dừng hoặc rút dữ liệu bất cứ lúc nào, bằng cách gửi bí danh cho A;
   - dữ liệu thu gồm câu trả lời và thời gian làm, không thu tên hay MSSV;
   - nơi lưu trữ, thời hạn lưu, ai được xem;
   - liên hệ của A và GVHD.

   Đối chiếu nội dung với yêu cầu về đồng ý trong Luật Bảo vệ dữ liệu cá nhân (91/2025) mà kế hoạch đã nêu. Nếu trường có mẫu thì dùng mẫu của trường.
2. **Cấp bí danh.**
   - A sinh sẵn 100 mã theo mục 6 của Quy ước chung:
     ```python
     import secrets
     ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"   # bỏ 0 O 1 I
     codes = {"".join(secrets.choice(ALPHABET) for _ in range(6)) for _ in range(120)}
     codes = sorted(codes)[:100]
     ```
   - Mỗi sinh viên đăng ký thì nhận một mã qua tin nhắn riêng.
   - Bảng nối "mã ↔ người" chỉ A giữ.
   - Trong form, sinh viên chỉ nhập mã.
3. **Tin nhắn mời.**
   - Do A, hoặc bạn khác lớp, gửi vào nhóm lớp. **Giảng viên đang dạy lớp không mời**, để sinh viên dễ từ chối.
   - Nội dung gồm:
     - đây là đề tài NCKH sinh viên;
     - làm một đề 50 phút, online, trong khoảng 18–31/01;
     - nhận lại bản chẩn đoán khái niệm còn yếu (đây là lợi ích thật cho sinh viên);
     - tự nguyện;
     - link đăng ký để nhận mã.
4. **Lịch theo dõi.** Mỗi tối, A đếm số bài nộp, ghi vào issue. Mục tiêu: 15 bài vào 24/01, 30 bài vào 31/01.

**Sản phẩm:** phiếu đồng ý, file mã, tin nhắn mời trong `docs/khao-sat-1/`. Bảng nối bí danh nằm ngoài repo.
**Xong khi:** C xác nhận đề đã gắn vào form; một người trong nhóm chạy thử toàn bộ quy trình từ đăng ký đến nộp bài.

---

## Tuần 2 (11/01 – 17/01, thi)

### A2.1 Chương 1 bản cuối và Chương 2 (3.7)

**Ý tưởng.** Viết sớm phần lý thuyết thì tuần 7–8 chỉ còn phải viết kết quả.

**Cách làm.** Viết trong `report/ch1.md` và `report/ch2.md`, dàn ý như sau.

**Chương 1 — Tổng quan:**
1. 1.1 Bối cảnh: lỗ hổng kiến thức gốc trong CTDL&GT.
2. 1.2 Các hướng chẩn đoán: CDM (DINA), KST, knowledge tracing.
3. 1.3 Đồ thị tri thức và Graph-RAG trong giáo dục.
4. 1.4 Khoảng trống nghiên cứu.
5. 1.5 Câu hỏi nghiên cứu RQ1–RQ3 (RQ4 ghi là hướng phát triển).

**Chương 2 — Cơ sở lý thuyết và phương pháp:**
1. 2.1 Định nghĩa lỗ hổng gốc (Đ1).
2. 2.2 Mô hình DINA: tham số s, g; Q-matrix.
3. 2.3 KST: trạng thái tri thức đóng xuống dưới, outer fringe, nút gốc.
4. 2.4 **Đồ thị 2 lớp** (Đ3b):
   - lớp chương;
   - lớp dạng bài;
   - ba vai trò `core`, `variant`, `support`;
   - ba nguyên tắc;
   - hình sơ đồ hai lớp.
5. 2.5 **Chia cụm DINA theo dạng bài:**
   - union-find trên các khái niệm cùng được kiểm tra trong một dạng bài;
   - bảng số trạng thái: K01 có 23 khái niệm, 2^23 = 8.388.608 trạng thái tự do nhưng chỉ 17.272 trạng thái hợp lệ theo đồ thị; nên M2 không chạy trực tiếp được trên K01 còn M3 chạy được.

   D viết mục này.
6. 2.6 BKT: bốn tham số, công thức cập nhật (D cung cấp).
7. 2.7 Graph-RAG: B1, B2, B3 (E cung cấp 1 trang).
8. 2.8 Thiết kế đánh giá RQ1, RQ2, RQ3: chỉ số và kiểm định.

**Mẹo viết:**
- Mỗi khái niệm lý thuyết có một ví dụ lấy từ CTDL&GT, ví dụ "để làm dạng P30 cần C06_01 và một trong các cách duyệt".
- Trích dẫn qua Zotero. Chỉ trích bài đã mở bản gốc.

**Sản phẩm:** `report/ch1.md`, `report/ch2.md`.
**Xong khi:** đã gửi GVHD và ghi ngày gửi.

### A2.2 Kiểm Cổng M3 (17/01)

Mở cuộc họp 30 phút, đi qua checklist Cổng M3 trong kế hoạch (3):
- RQ1 có kết quả cuối;
- RQ2 có kết quả cuối;
- báo cáo tiến độ đã nộp;
- đủ số liệu cho bài báo 1.

Mục nào chưa đạt thì ghi người chịu trách nhiệm, ngày xong mới (không quá 24/01) và việc nào phải lùi. Lưu biên bản vào issue "Cổng M3".

---

## Tuần 3 (18/01 – 24/01)

### A3.1 Mở và theo dõi khảo sát đợt 1
1. Sáng 18/01 gửi tin nhắn mời. Nhắc lại vào 21/01 và 24/01.
2. Mỗi tối đếm bài nộp. Nếu 21/01 dưới 8 bài, nhờ thêm 2 lớp khác học CTDL&GT, qua bạn trong lớp đó.
3. Ai rút lui thì xóa dữ liệu theo bí danh trong vòng 48 giờ, báo C xóa trong file đã làm sạch.

### A3.2 Mời giảng viên chấm mù (4.4)

**Ý tưởng.** Chấm mù kiểm tra hai điều mà mô phỏng không đo được trên dữ liệu thật:
- nguyên nhân gốc mà hệ thống đưa ra có hợp lý với giảng viên không;
- học liệu B3 có tốt hơn B1, B2 không.

**Cách làm.**
1. Mời 2–3 giảng viên dạy CTDL&GT, **không phải GVHD**. Email nêu rõ:
   - chấm 10–15 hồ sơ;
   - mỗi hồ sơ khoảng 5 phút, tổng khoảng 1,5 giờ;
   - nhận hồ sơ ngày 01/02, hạn trả 19/02;
   - có hướng dẫn chấm.
2. Soạn **hướng dẫn chấm 1 trang**:
   - Mức liên quan của học liệu, thang 0–3:
     - 0 = không liên quan;
     - 1 = liên quan chủ đề nhưng không giúp sửa lỗ hổng;
     - 2 = giúp được một phần;
     - 3 = đúng thứ sinh viên cần học.
   - "Nguyên nhân gốc hợp lý", Likert 1–5. Mỗi mức có một câu mô tả.

### A3.3 Bắt đầu gói pilot (4.5)

**Script chia nhóm ngẫu nhiên phân tầng.**

*Ý tưởng:* sinh viên có điểm tiền kiểm gần nhau được ghép thành cặp, rồi bốc thăm trong từng cặp. Hai nhóm vì vậy có phân bố điểm đầu vào gần như nhau, rất quan trọng khi mỗi nhóm chỉ có khoảng 20 người.

```python
# experiments/randomize.py  — B sẽ chạy ngày 15/02, A viết và test trước
import argparse, numpy as np, pandas as pd
p = argparse.ArgumentParser()
p.add_argument("pre_csv"); p.add_argument("out_csv"); p.add_argument("--seed", type=int, default=2027)
a = p.parse_args()
df = pd.read_csv(a.pre_csv)                      # cột: student_id, pre_score
rng = np.random.default_rng(a.seed)
df = df.sample(frac=1, random_state=a.seed)      # xáo trước để hòa điểm không theo thứ tự nhập
df = df.sort_values("pre_score", kind="stable").reset_index(drop=True)
groups = []
for i in range(0, len(df), 2):
    pair = ["intervention", "control"]
    rng.shuffle(pair)
    groups.extend(pair[: len(df.iloc[i:i+2])])   # người lẻ cuối cùng nhận ngẫu nhiên
df["group"] = groups
df.to_csv(a.out_csv, index=False)
print(df.groupby("group")["pre_score"].describe())
```

Test với 41 sinh viên giả:
- chênh lệch số người giữa hai nhóm ≤ 1;
- chênh lệch điểm trung bình nhỏ;
- chạy lại cùng seed ra đúng kết quả cũ.

**SUS tiếng Việt.**
1. A dịch xuôi 10 câu SUS gốc.
2. Một người ngoài nhóm, giỏi tiếng Anh và chưa xem bản gốc, dịch ngược sang tiếng Anh.
3. So hai bản tiếng Anh, sửa câu nào lệch nghĩa.
4. Thử với 3–5 sinh viên: hỏi họ hiểu từng câu thế nào.

---

## Tuần 4 (25/01 – 31/01)

### A4.1 Đóng khảo sát đợt 1
- Đóng form lúc 23:59 ngày 31/01. Dưới 30 bài thì gia hạn đến 03/02 và báo C, D.
- Ghi tỉ lệ: số người đăng ký, số người nộp, số bài hợp lệ (C báo sau khi làm sạch).

### A4.2 Xong gói pilot
Gói pilot gồm 6 phần:
1. **Đề A/B** — B và C làm.
2. **Script chia nhóm** — đã test ở tuần 3.
3. **SUS tiếng Việt** — đã qua dịch ngược và thử với sinh viên.
4. **Câu hỏi phụ:**
   - 2–3 câu TAM về độ hữu ích, ví dụ "Hệ thống giúp tôi biết mình cần học lại phần nào", thang 1–5;
   - 2 câu hỏi mở: "Điều bạn thấy hữu ích nhất" và "Điều cần sửa nhất".
5. **Kế hoạch phân tích khai báo trước** (`docs/pilot/ke-hoach-phan-tich.md`), viết **trước khi** có dữ liệu. Nội dung:
   - biến kết quả chính: điểm hậu kiểm;
   - phân tích chính: ANCOVA có kiểm soát điểm tiền kiểm;
   - phân tích độ nhạy: Mann–Whitney U;
   - phép đo trong từng sinh viên: so mức tăng điểm ở khái niệm từng là lỗ hổng với khái niệm còn lại;
   - tiêu chí đi tiếp: ≥ 70% sinh viên làm hậu kiểm;
   - cách xử lý dữ liệu thiếu: phân tích người có đủ tiền kiểm và hậu kiểm, báo số người bỏ cuộc theo từng nhóm.
6. **Lịch pilot:**
   - 14/02: chốt danh sách;
   - 15/02: tiền kiểm;
   - 16/02: hướng dẫn nhóm can thiệp;
   - 16–22/02: can thiệp;
   - 23/02: hậu kiểm và khảo sát.

### A4.3 Mời giảng viên coi thi
Mời giảng viên ngoài nhóm coi tiền kiểm (15/02) và hậu kiểm (23/02). Nếu làm online, mời giám sát qua video. Đặt phòng hoặc tạo link họp.

---

## Tuần 5 (01/02 – 07/02, Tết)

### A5.1 Gửi hồ sơ chấm mù

**Cách làm.**
1. Nhận từ D và E 10–15 hồ sơ. Mỗi hồ sơ gồm:
   - bí danh;
   - kết quả chẩn đoán (khái niệm yếu, nút gốc, dấu vết bằng chứng);
   - top-5 học liệu của từng hệ B1, B2, B3.
2. **Làm mù:** với mỗi hồ sơ, xáo thứ tự ba hệ bằng seed riêng, gắn nhãn trung tính X/Y/Z. Bảng khóa "hồ sơ – nhãn – hệ" A giữ riêng, giảng viên không thấy.
   ```python
   rng = np.random.default_rng(2027 + profile_index)
   order = rng.permutation(["B1", "B2", "B3"])  # X=order[0], Y=order[1], Z=order[2]
   ```
3. Gửi mỗi giảng viên một file Excel gồm:
   - mỗi hồ sơ một sheet;
   - cột điểm 0–3 cho từng học liệu;
   - ô Likert cho nguyên nhân gốc.

### A5.2 Bài báo 1 (4.6) — cùng D

**Ý tưởng.** Bài báo chỉ dùng kết quả không phụ thuộc pilot: đồ thị 2 lớp, Q-matrix kèm kappa, RQ1 mô phỏng, và mô tả dữ liệu thật đợt 1 nếu có.

**Cách làm.**
1. Chọn nơi nộp ngay từ tuần 3 (tạp chí của trường hoặc kỷ yếu hội nghị sinh viên có ISBN). Tải hướng dẫn tác giả, đọc 2 bài mẫu để lấy cấu trúc và độ dài.
2. Cấu trúc IMRaD:
   - **Giới thiệu:** vấn đề, khoảng trống, đóng góp, liệt kê 3 đóng góp.
   - **Phương pháp:**
     - đồ thị 2 lớp và quy trình gắn vai trò (B viết nháp);
     - chẩn đoán M1, M2 theo cụm, M3 (D viết);
     - thiết kế mô phỏng.
   - **Kết quả:**
     - bảng Root-F1 theo s, g;
     - hình so sánh M1 và M3;
     - bảng kappa.
   - **Thảo luận:** hạn chế (dữ liệu mô phỏng, một môn học).
3. A viết Giới thiệu và Thảo luận, D viết Phương pháp và Kết quả. Ngày 07/02 đổi bản cho nhau đọc.

### A5.3 Mở đầu báo cáo
Viết `report/mo-dau.md`: lý do chọn đề tài, mục tiêu, đối tượng và phạm vi, phương pháp, đóng góp, cấu trúc báo cáo. Khoảng 2–3 trang.

---

## Tuần 6 (08/02 – 14/02, Tết)

### A6.1 Nộp bài báo 1
- Ngày 10/02: gửi GVHD đọc. Ngày 13/02: nộp.
- Lưu email hoặc ảnh xác nhận vào `docs/bai-bao-1/`.

### A6.2 Tuyển sinh viên pilot online

**Ý tưởng.** Tuyển và ký phiếu đồng ý trước để ngày 15/02 làm tiền kiểm ngay.

**Cách làm.**
1. Phiếu đồng ý pilot (dựa trên phiếu đợt 1) thêm các ý:
   - sinh viên được chia ngẫu nhiên vào một trong hai nhóm;
   - nhóm đối chứng được dùng hệ thống sau ngày 23/02;
   - pilot gồm 2 bài kiểm tra và 7 ngày dùng hệ thống, khoảng 20–30 phút mỗi ngày.
2. **Người đã làm đợt 1 được tham gia pilot**, nhưng giữ nguyên bí danh cũ để nối dữ liệu.
3. Mục tiêu 40–60 người. Ngày 14/02 chốt danh sách, gửi lịch tiền kiểm.
4. Gửi GVHD duyệt gói pilot (A4.2) trước 12/02.

### A6.3 Kiểm Cổng M4 (14/02)
Checklist:
- demo `v1.0` đã tag và khóa (E);
- RQ4 đã ghi là cắt hoặc có bản tối thiểu (B);
- bài báo 1 đã nộp;
- gói pilot đã được duyệt;
- danh sách pilot đã chốt;
- bản nháp báo cáo đã được ghép (B).

---

## Tuần 7 (15/02 – 21/02)

### A7.1 Tiền kiểm và chia nhóm
1. Ngày 15/02, sinh viên làm đề tiền kiểm. Một nửa làm đề A, một nửa làm đề B, chia theo thứ tự bí danh xen kẽ. Hậu kiểm đổi đề, để không ai làm lại đúng đề cũ.
2. C chấm và nhập điểm, gửi B trước 15h. B chạy `randomize.py`, gửi danh sách nhóm cho A và E.
3. Tối 15/02, A nhắn từng sinh viên nhóm của mình. Nhóm đối chứng được dặn "học như bình thường, sẽ được dùng hệ thống sau 23/02".

### A7.2 Hướng dẫn nhóm can thiệp (16/02)
Buổi online 20 phút:
- cách đăng nhập bằng bí danh;
- làm đề chẩn đoán trong hệ thống;
- đọc kết quả;
- đi theo lộ trình;
- yêu cầu tối thiểu: mỗi ngày một phiên 20 phút;
- cách báo lỗi (một nhóm chat riêng, E trực).

### A7.3 Gửi GVHD bản nháp báo cáo đủ (trừ RQ3)
Lấy bản ghép của B, đọc lại một lượt, gửi GVHD ngày 15–16/02 kèm danh sách 3–5 điểm muốn GVHD xem kỹ nhất.

### A7.4 Phân tích chấm mù

```python
import pandas as pd, numpy as np
from scipy.stats import friedmanchisquare, wilcoxon
import krippendorff   # pip install krippendorff, ghim phiên bản

# df: profile, rater, system (B1/B2/B3 sau khi giải mù), rank (1..5), score (0..3)
df["relevant"] = (df["score"] >= 2).astype(int)
p5 = df.groupby(["profile", "system"])["relevant"].mean().unstack()   # Precision@5 mỗi hồ sơ (trung bình qua giảng viên)
print(friedmanchisquare(p5["B1"], p5["B2"], p5["B3"]))
print(wilcoxon(p5["B3"], p5["B2"]))      # hậu kiểm, chỉnh Holm nếu so nhiều cặp
# độ đồng thuận giữa giảng viên: ma trận raters x units
mat = df.pivot_table(index="rater", columns=["profile", "system", "rank"], values="score").values
print(krippendorff.alpha(reliability_data=mat, level_of_measurement="ordinal"))
```

Thêm nDCG@5 (E có sẵn hàm từ RQ2) và trung bình Likert của "nguyên nhân gốc hợp lý".

---

## Tuần 8 (22/02 – 28/02)

### A8.1 Hậu kiểm và khảo sát (23/02)
- Sinh viên làm đề còn lại (đổi đề so với tiền kiểm), rồi làm SUS, TAM và câu hỏi mở.
- Ngay sau đó mở hệ thống cho nhóm đối chứng (E làm).
- Đếm tỉ lệ làm hậu kiểm theo từng nhóm.

### A8.2 Phân tích RQ3 (cùng C, ngày 24/02)

**Ý tưởng.** Chạy đúng notebook C viết sẵn trên dữ liệu giả, theo đúng kế hoạch đã khai báo trước. Không thử thêm kiểm định khác.

```python
import pingouin as pg
# d: student_id, group, pre, post
print(pg.ancova(data=d, dv="post", between="group", covar="pre"))
print(pg.compute_effsize(d.query("group=='intervention'")["post"],
                         d.query("group=='control'")["post"], eftype="hedges"))
print(pg.mwu(d.query("group=='intervention'")["post"], d.query("group=='control'")["post"]))
# SUS: câu lẻ (điểm-1), câu chẵn (5-điểm), tổng x 2.5
```

**Viết kết quả** dạng "ước lượng ± khoảng tin cậy 95%". Gọi đúng tên là **pilot khả thi 7 ngày**. Nếu khoảng tin cậy chứa 0 thì không viết "hệ thống làm tăng điểm".

### A8.3 Viết RQ3, ghép bản cuối, nộp
1. **Ngày 25/02:**
   - viết `report/ch4_rq3.md`;
   - viết phần kết luận và hướng phát triển; hướng phát triển ghi RQ4 Phương pháp tính, pilot dài hơn, nhiều môn hơn.
2. **Bản ẩn danh:** xóa tên sinh viên, giảng viên và trường, để dự giải sau này.
3. **Ngày 26/02:** GVHD ký, nộp. Ngày 27–28/02 để dự phòng.
4. **Danh mục kiểm tra cuối** trong kế hoạch (3): A tích từng dòng, dòng nào thuộc ai thì người đó xác nhận.
