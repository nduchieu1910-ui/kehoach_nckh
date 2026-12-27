# D — Chẩn đoán và lộ trình: hướng dẫn chi tiết từng việc

**Vai trò của D:**
- chẩn đoán bằng M1, M2 theo cụm và M3;
- tìm nút gốc;
- thí nghiệm RQ1;
- module lộ trình và BKT;
- chẩn đoán trên dữ liệu thật;
- cùng A viết bài báo 1;
- vận hành pilot.

**Nguyên tắc riêng của D:**
- **Không đọc code bộ sinh của C.** D chỉ nhận `responses.csv`, `Q_observed.csv`, `graph_observed.csv`.
- `truth.csv` chỉ được mở trong `experiments/evaluate.py`, không bao giờ trong `diag/`. Có một test kiểm tra điều này (xem D1.2).

Mỗi việc có năm phần: **Ý tưởng**, **Cách làm**, **Sản phẩm**, **Xong khi**, **Lỗi hay gặp**.

---

## Kiến thức dùng chung trong file này

### Chiều cạnh
Cặp `("X", "Y")` trong `INITIAL_REQUIRES_EDGES` nghĩa là **học X cần vững Y**. `check_two_layer.read_requires_edges()` trả về danh sách các cặp này. `ancestors(requires, c)` trả về mọi tiên quyết, trực tiếp hoặc gián tiếp, của `c`.

### DINA trên một cụm
- Một cụm có K khái niệm, chạy trên J câu có mọi khái niệm Q = 1 nằm trong cụm.
- Trạng thái α ∈ {0,1}^K.
- η_j(α) = 1 khi α vững mọi khái niệm câu j cần.
- P(X_ij = 1 | α) = 1 − s_j nếu η_j(α) = 1, ngược lại bằng g_j.

**Thuật toán EM, tính trong log để không bị tràn số.** Mỗi vòng lặp:

1. **Tính P và log-likelihood.** P[j, a] = 1 − s_j nếu η_j(a) = 1, ngược lại g_j. Với M là mặt nạ câu đã trả lời (1 = có trả lời):
   ```
   logL[i, a] = Σ_j M_ij · ( X_ij·log P[j, a] + (1 − X_ij)·log(1 − P[j, a]) )
   ```
   Viết bằng phép nhân ma trận:
   ```
   logL = (X*M) @ log(P) + ((1−X)*M) @ log(1−P)
   ```
2. **Bước E.**
   ```
   post[i, a] ∝ π[a] · exp(logL[i, a])
   ```
   Chuẩn hóa từng dòng bằng `logsumexp`.
3. **Bước M.** Với w_ij = Σ_a post[i, a]·η_j(a), tức xác suất sinh viên i đủ điều kiện làm câu j:
   - s_j = Σ_i M_ij·w_ij·(1 − X_ij) / Σ_i M_ij·w_ij
   - g_j = Σ_i M_ij·(1 − w_ij)·X_ij / Σ_i M_ij·(1 − w_ij)
   - π = trung bình theo cột của post
   - Kẹp s, g trong [0,001; 0,45] để s + g < 1.
4. **Dừng** khi log-likelihood tăng ít hơn 1e-6 hoặc sau 500 vòng.

Kết quả:
- **Xác suất vững từng khái niệm:** p_k = Σ_a post[i, a]·α_k.
- **M3:** giống hệt M2, chỉ khác là tập trạng thái chỉ gồm các trạng thái **đóng xuống dưới**. Đã vững một khái niệm thì phải vững mọi tiên quyết của nó trong cụm, kể cả tiên quyết qua đường đi vòng ra ngoài cụm.
  - `count_valid_states` trong `scripts/dina_clusters.py` đã duyệt đúng tập này (dùng `ancestors`, tức bao đóng bắc cầu).
  - D chỉ cần sửa hàm để **trả về danh sách bitmask** thay vì đếm.

---

## Tuần 0 (29/12 – 03/01)

### D0.1 Chạy lưới RQ1 với cấu hình hiện tại làm mốc
**Ý tưởng.** Sau khi chuyển sang chạy theo cụm, nhóm cần biết kết quả tốt lên hay xấu đi so với cách cũ.

**Cách làm:**
1. Dùng code M1/M2/M3 hiện có (theo chương) và dữ liệu mô phỏng hiện có của C.
2. Chạy lưới rút gọn: s = g ∈ {0,1; 0,2}, 10 lần lặp.
3. Lưu kết quả vào `experiments/results/rq1_baseline_chuong/`, có `config.json` và commit hash.

