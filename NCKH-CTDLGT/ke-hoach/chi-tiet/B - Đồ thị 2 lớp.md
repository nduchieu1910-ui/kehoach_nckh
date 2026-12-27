# B — Đồ thị 2 lớp: hướng dẫn chi tiết từng việc

**Vai trò:**
- giữ dữ liệu đồ thị: lớp chương (khái niệm, cạnh tiên quyết) và lớp dạng bài (dạng bài, vai trò);
- là người gắn vai trò thứ hai;
- kiểm tra đồ thị bằng dữ liệu thật;
- ghép báo cáo;
- phát hành dữ liệu;
- chạy script chia nhóm pilot.

**Nguyên tắc riêng của B:**
- Mọi thay đổi trong `data/` hay trong cạnh `REQUIRES` sau đóng băng phải có một dòng trong `CHANGELOG.md`, ghi lý do và người quyết.
- B không tham gia tuyển sinh viên pilot, để việc chia nhóm giữ được tính độc lập.

Mỗi việc có năm phần: **Ý tưởng**, **Cách làm**, **Sản phẩm**, **Xong khi**, **Lỗi hay gặp**.

---

## Tuần 0 (29/12 – 03/01)

### B0.1 Duyệt 9 cảnh báo của `check_two_layer.py`

**Ý tưởng.** Một khái niệm `support` của dạng bài phải là kiến thức nền của ít nhất một khái niệm được kiểm tra (`core` hoặc `variant`) trong dạng đó. Nếu không, có ba khả năng:
- thiếu cạnh tiên quyết;
- gắn sai vai trò;
- liên kết thừa.

Script báo các trường hợp này dưới dạng cảnh báo, và B quyết định từng trường hợp.

**Cách làm.**
1. Chạy:
   ```powershell
   cd nckh-ctdlgt
   python scripts/check_two_layer.py
   ```
   Hiện có 9 cảnh báo:
   - `C01_04` ở P01, P02, P11;
   - `C06_01` ở P30;
   - `C07_03` ở P38;
   - 4 khái niệm `support` ở P43.
2. Với **mỗi cảnh báo**, trả lời lần lượt 3 câu hỏi và chọn một trong 4 cách xử lý:

   | Câu hỏi | Nếu "có" thì |
   | :---- | :---- |
   | 1. Sinh viên có học được khái niệm được kiểm tra mà không biết khái niệm `support` này không? Nếu **không** học được, tức là thật sự cần nó | Thêm cạnh vào `INITIAL_REQUIRES_EDGES` trong `scripts/init_db.py` dưới dạng `("<khái niệm được kiểm tra>", "<khái niệm support>")` |
   | 2. Không làm được bài nếu không biết khái niệm này? | Đổi vai trò sang `core` (nó sẽ vào Q-matrix) |
   | 3. Khái niệm này chỉ "có liên quan" theo nghĩa chung chung? | Xóa dòng đó khỏi `problem_concepts_v0.csv` |
   | Không rơi vào trường hợp nào ở trên | Giữ nguyên, ghi lý do vào `CHANGELOG` |

3. **Chiều cạnh trong code:** cặp `("X", "Y")` trong `INITIAL_REQUIRES_EDGES` nghĩa là **học X cần vững Y** (Y là tiên quyết của X), ví dụ `("C01_02", "C01_01")`. Ký hiệu `X → Y` trong kế hoạch (3) và lịch tuần chưa nói rõ chiều, nên trước khi thêm cạnh, ghi lại chiều theo quy ước này. Hai cạnh cần quyết định riêng:
   - **`C05_09 → C06_01`:** đọc định nghĩa hai khái niệm trong `concepts_v0.csv`, mở slide chương tương ứng, xem slide có dùng C05_09 để giới thiệu C06_01 không.
   - **`C07_04 → C07_03`:** xem thứ tự trình bày trong slide và trong giáo trình. Trong cùng một chương, thứ tự trình bày không có nghĩa là tiên quyết; chỉ thêm cạnh nếu khái niệm học sau thật sự **dùng** khái niệm học trước.
4. Sau mỗi lần sửa, chạy lại `check_two_layer.py`. **Thêm cạnh phải giữ đồ thị không có chu trình.** `check_two_layer.py` hiện chưa kiểm tra chu trình, nên thêm đoạn kiểm tra này vào script (networkx đã có trong `requirements.txt`):
   ```python
   import networkx as nx
   g = nx.DiGraph(read_requires_edges())
   if not nx.is_directed_acyclic_graph(g):
       errors.append(f"Đồ thị có chu trình: {nx.find_cycle(g)}")
   ```
