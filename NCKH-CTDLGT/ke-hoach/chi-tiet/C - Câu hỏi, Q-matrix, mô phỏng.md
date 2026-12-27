# C — Câu hỏi, Q-matrix, mô phỏng: hướng dẫn chi tiết từng việc

**Vai trò.** C phụ trách:
- sổ mã;
- gắn vai trò (người gắn chính);
- ngân hàng câu hỏi gắn dạng bài, Q-matrix;
- bộ sinh học viên mô phỏng;
- đề khảo sát và đề pilot, làm sạch dữ liệu thật;
- notebook phân tích RQ3, cùng A.

**Nguyên tắc riêng của C:**
- C viết bộ sinh dữ liệu và **không đọc code chẩn đoán của D**. Hai bên chỉ trao đổi qua định dạng file trong `00 - Quy ước chung.md`, mục 3.
- File `truth_*.csv` (đáp án thật của mô phỏng) chỉ đưa cho script đánh giá, không đưa cho D dùng lúc chẩn đoán.

Mỗi việc có năm phần: **Ý tưởng**, **Cách làm**, **Sản phẩm**, **Xong khi**, **Lỗi hay gặp**.

---

## Tuần 0 (29/12 – 03/01)

### C0.1 Viết mục "Quy tắc vai trò" trong sổ mã (làm đầu tiên, trong 29–30/12)

**Ý tưởng.** B và C phải gắn vai trò theo cùng một bộ quy tắc viết sẵn. Nếu không, kappa thấp chỉ vì hai người hiểu chữ `core` khác nhau.

**Cách làm.** Thêm vào `docs/codebook.md` các mục sau.

1. **Định nghĩa và câu kiểm tra của ba vai trò:**
   - `core`: bỏ khái niệm này thì không giải được bất kỳ biến thể nào của dạng bài.
   - `variant`: mỗi câu hỏi cụ thể chỉ dùng một khái niệm trong nhóm. Một nhóm phải có ít nhất 2 khái niệm.
   - `support`: cần như nền tảng, nhưng câu hỏi không kiểm tra trực tiếp.
2. **Ba ví dụ có sẵn,** lấy từ dạng bài trong slide:
   - một dạng chỉ có `core`;
   - một dạng có nhóm `variant`, ví dụ duyệt đồ thị DFS/BFS;
   - một dạng có `support`.

   Với mỗi ví dụ, giải thích vì sao gắn như vậy.
3. **Năm quy tắc khi phân vân:**
   - Phân vân giữa `core` và `support`: hỏi "sinh viên sai khái niệm này thì có làm sai câu không?". Có thì chọn `core`.
   - Khái niệm chỉ xuất hiện trong đề bài để mô tả bối cảnh: không gắn.
   - Tối đa 4 khái niệm `core` + `variant` mỗi dạng bài.
   - Không gắn khái niệm chỉ vì nó cùng chương với dạng bài.
   - Gắn ở mức khái niệm cụ thể nhất có trong `concepts_v0.csv`.
4. **Cách ghi file:** `data/labels/labels_<người>.csv`, gồm các cột `problem_id,concept_id,role`.

Gửi B đọc trước khi cả hai bắt đầu gắn. B chỉ hỏi chỗ chưa rõ, không góp ý theo kiểu "dạng P30 nên gắn gì".

### C0.2 Gắn vai trò độc lập (người chính)
- Làm theo đúng quy trình B0.3 trong file của B: file rỗng, **không mở bản v0**, tự giải ví dụ, mỗi ngày 15 dạng, ghi giờ.
- Nếu GVHD chưa duyệt danh sách dạng bài thì vẫn gắn trên bản nháp. Dạng nào GVHD sửa thì gắn lại dạng đó.

### C0.3 Gold set đánh giá học liệu (3.3, cùng B) — nếu chưa xong

**Ý tưởng.** Muốn so B1, B2, B3 (RQ2) thì cần "đáp án" về học liệu nào liên quan đến tình huống nào. Gold set được dựng bằng chấm tay độc lập.