### D0.2 Viết M2 theo cụm (`diag/dina.py`) và M3 (`diag/dina_graph.py`)

**Cách làm.**
1. **Đọc cụm:** `data/dina_clusters_v0.csv` (khi B gắn tag `graph-v1.1` thì đổi sang bản v1). Mỗi khái niệm có `cluster_id` và `model`.
2. **Gán câu vào cụm.** Với mỗi câu, lấy tập khái niệm có Q = 1:
   - nằm trọn trong một cụm thì gán câu vào cụm đó;
   - trải qua nhiều cụm thì **báo lỗi**: C đã sửa hết trường hợp này ở bước C1.3, nếu còn thì là lỗi dữ liệu.
3. **Hàm chung**
   ```python
   def fit_dina(X, M, Qc, states, max_iter=500, tol=1e-6) -> dict:
       ...   # trả về dict(post=..., s=..., g=..., pi=..., loglik=...)
   ```
   - `states`: ma trận S × K gồm 0/1.
   - **M2:** `states` là toàn bộ 2^K trạng thái.
   - **M3:** `states` là các trạng thái hợp lệ.
4. **Chạy M2 trên K01.** K01 có 23 khái niệm: 2^23 trạng thái là quá nhiều cho M2. Cách xử lý:
   - tách K01 theo chương: mỗi chương là một cụm con;
   - câu nào có khái niệm thuộc nhiều chương thì **bỏ khỏi M2**;
   - in ra và lưu số câu bị bỏ (kế hoạch yêu cầu báo con số này).
5. **Chạy M3 trên K01.**
   - Có 17.272 trạng thái hợp lệ. Ma trận `post` cỡ N × 17.272: với N = 500, float32, khoảng 35 MB, chạy được.
   - Nếu chậm, khởi tạo s, g từ kết quả M1.
6. **Xuất kết quả** theo định dạng ở mục 3 của Quy ước chung: `student_id,concept_id,p_mastery,is_root,method,evidence`.
   - Khái niệm không thuộc cụm nào (chỉ là `support`, hoặc không có câu) thì **không xuất**.
   - Không gán giá trị 0,5 cho các khái niệm này.

**Lỗi hay gặp:**
- **Tính likelihood bằng tích xác suất,** không dùng log: bị tràn số khi có trên 30 câu.
- **Không xử lý câu bỏ trống:** phải dùng mặt nạ M.
- **Khởi tạo s = g = 0,5:** EM bị kẹt. Nên khởi tạo s = 0,1, g = 0,2.

---

## Tuần 1 (04/01 – 10/01, thi)

### D1.1 Tìm nút gốc (`diag/roots.py`)

**Ý tưởng.** Nút gốc là khái niệm chưa vững nhưng mọi tiên quyết của nó đã vững. Đây là chỗ nên bắt đầu học lại, theo khái niệm "outer fringe" trong lý thuyết KST.

**Cách làm.** Với mỗi sinh viên, ngưỡng τ = 0,5:
- `is_root(c) = p_c < τ` **và** với mọi tiên quyết trực tiếp `y` của `c` có ước lượng, `p_y ≥ τ`.
- Tiên quyết thuộc cụm khác thì dùng `p_y` của cụm đó.
- Tiên quyết không có ước lượng thì bỏ qua, nhưng ghi vào `evidence`: "tiên quyết C0x_yy chưa đo".

**Dấu vết bằng chứng** (`evidence`), theo khuôn:
> sai 3/4 câu dạng P30 (CH06), 1/2 câu P31 (CH06); tiên quyết C06_01 vững (p = 0,91)

Dấu vết ghi cả dạng bài và chương, để E dùng trong lời giải thích và để giảng viên chấm mù đánh giá được.

### D1.2 Test (`tests/test_diag.py`)

**Năm ca dựng tay.** Dùng đồ thị nhỏ 4 khái niệm A ← B ← C, A ← D (B cần A, C cần B, D cần A), mỗi khái niệm 3 câu, s = g = 0,05.

| Ca | Câu trả lời | Nút gốc mong đợi (M3) |
| :---- | :---- | :---- |
| 1 | Đúng hết | Không có |
| 2 | Sai các câu của C, đúng phần còn lại | C |
| 3 | Sai các câu của B và C | B (không phải C) |
| 4 | Sai các câu của A, B, C, D | A |
| 5 | Sai các câu của B, bỏ trống các câu của C | B; C có p thấp nhưng không phải gốc |