5. Chạy `python scripts/dina_clusters.py` xem cụm có đổi không, nhất là K01 (23 khái niệm).

**Sản phẩm:** `init_db.py`, `problem_concepts_v0.csv` đã sửa; mục `graph-v1.1 (nháp)` trong `CHANGELOG.md`.
**Xong khi:** script báo 0 lỗi; mọi cảnh báo còn lại có lý do trong `CHANGELOG`.
**Lỗi hay gặp:** thêm cạnh chỉ vì "chương trước học trước". Cạnh tiên quyết là **phụ thuộc về kiến thức**, không phải thứ tự trong giáo trình.

### B0.2 Gửi dạng bài cho GVHD (cùng A)
Gửi A `problem_types_v0.csv` sau khi xong B0.1. Ghi vào email 2–3 dạng bài mà B thấy ranh giới chưa rõ, để GVHD xem kỹ, ví dụ hai dạng có ví dụ gần giống nhau.

### B0.3 Gắn vai trò độc lập (người thứ hai)

**Ý tưởng.** Kappa chỉ đo được độ tin cậy khi hai người gắn **độc lập từ đầu**. Nếu mở bản v0 rồi "sửa lại", kappa sẽ cao giả tạo.

**Cách làm.**
1. **Tự tạo file rỗng** `data/labels/labels_B.csv` với các cột `problem_id,concept_id,role`. Không mở `problem_concepts_v0.csv`.
2. Cho từng dạng bài, đọc `name_vi`, `description`, `example` trong `problem_types_v0.csv`, rồi tự giải ví dụ trên giấy. Mỗi bước giải cần khái niệm nào thì tra `concepts_v0.csv` (70 khái niệm) và ghi khái niệm đó vào file.
3. Gắn vai trò theo sổ mã (C giữ trong `docs/codebook.md`, mục "Quy tắc vai trò"):

   | Vai trò | Kiểm tra bằng câu hỏi |
   | :---- | :---- |
   | `core` | Bỏ khái niệm này đi thì **không** giải được **mọi** biến thể của dạng bài? |
   | `variant` | Mỗi câu hỏi cụ thể chỉ dùng **một trong** nhóm khái niệm này (ví dụ DFS **hoặc** BFS)? Một nhóm `variant` phải có ít nhất 2 khái niệm. |
   | `support` | Cần như nền tảng nhưng câu hỏi không kiểm tra trực tiếp? |

4. Giữ mỗi dạng bài không quá 4 khái niệm `core` + `variant`. Nhiều hơn thì dạng đó quá rộng: ghi chú lại để đề xuất tách dạng.
5. Làm theo đợt, 15 dạng mỗi ngày. Ghi thời gian bắt đầu và kết thúc mỗi đợt; số giờ này cần cho báo cáo giờ công.

**Sản phẩm:** `data/labels/labels_B.csv` (commit vào nhánh riêng `b/1.5-gan-vai-tro`, C không xem cho đến khi cả hai xong).

---

## Tuần 1 (04/01 – 10/01, thi)

### B1.1 Tính kappa cùng C, gửi GVHD phân xử

**Ý tưởng.** Mỗi người có thể chọn tập khái niệm khác nhau, nên phải so trên **hợp** của hai tập. Một cặp (dạng bài, khái niệm) chỉ một người chọn thì người kia tính là `none`.

**Cách làm.** Viết `scripts/role_kappa.py`:

```python
import pandas as pd
from sklearn.metrics import cohen_kappa_score
b = pd.read_csv("data/labels/labels_B.csv"); c = pd.read_csv("data/labels/labels_C.csv")
m = b.merge(c, on=["problem_id", "concept_id"], how="outer", suffixes=("_B", "_C")).fillna("none")
print("Kappa 4 nhóm (none/core/variant/support):", cohen_kappa_score(m.role_B, m.role_C))
tested = lambda r: "tested" if r in ("core", "variant") else "not"
print("Kappa vào Q hay không:", cohen_kappa_score(m.role_B.map(tested), m.role_C.map(tested)))
m[m.role_B != m.role_C].to_csv("data/labels/disagreements.csv", index=False)
```