**Cách làm.**
1. **Dựng 40–60 tình huống.** Mỗi tình huống gồm:
   - 1–3 khái niệm yếu (có ít nhất một nút gốc);
   - 2–3 câu sinh viên làm sai, lấy từ `items_v1.csv`, theo đúng Q-matrix.

   Phủ đủ 8 chương và các cụm DINA lớn.
2. **Xin E kết quả tìm kiếm.** E chạy B1, B2, B3 cho từng tình huống, gộp top-10 của ba hệ, bỏ trùng, xáo thứ tự, **ẩn tên hệ**.
3. **Chấm độc lập.** B và C chấm mức liên quan từng học liệu theo thang 0–3. Hai người không trao đổi trong lúc chấm.
4. **Tính độ đồng thuận:**
   ```python
   cohen_kappa_score(score_B, score_C, weights="linear")
   ```
5. **Hợp nhất.** Ô lệch 1 điểm lấy trung bình làm tròn xuống. Ô lệch ≥ 2 điểm thì hai người thảo luận.

**Sản phẩm:** `data/gold_set.csv` gồm các cột `case_id,chunk_id,score_B,score_C,score_final`.
**Xong khi:** kappa ≥ 0,61; mỗi tình huống có ít nhất 3 học liệu với điểm ≥ 2.

---

## Tuần 1 (04/01 – 10/01, thi)

### C1.1 Kappa cùng B
Làm theo quy trình B1.1 (`scripts/role_kappa.py`). C ghi lý do cho từng ô lệch, mỗi ô một câu, trước khi gửi GVHD.

### C1.2 Gắn `problem_id` nửa sau câu hỏi, kiểm tra chéo
Làm theo quy trình B1.2: C nhận nửa sau theo `item_id`, rồi hai người kiểm tra chéo 10%.

### C1.3 Đối chiếu Q-matrix với template dạng bài

**Ý tưởng.** Template ghi những khái niệm mà một câu thuộc dạng bài (và variant) **phải** kiểm tra. Q-matrix ghi khái niệm mà câu đó **thật sự** kiểm tra. Hai bảng lệch nhau thì hoặc câu hỏi đặc biệt, hoặc một trong hai bảng sai.

**Cần trước:** `problem_q_template_v1.csv` và `dina_clusters_v1.csv`, do B sinh lại ngay khi GVHD phân xử xong (B1.1 bước 4). Trong lúc chờ, viết và chạy thử script với bản `_v0`.

**Cách làm.** Viết `scripts/compare_q.py`:
```python
import pandas as pd
items = pd.read_csv("data/items_v1.csv").fillna({"variant": ""})
Q = pd.read_csv("data/Q_v1.csv").set_index("item_id")
T = pd.read_csv("data/problem_q_template_v1.csv").fillna({"variant": ""}).set_index(["problem_id", "variant"])
clusters = pd.read_csv("data/dina_clusters_v1.csv").set_index("concept_id")["cluster_id"]
rows = []
for it in items.itertuples():
    q = Q.loc[it.item_id]; t = T.loc[(it.problem_id, it.variant)]
    extra   = [c for c in Q.columns if q[c] == 1 and t[c] == 0]   # Q có, template không
    missing = [c for c in Q.columns if q[c] == 0 and t[c] == 1]   # template có, Q không
    k = {clusters.get(c) for c in Q.columns if q[c] == 1}
    rows.append(dict(item_id=it.item_id, problem_id=it.problem_id, extra=" ".join(extra),
                     missing=" ".join(missing), n_clusters=len(k)))
pd.DataFrame(rows).query("extra != '' or missing != '' or n_clusters > 1").to_csv("data/q_diff.csv", index=False)
```

Xử lý từng dòng trong `q_diff.csv`:

| Trường hợp | Xử lý |
| :---- | :---- |
| `missing` khác rỗng | Đọc lại câu hỏi. Câu thật sự kiểm tra khái niệm đó thì thêm 1 vào Q. Nếu không, có thể câu bị gắn sai dạng bài: sửa `problem_id`. |
| `extra` khác rỗng | Câu kiểm tra thêm khái niệm ngoài dạng bài. Giữ lại nếu đúng, nhưng tổng `core` + `variant` không quá 4. |
| `n_clusters > 1` | **Phải sửa.** M2 chạy theo cụm nên một câu không được kiểm tra khái niệm của hai cụm. Cách sửa: bỏ khái niệm `extra` khỏi Q, hoặc sửa câu hỏi cho hẹp lại. Không sửa được thì báo B: có thể cần thêm khái niệm đó vào dạng bài, khi đó cụm sẽ gộp lại. |