**Test cách ly.** Không file nào trong `diag/` chứa chữ `truth`:
```python
assert not any("truth" in p.read_text(encoding="utf-8") for p in Path("diag").rglob("*.py"))
```

**Test đối chiếu.** M2 trên một cụm 3 khái niệm với dữ liệu sinh sẵn: s, g ước lượng lệch khỏi giá trị thật không quá 0,05 khi N = 2000.

**Sản phẩm:** `diag/`, `tests/test_diag.py`. A duyệt PR.
**Xong khi:** đạt tiêu chí của 2.4; `pytest` chạy qua.

---

## Tuần 2 (11/01 – 17/01, thi)

### D2.1 Chạy lại lưới RQ1 với cụm mới (3.1)

**Ý tưởng.** RQ1 hỏi: chẩn đoán có dùng đồ thị (M3) có tìm nút gốc tốt hơn M1 không? Trả lời bằng mô phỏng có đáp án.

**Bước 0 — đo thời gian trước khi chạy cả lưới.** Chạy một lần đủ cả M1, M2, M3 với N = 300, J = 60, rồi ghi thời gian.
- Nếu một lần chạy mất hơn 2 phút, giảm lưới theo thứ tự:
  1. 20 lần lặp còn 10;
  2. bỏ mức N = 100;
  3. bỏ bộ sinh thứ hai ở các mức s, g cao.
- Chạy song song bằng `joblib.Parallel(n_jobs=-1)` và chạy qua đêm.

**Lưới thí nghiệm** (`experiments/grid.yaml`, thống nhất với C):

| Yếu tố | Mức |
| :---- | :---- |
| s = g | 0,05; 0,1; 0,2; 0,3 |
| N sinh viên | 300 (thêm 100 nếu còn thời gian) |
| J câu | 60 |
| Làm hỏng | không làm hỏng; lật 10% ô Q; bỏ 10% cạnh; gán sai dạng bài 5%; gán sai dạng bài 10% |
| Bộ sinh | `dina`, `compensatory` |
| Số lần lặp | 20 (seed = 2027 + số thứ tự lần lặp) |

**Chỉ số** (`experiments/evaluate.py`):

| Chỉ số | Cách tính |
| :---- | :---- |
| **Root-F1** (chỉ số chính) | Với từng sinh viên: precision = \|gốc dự đoán ∩ gốc thật\| / \|gốc dự đoán\|, recall tương tự, rồi F1. Lấy trung bình qua sinh viên. Sinh viên không có gốc thật và không có gốc dự đoán thì F1 = 1. |
| AAR | Tỉ lệ khái niệm phân loại đúng vững / chưa vững, tính trên mọi khái niệm có câu. |
| PAR | Tỉ lệ sinh viên đúng toàn bộ trạng thái. |

**Chọn ngưỡng cho M1 bằng ROC.**
- **Dùng 5 lần chạy riêng để hiệu chỉnh** (seed 9000 trở lên), không dùng lần chạy để đánh giá.
- Dùng `sklearn.metrics.roc_curve` trên `p_mastery` so với trạng thái thật, chọn ngưỡng có Youden J = TPR − FPR lớn nhất.
- Ngưỡng này cố định cho mọi lần chạy đánh giá.

**So sánh M3 với M1.**
- Mỗi ô lưới có 20 cặp (M3, M1) trên cùng dữ liệu.
- Hiệu số Root-F1: báo trung bình và khoảng tin cậy 95% bootstrap, 10.000 lần lấy mẫu lại các lần lặp.
- Kiểm định Wilcoxon ghép cặp (`scipy.stats.wilcoxon`).

**Tiêu chí kết luận** (đã khai báo trong kế hoạch): M3 > M1 về Root-F1, và khoảng tin cậy của hiệu số không chứa 0, khi s, g ≤ 0,2.

**Sản phẩm:**
- `experiments/results/rq1_cum/`, gồm bảng CSV và 2 hình:
  - Root-F1 theo s = g, mỗi phương pháp một đường;
  - hiệu số M3 − M1 theo kiểu làm hỏng.
- `docs/rq1.md`, khoảng 1 trang kết luận.

**Lỗi hay gặp:**
- Chọn ngưỡng M1 trên chính dữ liệu đánh giá. Làm vậy M1 được lợi không công bằng, hoặc bị nghi ngờ.
- Báo p-value mà không có khoảng tin cậy.