1. **Hai chỉ số kappa:**
   - Báo cáo cả hai.
   - Kappa "vào Q hay không" là chỉ số quan trọng nhất, vì nó quyết định Q-matrix.
   - Ngưỡng ≥ 0,61 áp cho **cả hai**.
2. **Gửi GVHD phân xử** `disagreements.csv`, kèm cột `Lý do B`, `Lý do C` (mỗi người một câu). GVHD chọn hoặc sửa. Kết quả cuối ghi thành `data/problem_concepts_v1.csv`.
3. **Nếu kappa < 0,61:**
   - Không gắn lại ngay.
   - Hai người ngồi cùng nhau xem 10 ô lệch nhiều nhất, tìm câu nào trong sổ mã bị hiểu khác nhau.
   - Sửa sổ mã.
   - Gắn lại độc lập 15 dạng bài chưa xem, tính kappa trên 15 dạng đó.

4. **Sinh lại template và cụm ngay sau khi phân xử xong (cuối tuần 1), vì C cần cho C1.3.** Hai script hiện đọc cứng `data/problem_concepts_v0.csv` và ghi ra tên `_v0`. Thêm tham số `--links` (file vào) và `--suffix` (hậu tố file ra), rồi chạy:
   ```powershell
   python scripts/check_two_layer.py --write --links data/problem_concepts_v1.csv --suffix v1
   python scripts/dina_clusters.py --write --links data/problem_concepts_v1.csv --suffix v1
   ```
   Kết quả là `problem_q_template_v1.csv` và `dina_clusters_v1.csv`. Báo C và D ngay.

**Sản phẩm:** `role_kappa.py`; `problem_concepts_v1.csv`; `problem_q_template_v1.csv`; `dina_clusters_v1.csv`; một đoạn báo cáo kappa trong `docs/kappa.md`.
**Xong khi:** cả hai kappa ≥ 0,61; GVHD đã phân xử.

### B1.2 Gắn `problem_id` cho nửa đầu câu hỏi

**Ý tưởng.** Giảm tải cho C. B vừa gắn vai trò nên nắm rõ danh sách dạng bài.

**Cách làm.**
1. **Chia việc:** B nhận nửa đầu `items_v1.csv` theo thứ tự `item_id`, C nhận nửa sau.
2. **Gắn từng câu:**
   - Mỗi câu gắn **đúng một** `problem_id`.
   - Nếu dạng bài có nhóm `variant`, ghi khái niệm variant mà câu dùng vào cột `variant`.
   - Câu không khớp dạng bài nào thì ghi `problem_id = ?` và đưa vào danh sách cần thảo luận. Có thể cần thêm dạng bài mới, nhưng phải xin GVHD.
3. **Kiểm tra chéo:**
   - B gắn lại ngẫu nhiên 10% số câu của C (seed 2027), C gắn lại 10% của B.
   - Tính tỉ lệ trùng.
   - Dưới 85% thì hai người xem lại các câu lệch.

**Sản phẩm:** các cột `problem_id`, `variant` cho nửa đầu `items_v1.csv`.

---

## Tuần 2 (11/01 – 17/01, thi)

### B2.1 Gắn tag `graph-v1.1`

1. Nếu có sửa gì sau B1.1 (ví dụ C báo cần thêm khái niệm vào dạng bài ở C1.3), chạy lại hai lệnh ở B1.1 bước 4. Ghi cách dùng tham số `--links`, `--suffix` vào `docs/do-thi-2-lop.md`.
2. Báo D: cụm đã đổi thế nào so với `dina_clusters_v0.csv`, gồm số cụm, kích thước K01 và số trạng thái hợp lệ.
3. Viết đủ mục `graph-v1.1` trong `CHANGELOG.md`, gồm cạnh thêm hoặc bỏ, vai trò đổi, kappa, và ngày GVHD duyệt.
4. Gắn tag: `git tag -a graph-v1.1 -m "Đồ thị 2 lớp, vai trò đã phân xử"`, rồi `git push origin graph-v1.1`.

### B2.2 Nạp lại Neo4j, kiểm tra truy vấn

