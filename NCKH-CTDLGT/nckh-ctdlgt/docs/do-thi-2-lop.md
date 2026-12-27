# Đồ thị 2 lớp: dạng bài toán và chương

## Vì sao cần lớp dạng bài

Một dạng bài thường dùng khái niệm của nhiều chương, ví dụ:

- Dựng cây khung nhỏ nhất bằng Kruskal (P30) cần đồ thị (CH05), tham lam (CH01) và sắp xếp cạnh (CH06).
- Ngăn xếp `C03_02` được dùng bởi 7 dạng bài khác nhau: mô phỏng Push/Pop, đổi hệ 2, Tháp Hà Nội, DFS…

Nếu chỉ gắn câu hỏi theo chương thì không thấy được hai điều này. Lớp dạng bài làm cả hai hiện ra.

## Chương để dạy, dạng bài để kiểm tra

| Việc | Dùng lớp nào | Người |
| --- | --- | --- |
| Khái niệm, cạnh tiên quyết | Chương | B |
| Ma trận đặc tả đề (số câu mỗi chương) | Chương | C |
| Gắn câu hỏi, sinh dòng Q-matrix mẫu | Dạng bài | C |
| Chia cụm chạy DINA (M2, M3) | Dạng bài | D |
| Sinh dữ liệu mô phỏng | Dạng bài | C |
| Tìm học liệu (Graph-RAG) | Chương | E |
| Thứ tự lộ trình | Chương | D |
| Bài tập, mini-quiz trong lộ trình | Dạng bài | D |
| Giải thích cho sinh viên, giao diện | Cả hai | E |

Ba nguyên tắc:

1. **Chẩn đoán ở mức khái niệm.** Dạng bài không có biến ẩn riêng; mức thành thạo theo dạng bài chỉ để báo cáo, tính từ khái niệm.
2. **Dạng bài không nối thẳng với chương.** `DRAWS_FROM` được tính ra từ khái niệm.
3. **Chỉ `core` và `variant` vào Q-matrix.**

Phân công chi tiết và thứ tự chuyển đổi: xem mục "Phân công theo thành viên" trong kế hoạch nhiệm vụ.

## Cấu trúc

```
Lớp dạng bài:   (:ProblemType) ──[:USES {role}]──▶ (:Concept)
Lớp chương:     (:Concept) ──[:BELONGS_TO]──▶ (:Chapter)
                (:Concept) ──[:REQUIRES]──▶ (:Concept)      // giữ nguyên 119 cạnh cũ
Suy ra:         (:ProblemType) ──[:DRAWS_FROM {n_concepts, n_assessed}]──▶ (:Chapter)
Sau này:        (:Item) ──[:INSTANCE_OF {variant}]──▶ (:ProblemType)
```

Dạng bài nối với **khái niệm**, không nối thẳng với chương. Cạnh tới chương (`DRAWS_FROM`) được tính lại mỗi lần nạp, nên không phải gắn tay hai lần.

### Vai trò của cạnh `USES`

| role | Nghĩa | Vào Q-matrix? |
| --- | --- | --- |
| `core` | Không giải được dạng bài nếu thiếu khái niệm này (đúng quy tắc của sổ mã, nhiệm vụ 1.5) | Có |
| `variant` | Mỗi câu hỏi chỉ dùng một trong các khái niệm này, ví dụ DFS **hoặc** BFS | Có, chỉ variant mà câu hỏi chọn |
| `support` | Kiến thức nền, thường là tiên quyết của khái niệm `core` | Không |

`support` không vào Q-matrix vì đồ thị `REQUIRES` đã lo phần đó: bộ chẩn đoán M3 tự lần ngược lên tiên quyết. Gắn cả hai vào Q-matrix sẽ thành gắn quá nhiều khái niệm, điều nhiệm vụ 1.5 đã cảnh báo.

## Các file

| File | Nội dung |
| --- | --- |
| `data/chapters_v0.csv` | 8 chương, kèm đối chiếu với số chương trên slide |
| `data/problem_types_v0.csv` | 45 dạng bài: tên, mô tả, ví dụ, hình thức trả lời, nguồn |
| `data/problem_concepts_v0.csv` | 161 cạnh dạng bài → khái niệm, có `role` |
| `data/problem_q_template_v0.csv` | Sinh tự động: mỗi (dạng bài, variant) một dòng Q-matrix mẫu |
| `scripts/check_two_layer.py` | Kiểm tra dữ liệu, không cần Neo4j |
| `scripts/init_db.py` | Thêm hàm `load_two_layer` nạp lớp mới vào Neo4j |