Lưu kết quả thành `data/Q_v1.1.csv`.

**Sản phẩm:** `compare_q.py`, `q_diff.csv` có cột `quyet_dinh`, `Q_v1.1.csv`.
**Xong khi:** 100% câu có `problem_id`; không còn câu nào có `n_clusters > 1`.
**Lỗi hay gặp:** sửa Q cho khớp template mà không đọc lại câu hỏi. Template là gợi ý; câu hỏi thật mới là căn cứ.

---

## Tuần 2 (11/01 – 17/01, thi)

### C2.1 Bộ sinh học viên mô phỏng theo dạng bài (2.5)

**Ý tưởng.** Để biết chẩn đoán có tìm đúng nút gốc không, cần dữ liệu biết trước đáp án. Bộ sinh tạo ra:
1. sinh viên có trạng thái tri thức hợp với đồ thị;
2. câu hỏi sinh theo dạng bài, như đề thật;
3. câu trả lời theo mô hình DINA với tham số s, g.

**Thuật toán** (`sim/generator.py`):

1. **Sinh sinh viên.** Lặp cho từng sinh viên:
   - Chọn số lỗ hổng gốc `k` từ {1, 2, 3}, xác suất {0,5; 0,35; 0,15}.
   - Chọn ngẫu nhiên `k` khái niệm làm lỗ hổng, **chỉ trong các khái niệm có câu kiểm tra**.
   - **Lan xuống:** mọi khái niệm cần một lỗ hổng làm tiên quyết, trực tiếp hoặc gián tiếp, cũng là chưa vững. Quan hệ "cần" lấy từ cặp `(X, Y)` trong `INITIAL_REQUIRES_EDGES`: học X cần vững Y. Nếu Y chưa vững thì X chưa vững.
   - Các khái niệm còn lại là đã vững. Kết quả là trạng thái đóng xuống dưới (đúng giả định của M3).
   - **Nút gốc thật** là lỗ hổng mà mọi tiên quyết của nó đều đã vững. Lỗ hổng nằm dưới một lỗ hổng khác thì không phải nút gốc.
2. **Sinh câu hỏi.**
   - Chọn dạng bài theo tỉ lệ trong blueprint (ma trận đặc tả).
   - Chọn variant đều trong nhóm variant của dạng đó.
   - Dòng Q thật là dòng template `(problem_id, variant)`.
3. **Sinh câu trả lời (DINA).** η = 1 nếu sinh viên vững mọi khái niệm có Q = 1. P(đúng) = 1 − s nếu η = 1, bằng g nếu η = 0. s, g có thể khác nhau theo từng câu, lấy đều trong [s_min, s_max].
4. **Bộ sinh thứ hai** (`--response-model compensatory`), để kiểm tra độ bền khi dữ liệu không theo DINA:
   P(đúng) = g + (1 − s − g) × (tỉ lệ khái niệm cần thiết đã vững).
5. **Làm hỏng dữ liệu** (`sim/corruption.py`). Chỉ Q và đồ thị **đưa cho bộ chẩn đoán** bị làm hỏng; dữ liệu sinh vẫn dùng bản đúng.
   - **Gán sai dạng bài** (mới): với tỉ lệ ρ ∈ {0,05; 0,10}, chọn ngẫu nhiên câu hỏi, đổi `problem_id` sang một dạng bài khác, và thay dòng Q bằng template của dạng mới.
   - Các kiểu làm hỏng cũ của 2.5 (lật ô Q, bỏ hoặc thêm cạnh) giữ nguyên.

**Giao diện dòng lệnh:**
```powershell
python sim/generator.py --n-students 500 --n-items 60 --s 0.1 --g 0.2 --seed 2028 --response-model dina --corrupt-problem 0.05 --out data/sim/run_0001
```
Mỗi lần chạy xuất ra:
- `responses.csv`;
- `Q_observed.csv` (đưa cho D);
- `graph_observed.csv`;
- `truth.csv` (chỉ dùng cho đánh giá);
- `items.csv`;
- `config.json`.