**Cách làm.**
1. Khởi động: `docker compose up -d`. Dịch vụ `neo4j-init` sẽ chạy `init_db.py`.
2. Đếm số nút trong Neo4j Browser (http://localhost:7474):
   ```cypher
   MATCH (n) RETURN labels(n)[0] AS loai, count(*) AS so ORDER BY loai;
   MATCH ()-[r]->() RETURN type(r) AS quan_he, count(*) AS so ORDER BY quan_he;
   ```
3. **Số mong đợi:**
   - `Concept` 70, `Chapter` 8, `ProblemType` 45 (hoặc số đã duyệt);
   - `BELONGS_TO` 70;
   - `USES` bằng số dòng của `problem_concepts_v1.csv`;
   - `REQUIRES` bằng 119 cộng số cạnh đã thêm.

   Lệch thì xem cảnh báo "thiếu nút" trong log: `docker compose logs neo4j-init`.
4. Chạy các truy vấn mẫu trong `docs/do-thi-2-lop.md`; chụp 2 ảnh màn hình cho Chương 3:
   - một dạng bài cùng các khái niệm và chương của nó;
   - một khái niệm cùng các khái niệm cần học trước.
5. Ghi lại **thời gian nạp** và phiên bản Neo4j vào `docs/do-thi-2-lop.md`.

### B2.3 Script kiểm tra cạnh bằng dữ liệu thật (`scripts/edge_consistency.py`)

**Ý tưởng.** Nếu A là tiên quyết của B, rất ít sinh viên vững B mà chưa vững A. Cạnh nào có nhiều sinh viên như vậy thì có thể sai. Danh sách này chỉ để GVHD xem lại, không tự xóa cạnh.

**Quan trọng:** ước lượng "vững" phải **không dùng đồ thị**. M3 ép trạng thái theo đồ thị, nên luôn cho tỉ lệ bằng 0, tức là lý luận vòng. Hãy dùng:
- **Cách 1 (chính): M1 của D.** Beta-Binomial từng khái niệm; vững nếu P(vững) ≥ 0,5.
- **Cách 2 (đối chiếu): điểm thô.** Khái niệm có ≥ 2 câu kiểm tra; vững nếu đúng ≥ 2/3 số câu đó.

**Cách làm.**
```python
# edge_consistency.py --mastery diag_m1.csv --out report/edge_consistency.csv
import pandas as pd
from check_two_layer import read_requires_edges
mast = pd.read_csv(args.mastery)                     # student_id, concept_id, p_mastery
M = mast.pivot(index="student_id", columns="concept_id", values="p_mastery") >= 0.5
rows = []
for b, a in read_requires_edges():                   # cặp (b, a): học b cần vững a, tức a là tiên quyết của b
    if a not in M or b not in M: continue
    n_b = int(M[b].sum()); n_b_not_a = int((M[b] & ~M[a]).sum())
    ratio = n_b_not_a / n_b if n_b else None
    rows.append(dict(prereq=a, concept=b, n_master_b=n_b, n_b_without_a=n_b_not_a, ratio=ratio,
                     flag=bool(n_b >= 5 and ratio is not None and ratio >= 0.3)))
pd.DataFrame(rows).sort_values("ratio", ascending=False).to_csv(args.out, index=False)
```

1. **Ngưỡng đánh dấu:**
   - Đánh dấu khi có ít nhất 5 sinh viên vững B và tỉ lệ ≥ 0,3.
   - Đây là ngưỡng mô tả, ghi rõ trong báo cáo là "chọn trước, không tối ưu".
2. **Thử trên dữ liệu mô phỏng** (nhờ C xuất một bộ). Bộ sinh của C tuân theo đồ thị, nên kết quả phải gần như không có cạnh bị đánh dấu.
3. **Thử với một cạnh cố ý sai.** Đảo ngược một cạnh trong bản sao đồ thị, chạy lại: cạnh đó phải bị đánh dấu.

**Sản phẩm:** `scripts/edge_consistency.py` và test `tests/test_edge_consistency.py`.

---

## Tuần 3 (18/01 – 24/01)

### B3.1 Chương 3 — phần đồ thị 2 lớp

Viết `report/ch3_graph.md` theo dàn ý:
1. 3.1 Nguồn dữ liệu: slide môn học, giáo trình, đề cũ; bảng đối chiếu số chương slide và repo (từ `chapters_v0.csv`).
2. 3.2 **Lớp chương:**
   - 70 khái niệm, 8 chương;
   - quy trình xây cạnh: LLM đề xuất, chuyên gia duyệt;
   - số cạnh;
   - kiểm tra không có chu trình.
3. 3.3 **Lớp dạng bài:**
   - 45 dạng bài, nguồn 18/27;
   - quy tắc vai trò;
   - kappa;
   - bảng thống kê: số dạng bài bắc qua ≥ 2 chương, số khái niệm dùng chung, khái niệm chưa được kiểm tra.
4. 3.4 **Lưu trữ trên Neo4j:**
   - lược đồ, có hình nút và quan hệ;
   - ràng buộc `UNIQUE`;
   - quan hệ suy ra `DRAWS_FROM`;
   - 2 ảnh màn hình.
5. 3.5 **Chia cụm DINA:** bảng cụm, có thể lấy từ phần D viết cho Chương 2 rồi rút gọn.

Lấy mọi con số từ output script đã chạy trên `graph-v1.1`, không chép số cũ từ tài liệu.

### B3.2 Soát đề khảo sát đợt 1 cùng C
Lấy file đề của C, đếm số câu mỗi khái niệm theo Q-matrix:
```python
q = pd.read_csv("data/Q_v1.1.csv").set_index("item_id")
survey = pd.read_csv("data/items_v1.csv").query("form == 'S'")["item_id"]
print(q.loc[survey].sum().sort_values())   # khái niệm nào < 2 câu?
```
Gửi C danh sách khái niệm dưới 2 câu, và danh sách cụm DINA không có câu nào.

### B3.3 (Chỉ khi thuyết minh cam kết RQ4) Phương pháp tính tối thiểu
Nếu A xác nhận thuyết minh đã duyệt có RQ4, làm bản tối thiểu trong **đúng tuần này**, không làm câu hỏi và mô phỏng:
1. 30–40 khái niệm, đi theo chuỗi sai số → phương trình phi tuyến → hệ phương trình tuyến tính → nội suy → đạo hàm và tích phân số.
2. Cạnh tiên quyết.
3. 6–10 dạng bài, có gắn vai trò.
4. Chạy hai script kiểm tra.
5. **Ghi giờ công tách 3 phần:** khái niệm và cạnh, dạng bài, gắn vai trò.

Ghi kết quả là "khả năng chuyển giao quy trình", không phải RQ4 đầy đủ.

---

## Tuần 4 (25/01 – 31/01)

### B4.1 Chạy kiểm tra cạnh trên dữ liệu thật
1. Khi C gửi `responses_real.csv` (hạn 01/02), nhờ D chạy M1, rồi chạy `edge_consistency.py`. Nếu dữ liệu đến muộn, làm ngay đầu tuần 5.
2. Với mỗi cạnh bị đánh dấu, ghi:
   - số liệu;
   - định nghĩa hai khái niệm;
   - một giả thuyết vì sao bị đánh dấu: cạnh sai, câu hỏi đo sai khái niệm, hoặc mẫu quá nhỏ.
3. Gửi GVHD. **Không sửa đồ thị trước khi GVHD trả lời.** Nếu GVHD đồng ý sửa thì đó là `graph-v1.2`, ghi rõ là thay đổi **sau khi** đã có kết quả RQ1.

### B4.2 Đề A/B pilot (cùng C)

**Ý tưởng.** Tiền kiểm và hậu kiểm dùng hai đề song song, cùng nội dung và cùng độ khó, để mức tăng điểm không bị lẫn với việc đề dễ hay khó hơn.

**Cách làm.**
1. **Chốt phạm vi pilot với D và E.** Đó là tập khái niệm mà hệ thống có học liệu và lộ trình, ví dụ CH03–CH06, khoảng 25–30 khái niệm.
2. **Lấy câu cho đề.** Lấy từ `items_v1.csv` các câu thuộc phạm vi, **không lấy câu `form = S`** đã dùng ở đợt 1 (sinh viên có thể đã gặp).
3. **Ghép cặp câu.** Mỗi cặp cùng dạng bài, cùng khái niệm được kiểm tra, cùng độ khó. Dùng seed 2027 để chia ngẫu nhiên một câu sang đề A, một câu sang đề B.
4. **Kiểm tra đủ câu.** Mỗi khái niệm có ít nhất 2 câu ở mỗi đề. Thiếu thì báo C soạn thêm.
5. **Kiểm tra độ khó.** Tổng độ khó hai đề lệch không quá 5%.

**Sản phẩm:** `data/pilot_forms.csv` (cột `item_id,form,pair_id`).

### B4.3 Chạy thử script chia nhóm
Chạy `experiments/randomize.py` của A trên 41 sinh viên giả, xác nhận:
- hai nhóm lệch nhau tối đa 1 người;
- chạy lại cùng seed ra cùng kết quả.

Ghi lệnh chạy chính xác vào `docs/pilot/chia-nhom.md`, để ngày 15/02 chỉ cần dán vào.

---

## Tuần 5 (01/02 – 07/02, Tết)

### B5.1 `report/edge_consistency.md`
1. Bảng các cạnh bị đánh dấu.
2. Biểu đồ phân bố tỉ lệ của mọi cạnh.
3. So sánh hai cách ước lượng "vững" (M1 và điểm thô): cạnh nào bị đánh dấu ở cả hai.
4. Ý kiến GVHD.
5. Hạn chế: mẫu 30–60 sinh viên, một số khái niệm có ít câu.

### B5.2 Hoàn thiện Chương 3 phần đồ thị
Thêm kết quả kiểm tra cạnh vào mục 3.2; đọc lại toàn mục.

---

## Tuần 6 (08/02 – 14/02, Tết)

### B6.1 Ghép bản nháp báo cáo

**Cách làm.**
1. Thứ tự file: `mo-dau.md`, `ch1.md`, `ch2.md`, các file của Chương 3, các file của Chương 4 (trừ RQ3), `ket-luan.md`, phụ lục.
2. Xuất Word theo mẫu của trường:
   ```powershell
   pandoc report/mo-dau.md report/ch1.md report/ch2.md report/ch3_*.md report/ch4_*.md -o report/bao-cao-nhap.docx --reference-doc=report/mau-truong.docx
   ```
   `mau-truong.docx` là file mẫu của trường, đã chỉnh style Heading và Normal.
3. **Thống nhất định dạng:**
   - đánh số hình và bảng theo chương (Hình 3.1, Bảng 4.2);
   - mọi hình có nguồn;
   - thuật ngữ dùng một cách gọi, theo bảng thuật ngữ ở đầu báo cáo.
4. Lập danh sách chỗ còn trống (`[TODO]`), gửi A trước 14/02.

### B6.2 Soát dữ liệu sẽ phát hành
1. Danh sách file sẽ phát hành:
   - `data/` (trừ `real/`);
   - mã nguồn;
   - `docs/`.
2. Quét tìm dấu hiệu dữ liệu cá nhân:
   ```powershell
   git grep -nE "[0-9]{8,10}" -- data docs
   ```
   Chuỗi 8–10 chữ số có thể là MSSV. Với mỗi kết quả, mở ra xem là MSSV thật hay chỉ là con số bình thường.
3. Kiểm tra `git log` không có commit nào từng chứa `data/real/`. Nếu có, báo A ngay, **không tự xóa lịch sử**.
4. Soạn `README` phát hành, gồm:
   - mô tả dữ liệu;
   - cách nạp Neo4j;
   - giấy phép đề xuất: CC BY 4.0 cho dữ liệu, MIT cho mã — chờ GVHD đồng ý;
   - cách trích dẫn.

---

## Tuần 7 (15/02 – 21/02)

### B7.1 Chia nhóm pilot (ngày 15/02)
1. Nhận `pre_scores.csv` từ C (hạn 15h).
2. Chạy đúng lệnh trong `docs/pilot/chia-nhom.md`, **seed 2027, không chạy lại để chọn kết quả đẹp hơn**.
3. Lưu output và bảng mô tả hai nhóm. Gửi danh sách cho A (để báo sinh viên) và E (để cấp quyền dùng hệ thống).
4. Ghi vào `docs/pilot/chia-nhom.md`: thời điểm chạy, commit hash, số người mỗi nhóm.

### B7.2 Sửa báo cáo theo GVHD
GVHD góp ý chỗ nào thì gửi cho người viết phần đó, theo dõi đến khi sửa xong, rồi ghép lại.

---

## Tuần 8 (22/02 – 28/02)

### B8.1 Phát hành trên GitHub
1. Sau khi GVHD đồng ý giấy phép, gắn tag `release-2027-02`. Tạo GitHub Release có:
   - README;
   - giấy phép;
   - file zip dữ liệu.
2. Kiểm tra lần cuối theo B6.2.

### B8.2 Slide bảo vệ, phần đồ thị và dữ liệu
Làm 4–5 slide:
1. Vấn đề của mô hình theo chương: một ví dụ dạng bài bắc qua 3 chương.
2. Sơ đồ 2 lớp.
3. Số liệu và kappa.
4. Kiểm tra cạnh bằng dữ liệu thật.
5. Ảnh màn hình Neo4j.