```bash
python scripts/check_two_layer.py --write   # kiểm tra + sinh Q mẫu
docker compose up                           # nạp vào Neo4j
```

## Chạy DINA theo cụm dạng bài (M2, M3)

Hai khái niệm vào cùng một **cụm** khi có dạng bài đánh giá cả hai (`core` hoặc `variant`). Mỗi câu hỏi thuộc một dạng bài, nên dòng Q-matrix của nó nằm trọn trong một cụm. DINA chạy riêng từng cụm mà không cắt khái niệm của câu nào.

```bash
python scripts/dina_clusters.py --write   # sinh data/dina_clusters_v0.csv
```

Kết quả với dữ liệu v0:

| Cụm | Số khái niệm K | 2^K | Trạng thái hợp lệ theo đồ thị | Mô hình |
| --- | --- | --- | --- | --- |
| K01 | 23 (CH01, 02, 03, 04, 06) | 8.388.608 | 17.272 | chỉ M3 |
| K02 | 6 (CH05) | 64 | 28 | M2 + M3 |
| K03–K20 | 1–4 | ≤ 16 | ≤ 16 | M2 + M3 |

- Cụm K01 lớn vì độ phức tạp (`C01_05`–`C01_07`), đệ quy (`C01_09`) và chia để trị (`C01_10`) được dùng trong nhiều dạng bài về mảng, ngăn xếp, cây và sắp xếp. Đây đúng là chỗ chia theo chương không làm được.
- M2 không chạy được trên K01 (8,4 triệu trạng thái), nên tạm chia K01 theo chương và ghi số câu bị cắt. M3 chạy được trên cả K01 vì đồ thị tiên quyết loại bớt trạng thái vô lý.
- 11 khái niệm chưa thuộc cụm nào vì chưa có dạng bài đánh giá (chỉ là `support` hoặc chưa dùng). Đề chẩn đoán chưa đo được các khái niệm này.

## Truy vấn mẫu

```cypher
// Dạng bài nào lấy khái niệm từ nhiều chương nhất?
MATCH (p:ProblemType)-[:DRAWS_FROM]->(ch:Chapter)
RETURN p.problem_id, p.name_vi, collect(ch.chapter_id) AS chapters
ORDER BY size(chapters) DESC LIMIT 10;

// Khái niệm nào được nhiều dạng bài dùng chung nhất?
MATCH (p:ProblemType)-[:USES]->(c:Concept)
RETURN c.concept_id, c.name_vi, count(p) AS n ORDER BY n DESC LIMIT 10;

// Sinh viên sai dạng P30: những khái niệm nào cần nghi ngờ (kể cả tiên quyết)?
MATCH (p:ProblemType {problem_id: 'P30'})-[u:USES]->(c:Concept)
WHERE u.role <> 'support'
MATCH (c)-[:REQUIRES*0..]->(pre:Concept)
RETURN DISTINCT pre.concept_id, pre.name_vi;
```

## Việc cần duyệt (trước khi đóng băng)

1. **Nguồn:** 18 dạng bài lấy từ slide (cột `source`), 27 dạng còn lại là **đề xuất** từ các khái niệm. GVHD cần duyệt danh sách dạng bài, nhất là các dạng đề xuất.
2. **Vai trò:** gắn `core`/`variant`/`support` hiện do một người làm. Nên cho hai người gắn độc lập rồi tính kappa, giống quy trình 2.1 và 2.3.
3. **Cảnh báo của script** (9 cái) là chỗ cạnh `REQUIRES` có thể còn thiếu, B cần quyết định:
   - `C05_09` (cây khung) có cần `C06_01` (sắp xếp) không? Kruskal sắp xếp cạnh trước.
   - `C07_04` (tìm kiếm chỉ mục) có cần `C07_03` (tìm kiếm nhị phân) không?
   - `C01_04` (biểu diễn giải thuật) ở P01, P02, P11 là kỹ năng trình bày, có thể giữ `support`.
   - P43 là dạng tổng hợp; bốn khái niệm `support` là các phương án để so sánh, có thể giữ.
4. **Khái niệm chưa được dạng bài nào đánh giá:** `C01_01`, `C03_01` chưa dùng; 9 khái niệm chỉ ở vai trò `support`. Cần thêm dạng bài nếu muốn đề chẩn đoán đo được các khái niệm này.
5. **Số chương:** slide đánh số khác repo (slide Ch III+IV = repo CH03; slide Ch VII = repo CH06+CH07; slide không có CH08). Tài liệu này theo số chương của repo.