**Test bắt buộc** (`tests/test_generator.py`):
1. Với mọi sinh viên, nếu Y chưa vững thì mọi X cần Y cũng chưa vững.
2. s = g = 0: câu trả lời đúng hoàn toàn khi và chỉ khi η = 1.
3. Với N = 5000, tỉ lệ đúng của nhóm η = 1 nằm trong 1 − s ± 0,02.
4. Cùng seed thì ra đúng cùng một file (so hash).
5. ρ = 0,1 thì khoảng 10% câu có `problem_id` trong `Q_observed` khác bản thật.

**Sản phẩm:** `sim/`, `tests/test_generator.py`, `docs/simulator.md` (mô tả thuật toán; A duyệt PR).
**Lỗi hay gặp:**
- Chọn lỗ hổng trong khái niệm không có câu kiểm tra. Khi đó không có cách nào chẩn đoán được, và chỉ số bị kéo xuống vô lý.
- Quên lưu `config.json`.

### C2.2 Tag `Q_v1.1` (cùng B) và chạy lại RQ1 cùng D
1. B gắn tag. C xác nhận `Q_v1.1.csv` và `CHANGELOG` đã đủ.
2. Chạy lưới mô phỏng: C chạy bộ sinh trên toàn lưới (`experiments/grid.yaml`, D và C thống nhất trước), rồi gửi D thư mục `data/sim/`. D chạy chẩn đoán và đánh giá.

---

## Tuần 3 (18/01 – 24/01)

### C3.1 Đề khảo sát đợt 1

**Ý tưởng.** Một đề 50 phút phải đo được nhiều khái niệm nhất có thể, và mỗi khái niệm có đủ câu để ước lượng. Đề cũng phải phủ mọi cụm DINA, để D chạy được chẩn đoán trên toàn bộ.

**Cách làm.**
1. **Ước lượng số câu.** Câu trắc nghiệm khoảng 1 phút, câu tính toán ngắn khoảng 2–3 phút, nên đề có khoảng 40–50 câu.
2. **Blueprint.** Bảng hai chiều chương × dạng bài.
   - Mỗi khái niệm được kiểm tra có ít nhất 2 câu.
   - Nếu không đủ câu cho cả 59 khái niệm, ưu tiên khái niệm có nhiều khái niệm phụ thuộc (ở gần gốc đồ thị), vì đó là nơi hay có lỗ hổng gốc.
   - Ghi rõ khái niệm nào bị bỏ.
3. **Chọn câu** từ `items_v1.csv`, gắn `form = S`. B soát số câu mỗi khái niệm (B3.2).
4. **Thứ tự câu.** Xếp từ dễ đến khó, xen kẽ chương, để sinh viên không bỏ ngang ở một chương khó.
5. **Đưa lên Google Forms ở chế độ Bài kiểm tra:**
   - **Mở đầu tiêu đề mỗi câu bằng `[I0123]`** để ghép lại với `item_id`;
   - câu hỏi đầu tiên là ô nhập bí danh;
   - không thu email.
6. **Thử trước.** Một bạn ngoài nhóm làm thử, ghi thời gian và câu nào khó hiểu.
7. **Mỗi tối từ 18/01,** tải CSV và kiểm tra:
   - bài làm dưới 10 phút;
   - bài bỏ trống ≥ 50%;
   - bí danh trùng;
   - bí danh không có trong danh sách đã cấp.

   Báo A số bài hợp lệ.

**Sản phẩm:** `docs/khao-sat-1/blueprint.csv`, form đã thử, `items_v1.csv` có `form = S`.
**Xong khi:** form mở đúng 18/01; thời gian làm thử ≤ 55 phút.

---

## Tuần 4 (25/01 – 31/01)

### C4.1 Làm sạch dữ liệu thật

**Ý tưởng.** Quy tắc loại bài phải **viết trước khi nhìn kết quả**, để không loại bài theo cảm tính.