### D2.2 Phần chẩn đoán cho Chương 2
Viết mục 2.5 "Chia cụm DINA theo dạng bài" và phần công thức của mục 2.2 cho A, gồm:
- công thức DINA và EM như ở đầu file này;
- union-find tạo cụm;
- bảng cụm: số khái niệm, số trạng thái 2^K, số trạng thái hợp lệ, mô hình chạy;
- cách xử lý K01.

---

## Tuần 3 (18/01 – 24/01)

### D3.1 Module lộ trình (`path/planner.py`)

**Ý tưởng.** Lộ trình học từ nút gốc đi lên, theo thứ tự của lớp chương. Bài tập và mini-quiz lấy từ lớp dạng bài, chọn dạng đo đúng khái niệm đang học.

**Cách làm.**
1. **Đầu vào:**
   - kết quả chẩn đoán của một sinh viên;
   - đồ thị;
   - tập mục tiêu: các khái niệm trong phạm vi pilot, chốt với B và C ở B4.2.
2. **Tập cần học** L = các khái niệm có p < 0,5 thuộc tập mục tiêu, cộng thêm các tiên quyết chưa vững của chúng.
3. **Thứ tự học:**
   - sắp xếp topo trên L, tiên quyết đứng trước;
   - hai khái niệm cùng hạng thì ưu tiên khái niệm có **nhiều hậu duệ trong L hơn**, vì học nó mở khóa nhiều khái niệm khác;
   - còn hòa thì theo thứ tự chương;
   - dùng `networkx.lexicographical_topological_sort(G, key=...)`.
4. **Nội dung mỗi bước** (một khái niệm c):
   - **Học liệu:** 1–2 học liệu từ B3 của E, gọi `rag.b3.search(concepts=[c], k=2)`.
   - **Bài tập:**
     1. lấy các dạng bài có c là `core`;
     2. sắp xếp tăng dần theo số khái niệm `core` khác;
     3. lấy 2–3 câu từ những dạng đầu danh sách;
     4. **không lấy câu `form = A`, `form = B`** (đề pilot) hay `form = S`.
   - **Mini-quiz:** 3–5 câu chọn theo cùng cách, không trùng với câu bài tập.
5. **Cập nhật BKT** (`path/bkt.py`), viết trực tiếp bằng công thức:
   ```python
   def bkt_update(p, correct, s=0.1, g=0.25, t=0.15):
       if correct: post = p * (1 - s) / (p * (1 - s) + (1 - p) * g)
       else:       post = p * s / (p * s + (1 - p) * (1 - g))
       return post + (1 - post) * t        # có thể đã học được sau câu này
   ```
   - p ban đầu là `p_mastery` từ chẩn đoán.
   - Khái niệm coi là vững khi p ≥ 0,95.
   - Đối chiếu với pyBKT (`Model.fit` trên dữ liệu mô phỏng) để chọn s, g, t hợp lý. Ghi phiên bản pyBKT.
6. **Xử lý khi bị kẹt:**
   - sai mini-quiz 2 lần liên tiếp thì đổi học liệu (lấy học liệu thứ 3–4 của B3) và đổi bài tập sang dạng bài khác;
   - sai lần thứ 3 thì đánh dấu "cần hỗ trợ", chuyển sang nhánh khác của L nếu có, và ghi log.
7. **Test** (`tests/test_path.py`):
   - với 1000 kết quả chẩn đoán ngẫu nhiên, mọi lộ trình đều đúng thứ tự tiên quyết: nếu X cần Y và cả hai cùng có trong lộ trình thì Y đứng trước X;
   - không có câu đề pilot trong lộ trình.

**Sản phẩm:** `path/`, `tests/test_path.py`.

---

## Tuần 4 (25/01 – 31/01)

### D4.1 Chẩn đoán trên dữ liệu thật đợt 1
1. **Chạy M1 và M3** trên `data/real/responses_survey.csv` với `Q_v1.1`. Chạy M2 nếu còn thời gian.
2. **Kiểm tra câu hỏi.** Câu có g > 0,4 dễ đoán mò, câu có s > 0,4 dễ sai dù đã vững. Gửi danh sách cho C xem lại nội dung câu.
3. **So M1 với M3.** Tính tỉ lệ khái niệm mà hai phương pháp cùng kết luận vững hoặc chưa vững. Nếu chênh nhiều, xem các khái niệm cụ thể.
4. **Thống kê nút gốc.** Đếm số sinh viên có mỗi khái niệm là nút gốc, lấy top 10. Đây là kết quả mô tả hay cho Chương 4 và bài báo.
5. **Gửi kết quả M1 cho B** để chạy kiểm tra cạnh (B2.3 giải thích vì sao phải là M1).