**Cách làm.** Viết `scripts/clean_responses.py`:
1. Đọc file CSV xuất từ Forms, lấy `item_id` từ tiền tố `[Ixxxx]` của tiêu đề cột.
2. So câu trả lời với `answer` để ra cột `correct` (0/1). Câu bỏ trống tính `correct = 0` và đánh dấu thêm `blank = 1`.
3. **Quy tắc loại bài** (ghi sẵn trong `docs/khao-sat-1/quy-tac-loai.md`):
   - tổng thời gian dưới 10 phút;
   - bỏ trống ≥ 50% số câu;
   - bí danh không có trong danh sách;
   - bí danh trùng: giữ bài nộp đầu tiên;
   - sinh viên đã rút lui.
4. Xuất `data/real/responses_survey.csv` theo định dạng dài trong Quy ước chung, `session = survey`.
5. In bảng: số bài nhận, số bài bị loại theo từng lý do, số bài hợp lệ.

**Thống kê câu hỏi** (cần cho Chương 4):
```python
W = long.pivot(index="student_id", columns="item_id", values="correct")
p = W.mean()                                          # độ khó: tỉ lệ đúng từng câu
total = W.sum(axis=1)
r_pb = {i: W[i].corr(total - W[i]) for i in W}        # độ phân biệt: tương quan điểm-biserial đã bỏ chính câu đó
k = W.shape[1]; kr20 = k / (k - 1) * (1 - (p * (1 - p)).sum() / total.var(ddof=1))   # độ tin cậy KR-20
```
- Câu có `p` > 0,95 hoặc < 0,1, hay `r_pb` < 0,1, đưa vào danh sách xem lại.
- Câu có `r_pb` âm thường do sai đáp án. Kiểm tra đáp án trước tiên.

**Sản phẩm:** `clean_responses.py`, `responses_survey.csv` (trong `data/real/`, không commit), `report/khao-sat-1-thong-ke.md`.
**Xong khi:** gửi D, B trước 01/02 (trước 04/02 nếu gia hạn).

### C4.2 Đề A/B pilot (cùng B)
1. Làm theo quy trình B4.2.
2. Khái niệm nào chưa đủ 2 câu mỗi đề thì C soạn thêm. Câu mới phải:
   - gắn `problem_id` và Q theo template;
   - được một người thứ hai (B) duyệt đáp án.
3. Đánh dấu `form = A` hoặc `form = B` trong `items_v1.csv`.

---

## Tuần 5 (01/02 – 07/02, Tết)

### C5.1 Chương 3 — phần câu hỏi và Q-matrix
Viết `report/ch3_items.md`:
1. Quy trình soạn câu hỏi, nguồn câu.
2. Sổ mã: tóm tắt quy tắc Q-matrix và quy tắc vai trò; bản đầy đủ đưa vào phụ lục.
3. Kappa gắn vai trò (cả hai chỉ số) và kappa Q-matrix (nếu có từ 1.5).
4. Bảng phủ blueprint: chương × dạng bài, có số câu.
5. Đối chiếu Q với template: số câu lệch, cách xử lý.

### C5.2 Chương 4 — phần dữ liệu thật đợt 1
Viết `report/ch4_real.md`:
1. Mô tả mẫu: N, tỉ lệ loại theo lý do.
2. Phân bố điểm.
3. Thống kê câu hỏi: p, r_pb, KR-20.
4. Phân bố nút gốc từ kết quả của D: những khái niệm hay là nút gốc nhất.
5. Kết quả kiểm tra cạnh: lấy tóm tắt từ B.

---

## Tuần 6 (08/02 – 14/02, Tết)

### C6.1 Đề A/B bản cuối
In thử hai đề, tự làm cả hai để kiểm tra:
- thời gian làm gần bằng nhau;
- không có câu nào trùng nội dung giữa hai đề.

Gửi A để đưa vào gói pilot.

### C6.2 Notebook phân tích RQ3 trên dữ liệu giả

**Ý tưởng.** Viết và kiểm tra code phân tích **trước** khi có dữ liệu thật. Tuần 8 chỉ còn chạy đúng notebook này, không viết thêm phép phân tích nào, nên tránh được việc "thử đến khi có kết quả đẹp".