### D4.2 Mô phỏng ba cách xếp lộ trình
**Học viên mô phỏng:** mỗi bước học khái niệm c thì học được với xác suất 0,6 nếu mọi tiên quyết đã vững, chỉ 0,1 nếu chưa.

**So sánh ba cách xếp:**
1. topo trên mọi khái niệm chưa vững;
2. gốc trước (cách của hệ thống);
3. ngẫu nhiên nhưng vẫn hợp lệ.

**Chỉ số:** số bước đến khi vững mọi mục tiêu, và tỉ lệ đạt mục tiêu trong 15 bước. Chạy 500 học viên mỗi cách.

Nếu thiếu thời gian thì bỏ cách 1, theo thứ tự cắt của lịch tuần.

### D4.3 Hồ sơ chấm mù (cùng E)
1. Chọn 10–15 sinh viên có các kiểu nút gốc khác nhau: 1 gốc, 2–3 gốc, gốc ở các chương khác nhau.
2. Mỗi hồ sơ gồm: bí danh, bảng `p_mastery` các khái niệm liên quan, nút gốc, dấu vết bằng chứng.
3. E thêm top-5 học liệu của ba hệ.
4. Gửi A trước 31/01.

---

## Tuần 5–6 (01/02 – 14/02, Tết)

### D5.1 Bài báo 1 (cùng A)
D viết phần **Phương pháp**:
- đồ thị 2 lớp, 1 đoạn (lấy của B);
- DINA, EM, M3 ràng buộc;
- chia cụm;
- nút gốc;
- thiết kế mô phỏng.

D viết phần **Kết quả:**
- bảng Root-F1;
- hình;
- kiểm định;
- kết quả dữ liệu thật đợt 1 nếu đủ.

Giới hạn số trang theo hướng dẫn tác giả.

### D5.2 Chương 4 — phần mô phỏng và lộ trình
- `report/ch4_sim.md`: thiết kế lưới, kết quả RQ1, phân tích theo kiểu làm hỏng, phân tích K01 (số câu M2 phải bỏ).
- `report/ch4_path.md`: kết quả mô phỏng ba cách xếp lộ trình.

### D6.1 Nộp bài báo cùng A (trước 14/02)

---

## Tuần 7 (15/02 – 21/02)

### D7.1 Chẩn đoán tiền kiểm và vận hành can thiệp (cùng E)
1. **Ngày 15/02:** nhận câu trả lời tiền kiểm từ C, chạy M3, xuất `data/real/diag_pre.csv`.
   - E nạp file vào hệ thống để tạo lộ trình cho nhóm can thiệp.
   - C dùng file cho phép đo trong từng sinh viên.
2. **Từ 16/02 đến 22/02,** mỗi ngày D kiểm tra:
   - số sinh viên có phiên;
   - số bước lộ trình đã xong;
   - số sinh viên bị đánh dấu "cần hỗ trợ".

   Phát hiện lộ trình sai thứ tự hay mini-quiz lấy trùng câu thì báo E sửa ngay.
3. **Log phải có mức thành thạo trước và sau mỗi bước:** `student_id, step, concept_id, p_before, p_after, quiz_correct, timestamp`. Ngay ngày 16/02, kiểm tra log có đủ các trường này.

---

## Tuần 8 (22/02 – 28/02)

### D8.1 Kiểm tra tái lập số liệu
- Chạy lại `experiments/run_sim.py` với đúng `config.json` đã lưu.
- So từng con số trong báo cáo và bài báo (bảng RQ1). Số nào lệch thì tìm nguyên nhân, không sửa tay con số.

### D8.2 Test tự động trong danh mục kiểm tra cuối
- Chẩn đoán đúng 5 ca dựng tay (D1.2).
- 100% lộ trình đúng thứ tự tiên quyết (D3.1).
- `pytest` toàn repo chạy qua.

### D8.3 Slide phần chẩn đoán
Làm 3–4 slide:
- vì sao phải chạy theo cụm (ví dụ K01);
- hình Root-F1;
- một ví dụ lộ trình thật, lấy từ một sinh viên trong pilot, chỉ ghi bí danh.