**Cách làm.** Viết `experiments/analysis_pilot.ipynb`:
1. **Sinh dữ liệu giả có hiệu ứng biết trước.**
   - 2 nhóm × 20 sinh viên;
   - `pre` ~ N(5, 1,5);
   - `post = pre + 0,5 + δ·[can thiệp] + nhiễu`, với δ = 0,8;
   - thêm 2 người bỏ hậu kiểm.
2. **Phân tích chính** (đúng như A8.2):
   - `pg.ancova(data=d, dv="post", between="group", covar="pre")`;
   - Hedges' g kèm khoảng tin cậy 95%.

   Kiểm tra notebook tìm lại được δ trong khoảng tin cậy.
3. **Phân tích độ nhạy:** `pg.mwu`, kèm rank-biserial r.
4. **Phép đo trong từng sinh viên** (nhóm can thiệp):
   - Với mỗi sinh viên, lấy tập khái niệm được chẩn đoán là lỗ hổng ở tiền kiểm (D xuất).
   - Mức tăng ở lỗ hổng = (tỉ lệ đúng ở hậu kiểm − tỉ lệ đúng ở tiền kiểm) trên các câu kiểm tra những khái niệm đó.
   - Mức tăng ở khái niệm khác tính tương tự.
   - So hai mức tăng bằng `pg.wilcoxon` ghép cặp, báo hiệu số trung vị kèm khoảng tin cậy bootstrap.
   - Làm tương tự với nhóm đối chứng.
5. **Mô tả thêm:**
   - Hake gain = (post − pre) / (max − pre);
   - SUS = 2,5 × [Σ(câu lẻ − 1) + Σ(5 − câu chẵn)], kèm khoảng tin cậy, so với mốc 68;
   - Cronbach's alpha của SUS (`pg.cronbach_alpha`).
6. **Bảng số người** theo từng nhóm: được chia nhóm / làm tiền kiểm / làm hậu kiểm.

**Sản phẩm:** notebook chạy từ đầu đến cuối trên dữ liệu giả, không lỗi.
**Xong khi:** A đọc và xác nhận notebook khớp kế hoạch phân tích đã khai báo (A4.2).

---

## Tuần 7 (15/02 – 21/02)

### C7.1 Tiền kiểm: chấm và gửi điểm
1. Ngày 15/02, sinh viên làm tiền kiểm. Chạy `clean_responses.py` với `session = pre`.
2. Xuất `pre_scores.csv` gồm các cột `student_id,pre_score`, **gửi B trước 15h** để chia nhóm.
3. Gửi D toàn bộ câu trả lời tiền kiểm, để D chẩn đoán lỗ hổng từng sinh viên. Kết quả này cần cho phép đo trong từng sinh viên và để hệ thống lập lộ trình.

### C7.2 Soát log can thiệp hằng ngày
Mỗi sáng, tải log (E chỉ cách) và kiểm tra:
- mỗi sinh viên nhóm can thiệp có phiên nào trong 24 giờ qua không;
- có trường nào bị trống không, nhất là mức thành thạo trước/sau và bước lộ trình;
- có lỗi nào lặp lại không.

Báo E trong ngày; báo A danh sách sinh viên 2 ngày liền không đăng nhập (A nhắc nhẹ, không ép).

---

## Tuần 8 (22/02 – 28/02)

### C8.1 Hậu kiểm và RQ3
1. Ngày 23/02: chấm hậu kiểm (`session = post`), ghép với tiền kiểm theo bí danh.
2. Ngày 24/02: chạy notebook C6.2 trên dữ liệu thật **mà không sửa phần phân tích**. Chỗ nào phải làm khác thì ghi vào ô "Điểm làm khác kế hoạch" ở đầu notebook, kèm lý do. Ví dụ: số người bỏ cuộc lớn hơn dự kiến.
3. Gửi A bảng kết quả trước tối 24/02.

### C8.2 Phụ lục báo cáo
Chuẩn bị các phụ lục:
- sổ mã đầy đủ;
- danh sách dạng bài và vai trò;
- đề khảo sát, đề A và đề B (đáp án để riêng);
- bảng thống kê câu hỏi;
- phiếu đồng ý (A cung cấp).
