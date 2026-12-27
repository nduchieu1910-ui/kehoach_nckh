# Kế hoạch nhiệm vụ chi tiết — Đề tài NCKH sinh viên

**Đề tài:** Chẩn đoán lỗ hổng kiến thức gốc dựa trên đồ thị tiên quyết và gợi ý lộ trình học tập cá nhân hóa bằng Graph-RAG: thử nghiệm với học phần Cấu trúc dữ liệu và Giải thuật (mở rộng nhẹ: Phương pháp tính)

**Nhóm:** 5 sinh viên năm 2 CNTT · **Thời gian:** 21 tuần, từ thứ Hai 19/10/2026 đến 14/03/2027

---

## Cách dùng tài liệu này

- Mỗi **nhiệm vụ** ghi rõ: tuần, người phụ trách, các bước cần làm, **cần đọc/cần học gì** (kèm link và nên đọc phần nào), sản phẩm, tiêu chí "xong", và những điều **không nên làm**.  
- Mỗi giai đoạn kết thúc bằng một **cổng kiểm tra**. Chưa qua cổng thì không bắt đầu giai đoạn sau, trừ việc viết báo cáo.  
- Số giờ học là ước tính. Tài liệu đánh dấu **\[VI\]** là tiếng Việt, còn lại là tiếng Anh.  
- Mỗi nhiệm vụ là một thẻ (issue) trên GitHub Projects, đặt tên theo mã, ví dụ `1.4 Bộ chẩn đoán baseline`.

### Phân vai

| Người | Vai trò chính | Kỹ năng cần học nhiều nhất |
| :---- | :---- | :---- |
| **A** (trưởng nhóm) | Điều phối, thủ tục NCKH, đạo đức và dữ liệu, thiết kế pilot, phân tích thống kê, viết báo cáo; đưa đồ thị 2 lớp vào thuyết minh và xin GVHD duyệt danh sách dạng bài | Viết khoa học, thống kê, quy định |
| **B** | Đồ thị 2 lớp CTDL\&GT và Phương pháp tính: lớp chương (khái niệm, tiên quyết) và lớp dạng bài; Neo4j | Cypher, mô hình hóa đồ thị, NetworkX |
| **C** | Ngân hàng câu hỏi gắn dạng bài, Q-matrix, gắn vai trò khái niệm trong dạng bài, đề chẩn đoán, bộ sinh học viên mô phỏng theo dạng bài | NumPy, DINA, độ đồng thuận (kappa) |
| **D** | Thuật toán chẩn đoán theo cụm dạng bài (M1–M3) và sinh lộ trình | DINA, BKT (pyBKT), thuật toán đồ thị, kiểm thử |
| **E** | Nạp học liệu, Graph-RAG giải thích theo hai lớp, giao diện Streamlit, Docker | Embedding, neo4j-graphrag, LLM API, Streamlit |

Phân công chi tiết từng người, kèm phần việc mới của đồ thị 2 lớp, xem mục **"Phân công theo thành viên"** ngay dưới lịch tổng quát.

Riêng phần mô phỏng: **C viết bộ sinh dữ liệu, D viết bộ chẩn đoán**. Hai người làm độc lập để tránh thiết kế chẩn đoán "khớp" với chính dữ liệu mình sinh ra.

### Lịch tổng quát

| Giai đoạn | Tuần | Ngày | Trọng tâm |
| :---- | :---- | :---- | :---- |
| GĐ0 | T1–T3 (song song GĐ1) | 19/10 – 08/11/2026 | Học nền |
| GĐ1 | T1–T4 | 19/10 – 15/11/2026 | Đăng ký đề tài, tổng quan, nền móng kỹ thuật |
| GĐ2 | T5–T8 | 16/11 – 13/12/2026 | Dữ liệu và đồ thị, đóng băng phiên bản 1 |
| GĐ3 | T9–T13 | 14/12/2026 – 17/01/2027 | Thí nghiệm RQ1 (chẩn đoán), RQ2 (Graph-RAG), báo cáo tiến độ |
| GĐ4 | T14–T17 | 18/01 – 14/02/2027 | Lộ trình, demo, Phương pháp tính, chuẩn bị pilot, bài báo 1 |
| GĐ5 | T18–T21 | 15/02 – 14/03/2027 | Pilot, phân tích, báo cáo tổng kết |

Tuần 12–13 có thể trùng thi học kỳ 1, tuần 16–17 trùng Tết (mùng 1 dự kiến 06/02/2027, chưa kiểm chứng theo lịch trường). Các tuần này chỉ xếp việc viết và việc làm được từ xa.

**Cập nhật 29/12/2026: hạn nộp thực tế là 28/02/2027, sớm hơn bảng trên 2 tuần.** Lịch từ tuần 0 (29/12) trở đi theo file `Lịch công việc theo tuần (29-12-2026 – 28-02-2027).md`, thay cho ngày của GĐ4–GĐ5 trong tài liệu này. Thay đổi chính: cắt RQ4 (Phương pháp tính) sang hướng phát triển; pilot can thiệp 7 ngày (16–22/02), hậu kiểm 23/02; tuyển pilot online trước Tết; nộp báo cáo 26/02.

---

## Phân công theo thành viên

Bảng dưới gom mọi nhiệm vụ theo người. Phần **in đậm** là việc mới hoặc việc thay đổi do chuyển sang đồ thị 2 lớp (Đ3b). Chi tiết từng nhiệm vụ vẫn nằm ở mục có mã tương ứng. Lịch chia theo từng tuần, từng người cho giai đoạn 29/12/2026 – 28/02/2027 (hạn nộp thực tế) xem file `Lịch công việc theo tuần (29-12-2026 – 28-02-2027).md`; hướng dẫn chi tiết từng việc của từng người nằm trong thư mục `chi-tiet/`.

### Việc trước mắt: chuyển sang đồ thị 2 lớp (T10–T11, 21/12/2026 – 03/01/2027)

Theo lịch, nhóm đang ở GĐ3 và `graph-v1`, `Q_v1` đã đóng băng ở Cổng M2. Thêm lớp dạng bài là thay đổi sau đóng băng, nên phải ghi `CHANGELOG` và làm theo thứ tự sau (bước sau cần kết quả bước trước):

| Thứ tự | Việc | Người | Cần trước | Xong khi |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Duyệt 9 cảnh báo của `check_two_layer.py`; quyết định thêm cạnh `C05_09 → C06_01`, `C07_04 → C07_03` hay không | B | — | Script báo 0 lỗi, cảnh báo còn lại đều có lý do ghi trong `CHANGELOG` |
| 2 | Gửi GVHD danh sách 45 dạng bài (18 từ slide, 27 đề xuất) để duyệt; bổ sung dạng bài từ đề cũ | A + B | Bước 1 | GVHD duyệt bằng email |
| 3 | Gắn vai trò `core`/`variant`/`support` độc lập, tính kappa. Cả hai gắn từ đầu trên danh sách dạng bài đã duyệt, **không mở cột `role` của bản v0**, để kappa không bị kéo theo bản có sẵn | C (chính), B (người thứ hai), GVHD phân xử | Bước 2 | Kappa ≥ 0,61 |
| 4 | Gắn `problem_id` cho mọi câu trong `items_v1.csv`; đối chiếu `Q_v1.csv` với `problem_q_template_v0.csv`, ghi các ô khác nhau | C | Bước 3 | 100% câu có dạng bài; có bảng chênh lệch Q |
| 5 | Chạy `dina_clusters.py --write`; sửa M2 chạy theo cụm, M3 chạy được trên K01 | D | Bước 3 | Như tiêu chí 2.4 |
| 6 | Sửa bộ sinh mô phỏng sinh câu theo dạng bài; thêm cờ gán sai dạng bài | C | Bước 4 | Như tiêu chí 2.5 |
| 7 | Chạy lại lưới mô phỏng RQ1 với cụm mới | D + C | Bước 5, 6 | Như tiêu chí 3.1 |
| 8 | Gắn tag `graph-v1.1` và `Q_v1.1` | B + C | Bước 4 | Tag có trên GitHub, `CHANGELOG` đầy đủ |

E và A không bị chặn bởi các bước trên: E tiếp tục RQ2 (3.2–3.4), A tiếp tục báo cáo tiến độ (3.6) và thêm Đ3b vào phần phương pháp.

### A — Trưởng nhóm

| Mã | Tuần | Việc |
| :---- | :---- | :---- |
| 1.1 | T1 | Thủ tục, GVHD, repo, Kanban, Zotero |
| 1.2 | T1–T2 | Chủ trì tổng quan tài liệu |
| 1.3 | T2–T3 | Thuyết minh; **đưa Đ3b vào mục "Định nghĩa và giả định"** |
| 2.7 | T5–T7 | Phiếu đồng ý, kế hoạch quản lý dữ liệu |
| 2.8 | T8 | Nháp Chương 1 |
| — | **T10** | **Xin GVHD duyệt danh sách dạng bài (bước 2 ở trên)** |
| 3.5 | T10 | Thu dữ liệu đề chẩn đoán thật (cùng C) |
| 3.6 | T11–T12 | Báo cáo tiến độ; **ghi rõ thay đổi sang đồ thị 2 lớp và lý do** |
| 3.7 | T12–T13 | Nháp Chương 2 (cùng D); **thêm mục đồ thị 2 lớp và chia cụm DINA** |
| 4.4, 4.5 | T14–T15 | Giáo viên chấm mù; gói pilot |
| 4.6 | T16–T17 | Bài báo 1 (cùng D) |
| 5.1, 5.3–5.5 | T18–T21 | Pilot, phân tích RQ3, báo cáo tổng kết |

### B — Đồ thị 2 lớp

| Mã | Tuần | Việc |
| :---- | :---- | :---- |
| 1.4 | T1–T3 | Khái niệm, lược đồ, Docker; **lớp chương (`chapters_v0.csv`) và lớp dạng bài (`problem_types_v0.csv`, `problem_concepts_v0.csv`)** |
| 2.1, 2.2 | T5–T7 | Cạnh tiên quyết, đóng băng `graph-v1` |
| — | **T10** | **Duyệt cảnh báo, sửa cạnh thiếu, gắn tag `graph-v1.1` (bước 1, 8)** |
| — | **T10–T11** | **Người gắn vai trò thứ hai (bước 3)** |
| 3.3 | T9–T10 | Gold set học liệu (cùng C) |
| 4.3 | T14–T15 | Phương pháp tính; **cả lớp dạng bài của môn này, ghi giờ công riêng** |
| 5.5 | T19–T21 | Phát hành đồ thị 2 lớp trên GitHub |

Chịu trách nhiệm các file: `data/concepts_v0.csv`, `data/chapters_v0.csv`, `data/problem_types_v0.csv`, `data/problem_concepts_v0.csv`, `db/schema.cypher`, `scripts/init_db.py`, `scripts/check_two_layer.py`, `docs/do-thi-2-lop.md`.

### C — Câu hỏi, Q-matrix, mô phỏng

| Mã | Tuần | Việc |
| :---- | :---- | :---- |
| 1.5 | T2–T4 | Sổ mã **có quy tắc vai trò**; blueprint **hai chiều (chương × dạng bài)**; lỗi sai điển hình |
| 1.7 | T3–T4 | Bộ sinh học viên mô phỏng |
| 2.3 | T5–T8 | Ngân hàng câu hỏi, **mỗi câu có `problem_id`**, Q-matrix, đề A/B |
| — | **T10–T11** | **Gắn vai trò chính, gắn dạng bài cho câu cũ, đối chiếu Q (bước 3, 4)** |
| 2.5 | **T11** | **Sinh câu mô phỏng theo dạng bài, cờ gán sai dạng bài (bước 6)** |
| 3.3 | T9–T10 | Gold set học liệu (cùng B) |
| 3.5 | T10 | Thu dữ liệu thật (cùng A) |
| 4.3 | T14–T15 | Câu hỏi và Q-matrix Phương pháp tính, **mỗi câu gắn dạng bài** |
| 5.4 | T20–T21 | Phân tích RQ3 (cùng A) |

Chịu trách nhiệm các file: `data/codebook_v0.md`, `data/blueprint.csv`, `data/items_v1.csv`, `data/Q_v1.csv`, `data/problem_q_template_v0.csv`, `simulator/`. Vẫn giữ quy tắc: **không đọc code chẩn đoán của D trước khi viết xong bộ sinh.**

### D — Chẩn đoán và lộ trình

| Mã | Tuần | Việc |
| :---- | :---- | :---- |
| 1.6 | T2–T4 | M1 và hàm tìm nút gốc; **dấu vết bằng chứng ghi cả dạng bài và chương** |
| 2.4 | T5–T7 | **M2 theo cụm dạng bài, M3 trên mọi cụm kể cả K01** |
| — | **T10–T11** | **Chạy `dina_clusters.py`, sửa M2/M3 (bước 5)** |
| 2.5 | T7–T8 | `run_sim.py` (cùng C) |
| 3.1 | T9–T11 | Thí nghiệm RQ1; **chạy lại với cụm mới (bước 7)**; báo số câu M2 phải cắt |
| 4.1 | T14–T15 | Lộ trình: **thứ tự theo lớp chương, bài tập và mini-quiz theo lớp dạng bài** |
| 4.6 | T16–T17 | Bài báo 1 (cùng A) |
| 5.2 | T18–T19 | Vận hành can thiệp (cùng E) |

Chịu trách nhiệm các file: `diagnosis/`, `scripts/dina_clusters.py`, `data/dina_clusters_v0.csv`, `path/`, `experiments/`.

### E — Học liệu, Graph-RAG, giao diện

| Mã | Tuần | Việc |
| :---- | :---- | :---- |
| 1.8 | T2–T4 | Pipeline nạp học liệu |
| 2.6 | T5–T8 | Nạp toàn bộ học liệu, `Chunk-[:ABOUT]->Concept`, B1 |
| 3.2 | T9–T11 | B2, B3; **ngữ cảnh LLM gồm dạng bài sai + khái niệm gốc + chương** |
| 3.4 | T11–T12 | Đánh giá RQ2 |
| 4.2 | T14–T16 | Demo Streamlit **hiện kết quả theo chương và theo dạng bài** |
| 5.2 | T18–T19 | Vận hành can thiệp (cùng D) |

Chịu trách nhiệm các file: `ingest/`, `rag/`, `app/`, `docker-compose.yml`.

### Khối lượng việc mới do đồ thị 2 lớp

| Người | Việc mới | Ước tính |
| :---- | :---- | :---- |
| A | Xin duyệt dạng bài, sửa thuyết minh và báo cáo tiến độ | 3–4 giờ |
| B | Duyệt cảnh báo, sửa cạnh, gắn vai trò thứ hai, tag mới | 6–8 giờ |
| C | Gắn vai trò, gắn dạng bài cho câu cũ, đối chiếu Q, sửa bộ sinh | 10–14 giờ |
| D | Sửa M2/M3 theo cụm, chạy lại RQ1 | 8–12 giờ |
| E | Thêm lớp dạng bài vào prompt và demo | 3–5 giờ |

C gánh nhiều việc mới nhất. Nếu C quá tải trong T10–T11, chuyển việc gắn dạng bài cho câu cũ (bước 4) sang B, vì B đã gắn vai trò ở bước 3 nên nắm rõ danh sách dạng bài. Số giờ là ước tính, chưa kiểm chứng.

---

## Định nghĩa, cơ chế và phạm vi

Phần này trả lời 5 câu hỏi phản biện về đề tài. Nội dung của phần này phải được đưa vào thuyết minh (nhiệm vụ 1.3), thành hai mục **"Định nghĩa và giả định"** và **"Phạm vi và hạn chế"**.

### Đ1. "Lỗ hổng kiến thức" được định nghĩa thế nào

Đề tài dùng định nghĩa vận hành theo mô hình chẩn đoán nhận thức DINA và lý thuyết không gian tri thức (KST).

| Thuật ngữ | Định nghĩa | Đo bằng |
| :---- | :---- | :---- |
| **Trạng thái kiến thức** | Mỗi khái niệm k có biến ẩn α\_k \= 1 (đã vững) hoặc 0 (chưa vững) | Xác suất hậu nghiệm P(α\_k \= 1 \| câu trả lời) |
| **Khái niệm yêu cầu** | Khái niệm mà chuẩn đầu ra học phần (CLO) hoặc chương đang học đòi hỏi, qua quan hệ CLO → Concept | Danh sách cố định từ đề cương |
| **Lỗ hổng** | Khái niệm **được yêu cầu** và có P(α\_k \= 1\) \< τ | Ngưỡng τ chọn bằng đường ROC trên dữ liệu mô phỏng, không đặt tay |
| **Lỗ hổng gốc** | Lỗ hổng mà **mọi khái niệm tiên quyết đều đã vững**, gọi là "outer fringe" trong KST | Thuật toán duyệt đồ thị tiên quyết |
| **Độ tin cậy của chẩn đoán** | Với từng sinh viên: xác suất hậu nghiệm của từng khái niệm. Với cả phương pháp: độ chính xác trên học viên mô phỏng có lỗ hổng biết trước | Root-Precision/Recall/F1, Recall@3, AAR (RQ1) |

**Không phải hộp đen:** mỗi kết luận phải kèm **dấu vết bằng chứng**, gồm các câu sai, các khái niệm gắn với câu đó, và đường đi trên đồ thị. Ví dụ:

> Sai câu 12, 15, 31 (đều thuộc dạng bài *Mô phỏng Quick Sort*, cùng gắn *đệ quy*) → *đệ quy* (Chương 1) chưa vững (P \= 0,18) → *QuickSort* (Chương 6) yêu cầu *đệ quy* nên cũng chưa vững → lỗ hổng gốc là *đệ quy*.

Dấu vết bằng chứng nêu cả **dạng bài** (sinh viên sai việc gì) lẫn **chương** (cần học lại ở đâu); xem Đ3b.

### Đ2. Chẩn đoán hoạt động thế nào, và tách "thiếu kiến thức" khỏi "sai sót"

**Graph-RAG không làm chẩn đoán.** Hệ thống có hai tầng tách biệt:

1. **Tầng chẩn đoán** (không dùng LLM): Q-matrix \+ mô hình DINA \+ thuật toán đồ thị. Đầu ra là danh sách lỗ hổng, lỗ hổng gốc, xác suất và dấu vết bằng chứng.  
2. **Tầng Graph-RAG** (dùng LLM): nhận kết quả của tầng 1, tìm học liệu theo đồ thị và viết lời giải thích có trích dẫn. Tầng này không được thay đổi kết quả chẩn đoán.

**Tách thiếu kiến thức khỏi sai sót ngẫu nhiên:**

- DINA có sẵn hai tham số cho mỗi câu: **s (slip)** là xác suất làm sai dù đã biết, **g (guess)** là xác suất làm đúng dù chưa biết.  
- Mỗi khái niệm được đo bằng ít nhất 2–4 câu. Sai 1 câu nhưng đúng các câu khác của cùng khái niệm thì mô hình quy về trượt tay, không kết luận là lỗ hổng.  
- Câu trắc nghiệm có **phương án nhiễu theo lỗi sai điển hình**: mỗi phương án sai ứng với một hiểu lầm cụ thể, ví dụ "nhầm chỉ số bắt đầu từ 1". Chọn phương án nhiễu có chủ đích là bằng chứng của hiểu sai, khác với đoán bừa.

**Quy tắc ánh xạ câu hỏi → khái niệm:**

- Sổ mã với quy tắc *"chỉ gắn khái niệm X khi không thể giải câu này mà thiếu X"*.  
- 2 người gắn nhãn độc lập, Cohen's kappa ≥ 0,61, GVHD phân xử (nhiệm vụ 1.5 và 2.3).

**Kiểm chứng dương tính giả và âm tính giả:**

- Trên học viên mô phỏng: đếm trực tiếp, vì biết đáp án thật.  
- Trên sinh viên thật: giảng viên chấm mù 15–20 hồ sơ (nhiệm vụ 4.4).

**Ngoài phạm vi:** lỗi suy luận nhiều bước, ví dụ sai logic khi tự viết chương trình, không được chẩn đoán. Ghi rõ ở phần hạn chế.

### Đ3. Đồ thị tri thức được xây và kiểm định thế nào

Đồ thị xây theo cách **lai**, và chất lượng được đo bằng số liệu:

1. **Nguồn:** đề cương, giáo trình của trường; đối chiếu độ bao phủ với chương trình khung ACM/IEEE CS2023 để giảm thiên lệch của một người (nhiệm vụ 1.4).  
2. **LLM đề xuất** cạnh tiên quyết theo từng cặp khái niệm (nhiệm vụ 2.1).  
3. **2 người duyệt độc lập**, GVHD phân xử. Đo kappa giữa hai người duyệt.  
4. **Đo độ chính xác của LLM:** precision/recall của cạnh do LLM đề xuất so với đồ thị chuyên gia. Đây là một kết quả nghiên cứu phụ.  
5. **Kiểm tra cấu trúc:** không chu trình, rút gọn bắc cầu (nhiệm vụ 2.2).  
6. **Đo ảnh hưởng khi đồ thị sai:** cố ý thêm/bớt 10–20% cạnh rồi đo độ chính xác chẩn đoán giảm bao nhiêu (nhiệm vụ 2.5, 3.1).  
7. **Kiểm tra bằng dữ liệu thật:** nếu nhiều sinh viên vững khái niệm con mà chưa vững khái niệm cha, cạnh đó bị đánh dấu để xem lại (nhiệm vụ 3.5).

### Đ3b. Đồ thị 2 lớp: chương để dạy, dạng bài để kiểm tra

Một dạng bài thường cần khái niệm của nhiều chương: với dữ liệu v0, 25/45 dạng bài lấy khái niệm từ 2 chương trở lên. Gắn câu hỏi thẳng theo chương thì các câu này bị cắt bớt khái niệm, làm sai Q-matrix. Vì vậy đồ thị có hai lớp, nối với nhau qua **khái niệm**:

```
Câu hỏi ─[:INSTANCE_OF]→ Dạng bài ─[:USES {role}]→ Khái niệm ─[:BELONGS_TO]→ Chương
                                                     │
                                                     └─[:REQUIRES]→ Khái niệm (tiên quyết)
```

| Việc | Dùng lớp nào | Nhiệm vụ |
| :---- | :---- | :---- |
| Danh sách khái niệm, cạnh tiên quyết | Chương | 1.4, 2.1, 2.2 |
| Ma trận đặc tả đề (số câu mỗi chương) | Chương | 1.5 |
| Gắn câu hỏi, sinh dòng Q-matrix mẫu | Dạng bài | 1.5, 2.3 |
| Chia cụm để chạy DINA (M2, M3) | Dạng bài | 2.4 |
| Sinh dữ liệu mô phỏng có cấu trúc giống đề thật | Dạng bài | 1.7, 2.5 |
| Tìm học liệu cho Graph-RAG | Chương | 2.6, 3.2 |
| Chọn bài tập và mini-quiz trong lộ trình | Dạng bài | 4.1 |
| Sắp xếp thứ tự lộ trình | Chương (thứ tự tiên quyết) | 4.1 |
| Giải thích cho sinh viên | Cả hai | 3.2, 4.2 |

**Ba nguyên tắc:**

1. **Chẩn đoán ở mức khái niệm.** Dạng bài chỉ là khuôn để gắn câu hỏi với khái niệm, không có biến ẩn riêng. "Mức thành thạo theo dạng bài" chỉ để báo cáo, được tính từ khái niệm.
2. **Dạng bài không nối thẳng với chương.** Quan hệ dạng bài → chương (`DRAWS_FROM`) được tính ra từ khái niệm mỗi lần nạp.
3. **Chỉ `core` và `variant` vào Q-matrix.** `support` là kiến thức nền, do đồ thị tiên quyết lo.

**Kiểm định lớp dạng bài:** GVHD duyệt danh sách dạng bài; hai người gắn vai trò `core`/`variant`/`support` độc lập, tính kappa (nhiệm vụ 1.5). `scripts/check_two_layer.py` phải báo 0 lỗi trước khi đóng băng.

### Đ4. Chứng minh lộ trình giúp lấp lỗ hổng

| Tầng | Câu hỏi | Cách đo | Nhiệm vụ |
| :---- | :---- | :---- | :---- |
| Trong quá trình học | Từng lỗ hổng có được lấp không | Mức thành thạo trước/sau mỗi bước (mini-quiz \+ BKT), số bước đến khi vững | 4.1, 5.2 |
| Mô phỏng | Thứ tự "gốc trước" có tốt hơn không | So 3 cách xếp: gốc trước / mọi khái niệm chưa vững / ngẫu nhiên hợp lệ | 4.1 |
| Pilot giữa hai nhóm | Có hiệu quả trên sinh viên thật không | Chia nhóm ngẫu nhiên, tiền kiểm và hậu kiểm bằng 2 đề song song, ANCOVA \+ Hedges' g kèm khoảng tin cậy | 5.1–5.4 |
| Pilot trong từng sinh viên | Điểm tăng có rơi đúng chỗ không | So mức tăng điểm ở **các khái niệm từng là lỗ hổng của chính sinh viên đó** với các khái niệm còn lại | 4.5, 5.4 |

Phép đo cuối cùng là bằng chứng mạnh nhất: nếu lộ trình có tác dụng, điểm phải tăng ở đúng những khái niệm hệ thống đã chẩn đoán là lỗ hổng. Phép so nằm trong từng sinh viên, nên ít bị ảnh hưởng bởi cỡ mẫu nhỏ.

**Giới hạn cần nói rõ:** với 20–30 sinh viên mỗi nhóm trong 1–2 tuần, đây là **pilot khả thi**. Nó cho thấy hiệu quả ngắn hạn kèm khoảng tin cậy, không chứng minh hiệu quả lâu dài.

### Đ5. Phạm vi và tính tổng quát

- **Phạm vi có chủ đích:** 1 học phần chính (CTDL\&GT), sinh viên của 1 trường. Đề tài không khẳng định kết quả đại diện cho mọi sinh viên.  
- **Phương pháp không gắn với môn học.** Áp dụng cho môn khác cần 4 đầu vào: danh sách khái niệm, cạnh tiên quyết, danh sách dạng bài (kèm vai trò khái niệm), Q-matrix. Thuật toán chẩn đoán, Graph-RAG và sinh lộ trình giữ nguyên.  
- **Kiểm chứng chuyển giao (RQ4):** áp dụng cho Phương pháp tính, một môn thiên về toán. Đo hai điều:  
  - thứ hạng các phương pháp chẩn đoán có giữ nguyên không;  
  - công sức xây dữ liệu cho môn mới bằng bao nhiêu phần so với CTDL\&GT, tính theo giờ công.  
- **Độ bền theo điều kiện:** mô phỏng chạy trên nhiều mức nhiễu (s, g), số câu mỗi khái niệm, mức sai của Q-matrix và đồ thị.  
- **Lặp lại được:** công bố đồ thị, Q-matrix và mã nguồn đã khử nhận dạng.

**Hạn chế ghi trong báo cáo:**

- cỡ mẫu nhỏ, một trường;  
- thời gian can thiệp ngắn;  
- đồ thị phụ thuộc chuyên gia của một khoa;  
- không chẩn đoán lỗi suy luận nhiều bước;  
- Phương pháp tính chỉ được kiểm chứng bằng mô phỏng, không có pilot.

---

## GĐ0 — Học nền (T1–T3, song song GĐ1)

Mục tiêu: hết tuần 3, mỗi người tự làm được phần việc của mình ở GĐ1–GĐ2 mà không bị kẹt kiến thức cơ bản. Mỗi người dành khoảng **6–8 giờ/tuần** cho phần học này.

### 0.1 Học chung cho cả nhóm (T1–T2)

| Chủ đề | Tài liệu | Học phần nào | Giờ |
| :---- | :---- | :---- | :---- |
| Cách đọc bài báo khoa học | S. Keshav, *How to Read a Paper*: [https\://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf](https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf) | Toàn bộ (2 trang, phương pháp đọc 3 lượt) | 0,5 |
| Quản lý tài liệu tham khảo | Zotero Quick Start: [https\://www\.zotero.org/support/quick\_start\_guide](https://www.zotero.org/support/quick_start_guide) · Google Scholar Help: [https\://scholar.google.com/intl/en/scholar/help.html](https://scholar.google.com/intl/en/scholar/help.html) | Tạo **thư viện nhóm** (group library), cài plugin Word | 1 |
| Viết tổng quan tài liệu | UNC Writing Center, *Literature Reviews*: [https\://writingcenter.unc.edu/tips-and-tools/literature-reviews/](https://writingcenter.unc.edu/tips-and-tools/literature-reviews/) | Toàn bộ | 1 |
| Git và làm việc nhóm | Pro Git: [https\://git-scm.com/book/en/v2](https://git-scm.com/book/en/v2) · \[VI\] Backlog Git tutorial: [https\://backlog.com/git-tutorial/vn/](https://backlog.com/git-tutorial/vn/) · GitHub "About pull requests" và "Quickstart for Projects" (docs.github.com) | Pro Git ch. 2, 3, 5; bản tiếng Việt cho người mới | 4–5 |
| Python dữ liệu | Kaggle Learn Pandas: [https\://www\.kaggle.com/learn/pandas](https://www.kaggle.com/learn/pandas) · NumPy "absolute basics": [https\://numpy.org/doc/stable/user/absolute\_beginners.html](https://numpy.org/doc/stable/user/absolute_beginners.html) | Cả 6 bài Pandas; NumPy phần array, indexing, broadcasting, boolean mask | 6 |
| Đồ thị tri thức là gì | Hogan et al., *Knowledge Graphs*: [https\://kgbook.org/](https://kgbook.org/) | Chương 1–2 | 3 |
| Neo4j cơ bản | GraphAcademy *Neo4j Fundamentals*: [https\://graphacademy.neo4j.com/courses/neo4j-fundamentals/](https://graphacademy.neo4j.com/courses/neo4j-fundamentals/) | Toàn khóa (miễn phí, cần tài khoản) | 2–3 |
| Docker | Docker Get started và Workshop: [https\://docs.docker.com/get-started/workshop/](https://docs.docker.com/get-started/workshop/) | Phần 1–3 và phần 8 "Use Docker Compose" | 3 |

### 0.2 Học riêng theo vai trò (T2–T3)

| Người | Tài liệu bắt buộc | Học phần nào | Giờ |
| :---- | :---- | :---- | :---- |
| **A** | Lakens (2013), *Calculating and reporting effect sizes…*: [https\://www\.frontiersin.org/articles/10.3389/fpsyg.2013.00863/full](https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00863/full) · Lakens, *Improving Your Statistical Inferences*: [https\://lakens.github.io/statistical\_inferences/](https://lakens.github.io/statistical_inferences/) | Bài 2013 toàn bộ; sách: chương effect size, power/sample size, confidence interval | 6 |
| **A** | Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thuvienphapluat.vn) · Thông tư 26/2021/TT-BGDĐT về NCKH sinh viên | Phần định nghĩa, sự đồng ý của chủ thể dữ liệu, dữ liệu nhạy cảm; TT26 toàn bộ (ngắn) | 3 |
| **B** | GraphAcademy *Cypher Fundamentals*: [https\://graphacademy.neo4j.com/courses/cypher-fundamentals/](https://graphacademy.neo4j.com/courses/cypher-fundamentals/) · *Graph Data Modeling Fundamentals*: [https\://graphacademy.neo4j.com/courses/modeling-fundamentals/](https://graphacademy.neo4j.com/courses/modeling-fundamentals/) · Noy & McGuinness, *Ontology Development 101*: [https\://protege.stanford.edu/publications/ontology\_development/ontology101.pdf](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) · \[VI\] Viblo "Tìm hiểu về ngôn ngữ truy vấn Cypher": [https\://viblo.asia/p/tim-hieu-ve-ngon-ngu-truy-van-cypher-gDVK2BmAKLj](https://viblo.asia/p/tim-hieu-ve-ngon-ngu-truy-van-cypher-gDVK2BmAKLj) | Hai khóa GraphAcademy toàn bộ; Ontology 101 các bước 1–7 | 8 |
| **B** | Bài về đồ thị tiên quyết: Liang et al. 2015 [https\://aclanthology.org/D15-1193/](https://aclanthology.org/D15-1193/) · Pan et al. 2017 [https\://aclanthology.org/P17-1133/](https://aclanthology.org/P17-1133/) · ACE (JEDM) [https\://jedm.educationaldatamining.org/index.php/JEDM/article/view/737](https://jedm.educationaldatamining.org/index.php/JEDM/article/view/737) | Đọc lượt 1–2 (tóm tắt, mở đầu, phương pháp) | 4 |
| **C** | Ravand & Robitzsch (2015), *Cognitive Diagnostic Modeling Using R* (PARE): [https\://openpublishing.library.umass.edu/pare/article/id/1498/](https://openpublishing.library.umass.edu/pare/article/id/1498/) · George & Robitzsch (2015), *Cognitive Diagnosis Models in R: A Didactic*: [https\://www\.tqmp.org/RegularArticles/vol11-3/p189/p189.pdf](https://www.tqmp.org/RegularArticles/vol11-3/p189/p189.pdf) | Phần khái niệm Q-matrix, DINA, G-DINA; phần code R chỉ đọc lướt | 5 |
| **C** | scikit-learn `cohen_kappa_score`: [https\://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen\_kappa\_score.html](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) | Đọc tham số, chạy thử ví dụ | 1 |
| **D** | Hai tài liệu DINA của C ở trên · Knowledge Space Theory: [https\://en.wikipedia.org/wiki/Knowledge\_space](https://en.wikipedia.org/wiki/Knowledge_space) và [https\://www\.aleks.com/about\_aleks/knowledge\_space\_theory](https://www.aleks.com/about_aleks/knowledge_space_theory) | DINA; KST phần knowledge state, inner/outer fringe | 5 |
| **D** | pyBKT README: [https\://github.com/CAHLR/pyBKT](https://github.com/CAHLR/pyBKT) · Badrinath et al. 2021: [https\://arxiv.org/abs/2105.00385](https://arxiv.org/abs/2105.00385) · Ví dụ Colab: [https\://github.com/CAHLR/pyBKT-examples](https://github.com/CAHLR/pyBKT-examples) | README các mục Creating and Training Models, Model Prediction and Evaluation, Roster, Parameter Fixing | 4 |
| **D** | NetworkX tutorial (networkx.org) | DiGraph, `is_directed_acyclic_graph`, `topological_sort`, `ancestors`/`descendants`, `transitive_reduction` | 2 |
| **E** | GraphAcademy *Introduction to Vector Indexes and Unstructured Data*: [https\://graphacademy.neo4j.com/courses/llm-vectors-unstructured/](https://graphacademy.neo4j.com/courses/llm-vectors-unstructured/) · *Neo4j & GenerativeAI Fundamentals*: [https\://graphacademy.neo4j.com/courses/genai-fundamentals/](https://graphacademy.neo4j.com/courses/genai-fundamentals/) | Khóa 1: module 2–3. Khóa 2: **module 4** (Vector Retriever, Graph-Enhanced Vector Retriever \= `VectorCypherRetriever`) | 6 |
| **E** | DeepLearning.AI *Knowledge Graphs for RAG*: [https\://www\.deeplearning.ai/short-courses/knowledge-graphs-rag/](https://www.deeplearning.ai/short-courses/knowledge-graphs-rag/) | Bài 2–5 và 8 (khoảng 2 giờ, miễn phí) | 2 |
| **E** | Sentence Transformers quickstart: [https\://sbert.net/docs/quickstart.html](https://sbert.net/docs/quickstart.html) · BGE-M3 model card: [https\://huggingface.co/BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) · \[VI\] Hugging Face LLM Course: [https\://huggingface.co/learn/llm-course/vi/chapter1/1](https://huggingface.co/learn/llm-course/vi/chapter1/1) | Quickstart; model card mục Specs, Usage, FAQ; HF course chương 1 | 4 |
| **E** | Streamlit Get started: [https\://docs.streamlit.io/get-started](https://docs.streamlit.io/get-started) · Tutorial chat app: [https\://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps) | Installation, Fundamentals, First steps | 4 |

**Xong GĐ0 khi:** mỗi người trình bày 10 phút trong buổi họp tuần 3 về phần mình đã học, kèm một notebook hoặc đoạn code chạy được. Ví dụ: B tạo 10 nút và 12 cạnh trong Neo4j; D chạy pyBKT trên dữ liệu mẫu; E tìm vector trên 20 đoạn văn bản.

**Không nên:** học hết mọi khóa trước rồi mới làm. Học đến đâu, áp dụng ngay vào nhiệm vụ GĐ1 đến đó.

---

## GĐ1 — Đăng ký đề tài, tổng quan, nền móng kỹ thuật (T1–T4, 19/10 – 15/11/2026)

### 1.1 Thủ tục và tổ chức nhóm

- **Người:** A · **Tuần:** T1  
- **Cần làm:**  
  1. Lên Phòng KHCN/Quản lý khoa học lấy quy định NCKH sinh viên năm học 2026–2027, biểu mẫu (phiếu đăng ký, thuyết minh), **hạn nộp**, mức kinh phí.  
  2. Chốt giáo viên hướng dẫn (GVHD) và xin xác nhận bằng email.  
  3. Tạo repo GitHub (README, cấu trúc thư mục `data/ ingest/ diagnosis/ simulator/ path/ rag/ app/ experiments/ report/`), bảng Kanban trên GitHub Projects, lịch họp tuần cố định.  
  4. Tạo thư viện nhóm Zotero.  
- **Cần đọc/học:** quy định NCKH của trường; Thông tư 26/2021/TT-BGDĐT; GitHub "Quickstart for Projects".  
- **Sản phẩm:** repo \+ README \+ Kanban; file `docs/quy-dinh-truong.md` ghi hạn nộp và biểu mẫu.  
- **Xong khi:** có hạn nộp chính xác của trường; GVHD đồng ý bằng văn bản hoặc email.  
- **Không nên:** đoán hạn nộp; mọi mốc hành chính phải lấy từ văn bản của trường.

### 1.2 Tổng quan tài liệu

- **Người:** cả nhóm, A chủ trì · **Tuần:** T1–T2

- **Cần làm:**

  1. Mỗi người đọc 6–8 tài liệu thuộc mảng mình (bảng dưới), theo phương pháp 3 lượt của Keshav.  
  2. Điền vào **ma trận tài liệu** chung (Google Sheets): tên, năm, mục tiêu, phương pháp, dữ liệu, kết quả, hạn chế, liên quan đến RQ nào.  
  3. A tổng hợp thành một bảng "khoảng trống nghiên cứu" cho thuyết minh.  
- **Cần đọc** (tổng 30–40 tài liệu, chia theo người):

| Người | Mảng | Tài liệu gợi ý |
| :---- | :---- | :---- |
| B | Đồ thị tiên quyết, đồ thị tri thức giáo dục | Liang 2015, Pan 2017, LectureBank ([https\://arxiv.org/abs/1811.12181](https://arxiv.org/abs/1811.12181)), ACE (JEDM), dataset Junyi, MOOCCubeX |
| C | Chẩn đoán nhận thức, Q-matrix | DINA (Junker & Sijtsma 2001), de la Torre (G-DINA), Ravand & Robitzsch 2015, RCD (SIGIR 2021\) |
| D | Knowledge tracing, KST, lộ trình | Corbett & Anderson 1995 (BKT), Badrinath 2021 (pyBKT), Gervet et al. 2020 (JEDM), Khajah et al. 2016, KST/ALEKS, CSEAL (KDD 2019\) |
| E | RAG, Graph-RAG, gợi ý học liệu | Lewis et al. 2020 (RAG), Microsoft GraphRAG 2024, LightRAG 2024, HippoRAG, KnowLP (AAAI 2026, arXiv 2506.22303), arXiv 2505.10074 |
| A | Phương pháp đánh giá, pilot | CONSORT pilot extension (Eldridge 2016), Lakens 2013, Brooke 1996 (SUS), Landis & Koch 1977 |

- **Sản phẩm:** `report/literature_matrix.xlsx`; thư viện Zotero nhóm.

- **Xong khi:** mỗi RQ có ít nhất 3 tài liệu liên quan; mỗi tài liệu có đủ các cột.

- **Không nên:** trích dẫn bài chưa đọc; trích từ trí nhớ của LLM mà không mở bài gốc kiểm tra.

### 1.3 Thuyết minh đề tài

- **Người:** A viết, cả nhóm góp ý · **Tuần:** T2–T3  
- **Cần làm:**  
  1. Điền phiếu đăng ký và thuyết minh theo mẫu của trường.  
  2. Các phần cốt lõi:  
     - Tính cấp thiết.  
     - Tổng quan và khoảng trống (từ 1.2).  
     - Mục tiêu và RQ1–RQ4.  
     - Phương pháp.  
     - Thiết kế đánh giá, với **tiêu chí thành công khai báo trước**.  
     - Sản phẩm, tiến độ, kinh phí.  
     - Căn cứ pháp lý về dữ liệu: **Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP**.  
     - Mục **"Định nghĩa và giả định"**, lấy từ Đ1–Đ3 ở phần "Định nghĩa, cơ chế và phạm vi".  
     - Sơ đồ **hai tầng**: chẩn đoán (không LLM) → Graph-RAG (tìm học liệu, giải thích). Ghi rõ Graph-RAG không làm chẩn đoán.  
     - Mục **"Phạm vi và hạn chế"**, lấy từ Đ4–Đ5.  
  3. Gửi GVHD bản v1, sửa thành v2.  
- **Cần đọc:** mẫu thuyết minh của trường; ma trận tài liệu 1.2; mục "Đánh giá" trong kế hoạch này.  
- **Sản phẩm:** thuyết minh v2 đã ký.  
- **Xong khi:** GVHD ký; nộp trước hạn của trường (mục tiêu ≤ 06/11/2026).  
- **Không nên:** hứa kết quả không đo được, ví dụ "nâng điểm 30%". Chỉ cam kết những gì có thí nghiệm kiểm chứng.

### 1.4 Danh sách khái niệm CTDL\&GT v0 và lược đồ đồ thị

- **Người:** B · **Tuần:** T1–T3  
- **Cần làm:**  
  1. Từ đề cương và giáo trình CTDL\&GT, liệt kê 60–100 khái niệm. Mỗi khái niệm có: mã, tên tiếng Việt, tên tiếng Anh, định nghĩa 1 câu, chương, và các CLO yêu cầu nó.  
  2. **Đối chiếu độ bao phủ** với chương trình khung ACM/IEEE CS2023, mảng kiến thức về thuật toán và cấu trúc dữ liệu. Ghi lại khái niệm có trong CS2023 mà đề cương của trường không có, và lý do giữ hay bỏ.  
  3. Thiết kế lược đồ 2 lớp (xem Đ3b):  
     - Nút: `Chapter`, `Concept`, `ProblemType` (dạng bài), `Item` (câu hỏi), `Material` (slide/video/bài tập), `Chunk` (đoạn học liệu).  
     - Lớp chương: `(:Concept)-[:BELONGS_TO]->(:Chapter)`, `(:Concept)-[:REQUIRES]->(:Concept)`.  
     - Lớp dạng bài: `(:ProblemType)-[:USES {role}]->(:Concept)`, `role` ∈ {`core`, `variant`, `support`}.  
     - Câu hỏi và học liệu: `(:Item)-[:INSTANCE_OF {variant}]->(:ProblemType)`, `(:Item)-[:ASSESSES]->(:Concept)` (sinh từ Q-matrix), `(:Chunk)-[:ABOUT]->(:Concept)`, `(:Chunk)-[:PART_OF]->(:Material)`.  
     - Cạnh suy ra, không gắn tay: `(:ProblemType)-[:DRAWS_FROM]->(:Chapter)`.  
  4. Lập danh sách dạng bài từ đề cũ, bài tập trong slide và giáo trình; gắn mỗi dạng với khái niệm theo vai trò. Đánh dấu nguồn của từng dạng (`slide`, `đề cũ` hay `đề xuất`) để GVHD duyệt.  
  5. Viết `docker-compose.yml` chạy Neo4j Community. **Ghim phiên bản** image, từ 2026.02 trở lên.  
- **Cần đọc/học:** *Graph Data Modeling Fundamentals* (GraphAcademy); Neo4j Operations Manual mục Docker: [https\://neo4j.com/docs/operations-manual/current/docker/](https://neo4j.com/docs/operations-manual/current/docker/); Ontology 101 các bước 1–4; báo cáo ACM/IEEE *Computer Science Curricula 2023* (CS2023), mảng kiến thức về thuật toán và nền tảng phần mềm.  
- **Sản phẩm:** `data/concepts_v0.csv`, `data/chapters_v0.csv`, `data/problem_types_v0.csv`, `data/problem_concepts_v0.csv`, `report/coverage_cs2023.md`, `db/schema.cypher`, `docker-compose.yml`, `docs/do-thi-2-lop.md`.  
- **Xong khi:** `docker compose up` chạy được trên máy của cả 5 người; ít nhất 60 khái niệm có định nghĩa; `python scripts/check_two_layer.py` báo 0 lỗi; mỗi chương có ít nhất một dạng bài.  
- **Không nên:** dùng tag `latest` cho image Neo4j; dùng AuraDB Free làm nơi lưu chính (tự tạm dừng sau 72 giờ không dùng, bị xóa hẳn nếu tạm dừng quá 30 ngày).

### 1.5 Sổ mã Q-matrix và ma trận đặc tả đề chẩn đoán

- **Người:** C · **Tuần:** T2–T4  
- **Cần làm:**  
  1. Viết **sổ mã (codebook)** gắn nhãn câu hỏi–khái niệm:  
     - định nghĩa từng khái niệm (lấy từ 1.4);  
     - ví dụ dương và ví dụ âm;  
     - quy tắc chính: *chỉ gắn khái niệm X khi không thể giải câu này mà thiếu X*;  
     - quy tắc vai trò trong dạng bài: `core` khi mọi câu của dạng đều cần X; `variant` khi mỗi câu chỉ cần một trong vài khái niệm (ví dụ DFS hoặc BFS); `support` khi X là kiến thức nền đã có cạnh tiên quyết lo.  
  2. Kiểm kê câu hỏi có sẵn: đề cũ, bài tập GVHD cho phép dùng. Ghi dạng bài của từng câu.  
  3. Lập **ma trận đặc tả** (blueprint) cho đề chẩn đoán 40–60 câu theo **hai chiều**: số câu mỗi chương (để đề phủ đều giáo trình) và số câu mỗi dạng bài (để mỗi cụm DINA có đủ câu). Mỗi khái niệm có ít nhất 2 câu.  
  4. **Gắn vai trò độc lập:** C và một người khác gắn `core`/`variant`/`support` cho các cạnh dạng bài → khái niệm mà không trao đổi, tính kappa, GVHD phân xử.  
  5. Lập **danh sách lỗi sai điển hình** cho mỗi khái niệm, ví dụ "nhầm chỉ số bắt đầu từ 1", "quên điều kiện dừng đệ quy". Hỏi GVHD và tham khảo đáp án sai thường gặp trong bài làm cũ. Danh sách này dùng để viết phương án nhiễu ở nhiệm vụ 2.3 (xem Đ2).  
- **Cần đọc/học:** Ravand & Robitzsch 2015 phần Q-matrix; sổ mã mẫu trong các nghiên cứu gán nhãn (tìm "annotation guideline codebook"); tài liệu về thiết kế câu trắc nghiệm có phương án nhiễu chẩn đoán (tìm "diagnostic distractors multiple-choice misconceptions").  
- **Sản phẩm:** `data/codebook_v0.md`, `data/item_inventory.csv`, `data/blueprint.csv`, `data/misconceptions_v0.csv`.  
- **Xong khi:** mỗi chương và mỗi dạng bài có kế hoạch số câu; mỗi khái niệm trong đề có ít nhất 2 câu dự kiến; mỗi khái niệm có ít nhất 1 lỗi sai điển hình; có kappa gắn vai trò dạng bài.  
- **Không nên:** gắn mọi khái niệm "có liên quan" vào một câu. Q-matrix gắn quá nhiều khái niệm làm hỏng chẩn đoán.

### 1.6 Bộ chẩn đoán baseline M1 và hàm tìm nút gốc

- **Người:** D · **Tuần:** T2–T4  
- **Cần làm:**  
  1. Định nghĩa giao diện chung: `diagnose(responses, Q, G) -> {mastery: dict, weak: set, roots: list, evidence: dict}`. Trong đó `mastery` là xác suất đã vững của từng khái niệm, `evidence` ghi với mỗi nút gốc: các câu sai liên quan và đường đi trên đồ thị (xem Đ1, "dấu vết bằng chứng").  
  2. Cài **M1**: mức thành thạo mỗi khái niệm \= trung bình hậu nghiệm Beta-Binomial của tỉ lệ đúng có trọng số; "yếu" khi dưới ngưỡng (tạm 0,6).  
  3. Cài hàm **outer fringe**: nút gốc là khái niệm *chưa vững* mà *mọi tiên quyết đều đã vững*.  
  4. Viết unit test trên đồ thị đồ chơi 10 nút, 5 ca dựng tay có đáp án nút gốc.  
- **Cần đọc/học:** KST (Wikipedia, mục fringe); NetworkX `ancestors`, `predecessors`; pytest getting started (docs.pytest.org).  
- **Sản phẩm:** thư mục `diagnosis/` \+ `tests/test_diagnosis.py`.  
- **Xong khi:** 5/5 ca kiểm thử đúng nút gốc.  
- **Không nên:** nhúng ngưỡng 0,6 cứng trong code. Để thành tham số, vì ngưỡng sẽ được chọn lại bằng ROC ở GĐ3.

### 1.7 Bộ sinh học viên mô phỏng

- **Người:** C · **Tuần:** T3–T4  
- **Cần làm:**  
  1. Với mỗi học viên ảo: chọn 1–3 **nút gốc**. Nút gốc và toàn bộ khái niệm phụ thuộc vào nó (hậu duệ) là "chưa vững", còn lại "vững".  
  2. Sinh câu trả lời theo DINA: câu đòi hỏi các khái niệm đều vững thì đúng với xác suất 1 − s (s: trượt tay), ngược lại đúng với xác suất g (đoán mò).  
  3. Lưu kèm "đáp án thật" (nút gốc, trạng thái) để chấm bộ chẩn đoán.  
  4. Kiểm tra: sinh 1.000 học viên, ước lượng lại s và g.  
- **Cần đọc/học:** George & Robitzsch 2015 phần DINA; NumPy random (`numpy.random.default_rng`); tham khảo hàm `simGDINA` của gói R GDINA (đọc tài liệu, không bắt buộc cài R).  
- **Sản phẩm:** `simulator/` \+ notebook kiểm tra.  
- **Xong khi:** s, g ước lượng lại lệch không quá ±0,05 so với giá trị đặt.  
- **Không nên:** đọc code bộ chẩn đoán của D trước khi viết xong bộ sinh.

### 1.8 Pipeline nạp học liệu

- **Người:** E · **Tuần:** T2–T4  
- **Cần làm:**  
  1. Đọc slide/PDF bằng PyMuPDF, mỗi trang một chunk, giữ số trang.  
  2. Lấy transcript video bằng `youtube-transcript-api` (`YouTubeTranscriptApi().fetch(video_id, languages=['vi','en'])`), cắt chunk 30–90 giây, giữ `start_sec`.  
  3. Chuẩn hóa Unicode NFC cho tiếng Việt.  
  4. Nhúng thử 50 chunk bằng BGE-M3 (`SentenceTransformer("BAAI/bge-m3")`, 1024 chiều) và lưu vào Neo4j.  
- **Cần đọc/học:**  
  - PyMuPDF Tutorial: [https\://pymupdf.readthedocs.io/en/latest/tutorial.html](https://pymupdf.readthedocs.io/en/latest/tutorial.html) và Recipes Text.  
  - youtube-transcript-api README: [https\://github.com/jdepoix/youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api).  
  - Cypher Manual "Vector indexes": [https\://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/](https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/).  
- **Sản phẩm:** `ingest/` \+ 50 chunk mẫu có metadata.  
- **Xong khi:** mỗi chunk có `source` và `page` hoặc `start_sec`; embedding lưu và truy vấn được trong Neo4j.  
- **Không nên:** chạy lấy transcript trên máy chủ cloud (YouTube chặn IP cloud); cắt chunk mất số trang hoặc mốc giây, vì sau này không trích dẫn được.

### Cổng M1 (15/11/2026)

- [ ] Thuyết minh đã nộp  
- [ ] Docker Compose chạy trên 5 máy  
- [ ] `concepts_v0.csv` có ≥ 60 khái niệm  
- [ ] M1 và bộ sinh mô phỏng chạy được trên đồ thị đồ chơi  
- [ ] 50 chunk mẫu có embedding trong Neo4j

---

## GĐ2 — Dữ liệu và đồ thị, đóng băng phiên bản 1 (T5–T8, 16/11 – 13/12/2026)

### 2.1 Xây cạnh tiên quyết bằng LLM và chuyên gia duyệt

- **Người:** B (+ một người duyệt thứ hai, \+ GVHD phân xử) · **Tuần:** T5–T6  
- **Cần làm:**  
  1. Với các cặp khái niệm trong cùng chương hoặc chương liền kề, hỏi LLM: *"A có phải tiên quyết **trực tiếp** của B không?"*. Yêu cầu trả JSON `{"is_prereq": bool, "reason": "..."}`.  
  2. Bỏ các cặp LLM trả lời "có" theo cả hai chiều, hoặc lý do mơ hồ.  
  3. B và một người khác duyệt độc lập danh sách cạnh. GVHD phân xử chỗ bất đồng.  
  4. Tính Cohen's kappa giữa hai người duyệt; tính precision/recall của cạnh do LLM đề xuất so với đồ thị chuyên gia cuối cùng.  
- **Cần đọc/học:**  
  - Gemini API "Structured output": [https\://ai.google.dev/gemini-api/docs/structured-output](https://ai.google.dev/gemini-api/docs/structured-output). Bản mới dùng `response_format` với `schema`; validate bằng Pydantic.  
  - Bài ACE (JEDM) phần quy trình chuyên gia duyệt cạnh.  
  - `cohen_kappa_score` của scikit-learn.  
- **Sản phẩm:** `data/edges_llm.csv`, `data/edges_expert_v1.csv`, `report/edge_kappa.md`.  
- **Xong khi:** kappa cạnh ≥ 0,61 (mức "substantial" theo Landis & Koch); có số precision/recall của LLM.  
- **Không nên:** đưa cạnh LLM vào đồ thị mà không người duyệt; gửi dữ liệu sinh viên thật cho Gemini bản miễn phí (Google dùng dữ liệu tầng miễn phí để cải thiện sản phẩm).

### 2.2 Kiểm tra và đóng băng đồ thị v1

- **Người:** B · **Tuần:** T6–T7  
- **Cần làm:**  
  1. Kiểm tra không có chu trình (`nx.is_directed_acyclic_graph`).  
  2. Rút gọn bắc cầu (`nx.transitive_reduction`): bỏ cạnh A→C nếu đã có A→B→C.  
  3. Nạp vào Neo4j bằng Cypher `MERGE`.  
  4. Vẽ hình đồ thị cho báo cáo; gắn tag git `graph-v1`.  
- **Cần đọc/học:** NetworkX DAG algorithms; GraphAcademy *Cypher Fundamentals* phần MERGE.  
- **Sản phẩm:** đồ thị v1 trong Neo4j, hình vẽ, tag `graph-v1`.  
- **Xong khi:** không có chu trình; mọi khái niệm có đường đi từ ít nhất một nút nguồn.  
- **Không nên:** sửa đồ thị sau khi đóng băng mà không ghi `CHANGELOG`.

### 2.3 Ngân hàng câu hỏi và Q-matrix v1

- **Người:** C (+ một người gắn nhãn thứ hai, \+ GVHD phân xử) · **Tuần:** T5–T8  
- **Cần làm:**  
  1. Viết hoặc thu thập 150–250 câu: trắc nghiệm, đọc code, tự luận ngắn. Với câu trắc nghiệm, mỗi phương án sai ứng với một lỗi trong `misconceptions_v0.csv`, ghi mã lỗi vào cột riêng. Mỗi câu ghi thêm `problem_id` (dạng bài) và `variant` nếu có; dòng Q-matrix mẫu lấy từ `data/problem_q_template_v0.csv`, người gắn nhãn vẫn sửa theo sổ mã. Câu không thuộc dạng bài nào thì phải thêm dạng bài mới trước, vì M2/M3 chia cụm theo dạng bài (nhiệm vụ 2.4).  
  2. **Vòng thử:** 2 người gắn nhãn độc lập 15% số câu, sửa sổ mã theo chỗ bất đồng.  
  3. **Vòng chính:** gắn nhãn toàn bộ, tính kappa, phân xử với GVHD.  
  4. Soạn nháp hai **đề song song A/B** cho pilot (cùng ma trận đặc tả, không trùng câu).  
- **Cần đọc/học:**  
  - Kappa và các chỉ số kèm theo: PABAK, tỉ lệ khớp nguyên dòng. Q-matrix phần lớn là số 0, khiến kappa có thể thấp một cách giả tạo; PABAK hiệu chỉnh việc này.  
  - Landis & Koch 1977 (bảng phân mức kappa).  
- **Sản phẩm:** `data/items_v1.csv`, `data/Q_v1.csv`, `report/kappa_report.md`, nháp `formA`/`formB`.  
- **Xong khi:** kappa gộp ≥ 0,61 ở vòng chính (tính trước khi thảo luận); có kappa từng khái niệm và PABAK; mỗi khái niệm trong đề có ≥ 2 câu.  
- **Không nên:** để hai người gắn nhãn trao đổi trước khi tính kappa.

### 2.4 Chẩn đoán M2 (DINA theo cụm dạng bài) và M3 (DINA ràng buộc theo đồ thị)

- **Người:** D · **Tuần:** T5–T7  
- **Vì sao chia theo cụm, không theo chương:** một dạng bài thường cần khái niệm của nhiều chương, ví dụ Quick Sort cần cả `C06_05` (chương 6) và chia để trị `C01_10` (chương 1). Chạy DINA theo chương thì câu hỏi loại này phải bị cắt bớt khái niệm, làm sai Q-matrix. Chia theo cụm thì mỗi câu hỏi nằm trọn trong một cụm.  
- **Cần làm:**  
  1. **Chia cụm:** chạy `python scripts/dina_clusters.py --write`. Hai khái niệm cùng cụm khi có một dạng bài đánh giá cả hai (vai trò `core`/`variant` trong `data/problem_concepts_v0.csv`). Kết quả ghi vào `data/dina_clusters_v0.csv`, cột `model` cho biết cụm chạy được mô hình nào. Với dữ liệu v0: 20 cụm, 19 cụm có ≤ 6 khái niệm, riêng cụm **K01** có 23 khái niệm trải 5 chương.  
  2. **M2:** chạy DINA không ràng buộc riêng từng cụm có 2^K ≤ 2^15. Cụm K01 có 2^23 ≈ 8,4 triệu trạng thái, quá lớn cho M2. Với K01, M2 tạm chạy theo chương bên trong cụm, câu hỏi nối nhiều chương bị cắt về chương chứa khái niệm `core` đầu tiên. Ghi rõ việc cắt này là **hạn chế của M2**, và báo cáo số câu bị cắt.  
  3. **M3:** chạy trên đúng các cụm của bước 1, chỉ cho phép những trạng thái hợp lệ theo đồ thị: đã chưa vững một khái niệm thì mọi khái niệm phụ thuộc vào nó cũng chưa vững. Cụm K01 chỉ còn 17.272 trạng thái hợp lệ, nên M3 chạy được trên cả cụm mà không phải cắt câu nào. Sau đó lấy outer fringe làm nút gốc.  
  4. Dùng EduCDM (`EMDINA`), hoặc tự viết thuật toán EM khoảng 100 dòng nếu EduCDM không đáp ứng. M3 cần danh sách trạng thái tự chọn nên nhiều khả năng phải tự viết.  
  5. Đối chiếu kết quả M2 với gói R GDINA trên cùng dữ liệu mô phỏng (nếu cài được R).  
  6. Chạy lại bước 1 mỗi khi đổi dạng bài, vai trò hoặc cạnh tiên quyết. Nếu có cụm bị đánh dấu `TACH` (cả 2^K lẫn số trạng thái hợp lệ đều > 2^15), xem các dạng bài "nối chương" mà script in ra để tách cụm.  
- **Cần đọc/học:**  
  - EduCDM: [https\://github.com/bigdata-ustc/EduCDM](https://github.com/bigdata-ustc/EduCDM), chạy ví dụ `examples/DINA/EM/`. Thư viện không còn phát hành mới nên phải ghim phiên bản.  
  - George & Robitzsch 2015 phần ước lượng EM.  
  - `docs/do-thi-2-lop.md` (đồ thị 2 lớp: dạng bài và chương).  
- **Sản phẩm:** `diagnosis/dina.py`, `data/dina_clusters_v0.csv`, notebook đối chiếu.  
- **Xong khi:** trên dữ liệu mô phỏng, độ chính xác phân loại khái niệm (AAR) của M2 lệch ≤ 0,02 so với GDINA, hoặc so với tham số thật nếu không có R; M3 chạy được trên mọi cụm, kể cả K01; có số câu bị cắt ở M2.  
- **Không nên:** chạy DINA một lần cho toàn bộ 60–100 khái niệm; chia cụm bằng tay thay vì chạy script.

### 2.5 Khung thí nghiệm mô phỏng

- **Người:** D \+ C · **Tuần:** T7–T8  
- **Cần làm:**  
  1. Viết `experiments/run_sim.py` chạy bằng một lệnh, cố định seed. Lưới điều kiện:  
     - s, g ∈ {0,05; 0,1; 0,2; 0,3};  
     - số câu mỗi khái niệm ∈ {2; 4; 6};  
     - phương pháp M0 (khái niệm điểm thấp nhất), M1, M2, M3;  
     - 1.000 học viên mỗi điều kiện.  
  2. Chỉ số: Root-Precision/Recall/F1, Hit@1, Recall@3, MRR, AAR, kèm khoảng tin cậy bootstrap.  
  3. Cờ làm hỏng dữ liệu: lật 5–10% ô Q-matrix; thêm/bớt 10–20% cạnh đồ thị; gán sai dạng bài cho 5–10% câu.  
  4. Câu hỏi mô phỏng được sinh **theo dạng bài**: mỗi câu ảo thuộc một dạng bài, dòng Q lấy từ `data/problem_q_template_v0.csv`. Như vậy dữ liệu mô phỏng có cùng cấu trúc nhiều chương như đề thật, và M2/M3 chạy trên đúng các cụm của 2.4.  
  5. Thêm **bộ sinh thứ hai** không phải DINA, ví dụ mô hình logistic. Nếu chỉ dùng DINA vừa sinh dữ liệu vừa chẩn đoán thì M2/M3 được lợi thế "sân nhà".  
- **Cần đọc/học:** bootstrap confidence interval (Lakens, chương CI); joblib để chạy song song.  
- **Sản phẩm:** `experiments/run_sim.py`.  
- **Xong khi:** một điều kiện mẫu chạy dưới 10 phút; chạy lại cho kết quả giống hệt.

### 2.6 Nạp toàn bộ học liệu và baseline B1

- **Người:** E · **Tuần:** T5–T8  
- **Cần làm:**  
  1. Nạp toàn bộ slide và video. Video không có phụ đề thì dùng PhoWhisper (`vinai/PhoWhisper-small`, âm thanh 16 kHz) qua `transformers` pipeline.  
  2. Tạo vector index (1024 chiều, cosine).  
  3. Tạo liên kết `Chunk-[:ABOUT]->Concept`: LLM gợi ý, người kiểm lại.  
  4. Viết **B1**: tra học liệu chỉ theo nhãn khái niệm, không dùng embedding.  
- **Cần đọc/học:**  
  - PhoWhisper: [https\://github.com/VinAIResearch/PhoWhisper](https://github.com/VinAIResearch/PhoWhisper).  
  - neo4j-graphrag user guide, mục "DB Operations" (tạo và nạp vector index): [https\://neo4j.com/docs/neo4j-graphrag-python/current/user\_guide\_rag.html](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html).  
- **Sản phẩm:** kho học liệu đã lập chỉ mục; `rag/b1_tag_lookup.py`.  
- **Xong khi:** ≥ 90% chunk có metadata trang hoặc giây; kiểm ngẫu nhiên 50 liên kết ABOUT thì ≥ 85% đúng.  
- **Không nên:** dùng `db.index.vector.queryNodes` trong code mới. Hàm này bị đánh dấu deprecated từ Neo4j 2026.04; dùng mệnh đề `SEARCH` hoặc API của neo4j-graphrag theo đúng phiên bản đã ghim.

### 2.7 Phiếu đồng ý và kế hoạch quản lý dữ liệu

- **Người:** A · **Tuần:** T5–T7  
- **Cần làm:**  
  1. Soạn **phiếu đồng ý** 1 trang A4:  
     - mục đích tách riêng, mỗi mục một ô tick (làm bài chẩn đoán / dùng hệ thống / ghi log / khảo sát);  
     - dữ liệu thu những gì, mã bí danh;  
     - ai được xem, nơi lưu, thời hạn lưu (đến nghiệm thu \+ 12 tháng);  
     - quyền rút khỏi nghiên cứu;  
     - cam kết không ảnh hưởng điểm môn học.  
  2. Hỏi Phòng KHCN đề tài có cần hội đồng đạo đức rà soát không, xin trả lời bằng văn bản.  
  3. Viết kế hoạch quản lý dữ liệu (DMP): bí danh hóa ngay khi thu, khóa giải bí danh lưu riêng trên ổ của trường, log tối thiểu.  
  4. Chuẩn bị slide bảo vệ thuyết minh.  
- **Cần đọc/học:** Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP, các phần về sự đồng ý và dữ liệu nhạy cảm. Nghiên cứu khoa học *không* thuộc trường hợp được miễn xin đồng ý; log hành vi trên dịch vụ trực tuyến có thể bị coi là dữ liệu nhạy cảm.  
- **Sản phẩm:** `docs/consent_form.docx`, `docs/DMP.md`, slide bảo vệ.  
- **Xong khi:** GVHD duyệt; có văn bản trả lời của Phòng KHCN.

### 2.8 Nháp Chương 1 (Tổng quan)

- **Người:** A · **Tuần:** T8  
- **Cần làm:** viết Chương 1 từ ma trận tài liệu, chia 4 mảng: đồ thị tiên quyết, chẩn đoán nhận thức và knowledge tracing, Graph-RAG, gợi ý học liệu và lộ trình; kết bằng khoảng trống mà đề tài lấp.  
- **Sản phẩm:** `report/ch1.md`.  
- **Xong khi:** đủ 4 mảng, mọi trích dẫn có trong Zotero.

### Cổng M2 (13/12/2026)

- [ ] `graph-v1`, `Q_v1`, kho học liệu **đóng băng**; mọi thay đổi sau mốc này phải ghi changelog  
- [ ] Kappa cạnh và kappa Q-matrix đã báo cáo  
- [ ] M1, M2, M3 và `run_sim.py` chạy được  
- [ ] Phiếu đồng ý đã được duyệt

---

## GĐ3 — Thí nghiệm RQ1, RQ2 và báo cáo tiến độ (T9–T13, 14/12/2026 – 17/01/2027)

### 3.1 Thí nghiệm mô phỏng RQ1

- **Người:** D (+ C) · **Tuần:** T9–T11  
- **Cần làm:**  
  1. Chạy toàn bộ lưới điều kiện ở 2.5, gồm cả thí nghiệm làm hỏng Q/đồ thị và bộ sinh thứ hai.  
  2. Vẽ đường ROC để chọn ngưỡng cho M1 (thay cho 0,6 đặt tay).  
  3. So sánh M3 với M1 bằng kiểm định ghép cặp (Wilcoxon hoặc McNemar).  
- **Cần đọc/học:** scikit-learn `roc_curve`; Lakens chương CI; cách đọc kiểm định ghép cặp.  
- **Sản phẩm:** bảng, biểu đồ, khoảng tin cậy bootstrap trong `experiments/results/`.  
- **Xong khi:** đủ mọi ô của lưới; có kết luận RQ1 theo tiêu chí khai báo trước: M3 \> M1 về Root-F1, khoảng tin cậy 95% của hiệu số không chứa 0 khi s, g ≤ 0,2.

### 3.2 Graph-RAG B2, B3 và lời giải thích có trích dẫn

- **Người:** E · **Tuần:** T9–T11  
- **Cần làm:**  
  1. **B2:** tìm vector trên toàn kho (`VectorRetriever`).  
  2. **B3:** từ khái niệm yếu, mở rộng 0–2 bước trên đồ thị, gom các Chunk liên quan, rồi xếp hạng bằng `vector.similarity.cosine`. Hoặc dùng `VectorCypherRetriever` với `retrieval_query`.  
  3. Ba hệ B1/B2/B3 dùng **chung** embedder, reranker, LLM, prompt và k; chỉ khác phạm vi tìm.  
  4. LLM nhận các nguồn đánh số \[S1\], \[S2\]… kèm trang/phút và trả JSON `{explanation, citations}`. Hậu kiểm: mọi \[S\#\] phải nằm trong ngữ cảnh đã đưa vào.  
  5. Ngữ cảnh đưa cho LLM gồm cả hai lớp: dạng bài sinh viên làm sai (lớp dạng bài) và khái niệm gốc kèm chương của nó (lớp chương). Lời giải thích theo khuôn: *"Bạn sai dạng X vì chưa vững khái niệm Y, học ở Chương Z [S1]"*. Phạm vi tìm học liệu của B3 vẫn xuất phát từ khái niệm, không từ dạng bài.  
  6. LLM: Gemini Flash-Lite khi phát triển; Qwen chạy local qua Ollama (`OllamaLLM`) cho dữ liệu thật.  
- **Cần đọc/học:**  
  - neo4j-graphrag user guide: Quickstart, "Vector Retriever", "Vector Cypher Retriever", "Using Another LLM Model", "Structured Output with LLMs". `retrieval_query` dùng biến `node` và `score`; nên trả về thuộc tính, không trả cả nút.  
  - Ollama Structured Outputs: [https\://docs.ollama.com/capabilities/structured-outputs](https://docs.ollama.com/capabilities/structured-outputs).  
  - GraphAcademy *GenAI Fundamentals* module 4\.  
- **Sản phẩm:** thư mục `rag/` chứa B1, B2, B3.  
- **Xong khi:** ba hệ chạy chung cấu hình; 0 trích dẫn ngoài ngữ cảnh lọt qua hậu kiểm.  
- **Không nên:** dùng hybrid retriever (vector \+ full-text) cho B3, vì loại này không nhận bộ lọc; tự viết tham số không có trong tài liệu neo4j-graphrag.

### 3.3 Bộ gold set đánh giá học liệu

- **Người:** C \+ B · **Tuần:** T9–T10  
- **Cần làm:**  
  1. Tạo 40–60 tình huống: tập khái niệm yếu \+ các câu làm sai.  
  2. Gộp top-10 của B1, B2, B3 cho mỗi tình huống, ẩn tên hệ.  
  3. Hai người chấm độc lập mức liên quan 0–3; tính kappa.  
- **Cần đọc/học:** `cohen_kappa_score(weights='linear')` cho thang thứ bậc.  
- **Sản phẩm:** `data/gold_set.csv`, báo cáo kappa.  
- **Xong khi:** kappa ≥ 0,61; mỗi tình huống có ít nhất 3 tài liệu liên quan.

### 3.4 Đánh giá RQ2

- **Người:** E · **Tuần:** T11–T12  
- **Cần làm:**  
  1. Tính Precision@5 (tự viết vài dòng), nDCG@10 (`sklearn.metrics.ndcg_score(k=10)`), Recall@10.  
  2. Kiểm định ghép cặp Wilcoxon hoặc bootstrap.  
  3. RAGAS faithfulness cho lời giải thích của B2/B3, soát tay 30 mẫu vì LLM-judge chưa được kiểm định cho tiếng Việt.  
  4. Phân tích lỗi 10 tình huống B3 thua.  
- **Cần đọc/học:** scikit-learn `ndcg_score`; RAGAS "Available metrics": [https\://docs.ragas.io/en/stable/concepts/metrics/available\_metrics/](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) (ghim phiên bản).  
- **Sản phẩm:** bảng RQ2 \+ phân tích lỗi.  
- **Xong khi:** có kết luận RQ2 theo tiêu chí đã khai báo: B3 \> B2 về nDCG@10, khoảng tin cậy không chứa 0\.

### 3.5 Thu dữ liệu đề chẩn đoán thật

- **Người:** A \+ C · **Tuần:** T10 (dời sang T14 nếu chưa có quyết định duyệt)  
- **Cần làm:**  
  1. Chỉ thu khi **đã có quyết định duyệt đề tài và phiếu đồng ý đã ký**.  
  2. 30–60 sinh viên tình nguyện làm đề 40–60 câu, dùng mã bí danh, không thu tên.  
  3. Khóa giải bí danh lưu riêng.  
  4. **B kiểm tra đồ thị bằng dữ liệu thật** (xem Đ3): với mỗi cạnh A → B, đếm số sinh viên vững B mà chưa vững A. Cạnh có tỉ lệ này cao bất thường bị đánh dấu để GVHD xem lại. Mọi thay đổi ghi vào `CHANGELOG`.  
- **Sản phẩm:** `data/responses_real.csv` (đã bí danh hóa); `report/edge_consistency.md`.  
- **Xong khi:** ≥ 30 bài hợp lệ.  
- **Không nên:** để giảng viên đang dạy lớp đó trực tiếp mời sinh viên (sinh viên khó từ chối).

### 3.6 Báo cáo tiến độ giữa kỳ

- **Người:** A · **Tuần:** T11–T12  
- **Cần làm:** viết theo mẫu của trường: đã làm gì, kết quả sơ bộ RQ1/RQ2, rủi ro, điều chỉnh.  
- **Xong khi:** GVHD ký; nộp đúng hạn trường.

### 3.7 Nháp Chương 2 và phần mô phỏng của Chương 4

- **Người:** A \+ D · **Tuần:** T12–T13 (giảm tải vì thi)  
- **Cần làm:** Chương 2 trình bày DINA, KST, BKT, Graph-RAG; Chương 4 phần kết quả mô phỏng.  
- **Sản phẩm:** `report/ch2.md`, `report/ch4_sim.md`.  
- **Xong khi:** GVHD góp ý vòng 1\.

### Cổng M3 (17/01/2027)

- [ ] RQ1 (mô phỏng) có kết quả cuối  
- [ ] RQ2 (đánh giá offline) có kết quả cuối  
- [ ] Báo cáo tiến độ đã nộp  
- [ ] Đủ số liệu cho bài báo 1, không phụ thuộc pilot

---

## GĐ4 — Lộ trình, demo, Phương pháp tính, chuẩn bị pilot (T14–T17, 18/01 – 14/02/2027)

### 4.1 Module sinh lộ trình và cập nhật BKT

- **Người:** D · **Tuần:** T14–T15  
- **Cần làm:**  
  1. Lấy các nút gốc và các khái niệm chưa vững cần học trước chúng. Sắp xếp topo, nút gốc trước. Hòa thì ưu tiên khái niệm có nhiều khái niệm phụ thuộc hơn.  
  2. Mỗi bước gồm 1–2 học liệu (từ B3), 2–3 bài tập và mini-quiz 3–5 câu. Thứ tự các bước lấy từ lớp chương (cạnh tiên quyết); bài tập và câu mini-quiz lấy từ lớp dạng bài: chọn các dạng có khái niệm của bước đó là `core`, ưu tiên dạng ít khái niệm `core` khác để mini-quiz đo đúng khái niệm đang học.  
  3. Sau mini-quiz, cập nhật mức thành thạo bằng BKT. Tham số: g ≈ 0,2–0,25 với câu 4 lựa chọn, s ≈ 0,1, hoặc fit trên dữ liệu mô phỏng.  
  4. Xử lý "kẹt": sai 2 lần liên tiếp thì đổi học liệu hoặc bài tập thay thế.  
  5. Mô phỏng so sánh 3 cách xếp thứ tự: topo mọi nút chưa vững / gốc trước / ngẫu nhiên hợp lệ.  
- **Cần đọc/học:**  
  - pyBKT README mục Roster (`update_state`, `get_mastery_prob`) và Parameter Fixing.  
  - Bulut et al. 2023, *An introduction to Bayesian knowledge tracing with pyBKT* (Psych 5(3)).  
- **Sản phẩm:** `path/` \+ kết quả mô phỏng lộ trình.  
- **Xong khi:** có bảng so sánh 3 cách theo số bước đến khi vững và % đạt mục tiêu trong N bước; 100% lộ trình đúng thứ tự tiên quyết (có test tự động).  
- **Không nên:** dùng deep knowledge tracing hay học tăng cường. Với vài chục sinh viên, BKT và mô hình đơn giản cho kết quả ngang hoặc tốt hơn (Gervet et al. 2020).

### 4.2 Demo Streamlit đầu-cuối

- **Người:** E · **Tuần:** T14–T16  
- **Cần làm:**  
  1. Luồng: nhập mã bí danh → làm đề chẩn đoán → kết quả theo hai góc nhìn: theo chương (đồ thị khái niệm tô màu vững/chưa vững/nút gốc) và theo dạng bài (dạng nào làm tốt, dạng nào sai, do khái niệm nào) → lộ trình → học liệu có link tới trang hoặc phút (`youtu.be/<id>?t=<giây>`) → mini-quiz.  
  2. Log tối thiểu: chỉ những trường cần cho phân tích.  
  3. Docker Compose đủ dịch vụ: Neo4j, app, Ollama tùy chọn.  
  4. Gắn tag `v1.0`.  
- **Cần đọc/học:** Streamlit Tutorials (session state, multipage); Docker Compose overview: [https\://docs.docker.com/compose/](https://docs.docker.com/compose/).  
- **Sản phẩm:** tag `v1.0`.  
- **Xong khi:** 3–5 sinh viên dùng thử không gặp lỗi chặn; khởi động bằng một lệnh trên máy sạch.

### 4.3 Phương pháp tính (RQ4, mức nhẹ)

- **Người:** B \+ C · **Tuần:** T14–T15  
- **Cần làm:**  
  1. 30–40 khái niệm, cạnh tiên quyết theo đúng quy trình 2.1–2.2. Chuỗi chính: sai số → giải phương trình phi tuyến → hệ phương trình tuyến tính → nội suy → đạo hàm và tích phân số. Thêm vài khái niệm đầu vào từ Giải tích và Đại số tuyến tính.  
  2. Danh sách dạng bài Phương pháp tính (ví dụ: tính sai số tuyệt đối/tương đối, chia đôi, Newton, Gauss, nội suy Lagrange, hình thang/Simpson) và vai trò khái niệm, theo cùng quy trình Đ3b. Chạy `check_two_layer.py` và `dina_clusters.py` trên dữ liệu môn này.  
  3. 80–100 câu hỏi \+ Q-matrix, mỗi câu gắn dạng bài.  
  4. Chạy lưới mô phỏng rút gọn, chỉ M1 so với M3.  
  5. **Ghi lại số giờ công** để so với CTDL\&GT, tách riêng: khái niệm và cạnh / dạng bài / câu hỏi và Q-matrix.  
- **Sản phẩm:** `data/ppt_graph.csv`, `data/ppt_Q.csv`, bảng RQ4.  
- **Xong khi:** đồ thị không chu trình; có kappa; thứ hạng M3/M1 so được với RQ1; có số giờ công.  
- **Không nên:** để Phương pháp tính lấn sang thời gian pilot. Nếu cuối T15 chưa có đồ thị hợp lệ thì cắt, ghi vào hướng phát triển.

### 4.4 Giáo viên chấm mù

- **Người:** A \+ 2–3 giảng viên · **Tuần:** T14–T15  
- **Cần làm:**  
  1. 15–20 hồ sơ thật. Với mỗi hồ sơ: kết quả chẩn đoán, và top-5 học liệu của 3 phương pháp, gắn nhãn trung tính A/B/C và xáo thứ tự riêng từng hồ sơ.  
  2. Học liệu chấm thang 0–3; "nguyên nhân gốc có hợp lý không" chấm Likert 1–5.  
  3. Phân tích: Precision@5 (mức ≥ 2), nDCG@5, Friedman \+ Wilcoxon hậu kiểm, độ đồng thuận giữa giảng viên (Kendall's W hoặc Krippendorff's alpha).  
- **Cần đọc/học:** cách thiết kế chấm mù; `scipy.stats.friedmanchisquare`.  
- **Sản phẩm:** dữ liệu chấm \+ phân tích.

### 4.5 Chuẩn bị gói pilot

- **Người:** A · **Tuần:** T15  
- **Cần làm:**  
  1. Hoàn thiện đề A/B song song. Mỗi khái niệm trong phạm vi pilot có **ít nhất 2 câu ở mỗi đề**, để tính được điểm theo từng khái niệm (cần cho phép đo trong từng sinh viên ở Đ4 và 5.4).  
  2. Script chia nhóm **ngẫu nhiên phân tầng** theo điểm tiền kiểm, có seed; do người không tham gia tuyển sinh viên chạy.  
  3. **SUS tiếng Việt:** dịch xuôi, một người khác dịch ngược, so với bản gốc, thử với 3–5 sinh viên.  
  4. Thêm 2–3 câu TAM về "mức hữu ích" và 2 câu hỏi mở.  
  5. Mời giảng viên ngoài nhóm coi thi và chấm mù.  
- **Cần đọc/học:**  
  - MeasuringU SUS guide: [https\://measuringu.com/sus/](https://measuringu.com/sus/) (cách tính điểm, mốc trung bình 68).  
  - CONSORT extension cho pilot (Eldridge et al. 2016).  
- **Sản phẩm:** gói pilot.  
- **Xong khi:** GVHD duyệt; tiêu chí đi tiếp (≥ 70% sinh viên làm hậu kiểm) đã ghi trong kế hoạch phân tích.

### 4.6 Bài báo 1

- **Người:** A \+ D (+ cả nhóm) · **Tuần:** T16–T17 (Tết)  
- **Cần làm:**  
  1. Viết bài về: đồ thị \+ Q-matrix (kèm kappa) \+ kết quả mô phỏng chẩn đoán (RQ1).  
  2. Nộp tạp chí khoa học của trường hoặc kỷ yếu hội nghị sinh viên có ISBN.  
  3. Khóa mã `v1.0` cho pilot, chỉ sửa lỗi chặn.  
- **Cần đọc/học:** hướng dẫn tác giả của nơi định nộp; 2–3 bài cùng tạp chí làm mẫu cấu trúc.  
- **Sản phẩm:** bản thảo đã nộp.  
- **Xong khi:** có xác nhận đã nộp.

### Cổng M4 (14/02/2027)

- [ ] Demo `v1.0` đóng băng  
- [ ] RQ4 có kết quả (hoặc ghi rõ đã cắt)  
- [ ] Giáo viên chấm mù xong  
- [ ] Bài báo 1 đã nộp  
- [ ] Gói pilot sẵn sàng

---

## GĐ5 — Pilot và báo cáo tổng kết (T18–T21, 15/02 – 14/03/2027)

### 5.1 Tuyển sinh viên và tiền kiểm

- **Người:** A (C hỗ trợ tuyển; người mời không phải giảng viên đang dạy lớp) · **Tuần:** T18  
- **Cần làm:** tuyển 40–60 sinh viên, ký phiếu đồng ý; làm tiền kiểm (đề A hoặc B, hoán vị); chia nhóm ngẫu nhiên phân tầng; hướng dẫn nhóm dùng hệ thống.  
- **Sản phẩm:** danh sách bí danh, điểm tiền kiểm.  
- **Xong khi:** ghi lại tỉ lệ tuyển; khóa bí danh lưu riêng trên ổ của trường.

### 5.2 Vận hành can thiệp

- **Người:** E \+ D · **Tuần:** T18–T19  
- **Cần làm:** nhóm can thiệp dùng hệ thống 10–14 ngày; theo dõi log, sửa lỗi chặn; nhóm đối chứng học như bình thường.  
- **Sản phẩm:** log (số phiên, số phút, số mục đã khắc phục, **mức thành thạo trước và sau mỗi bước của lộ trình**).  
- **Xong khi:** hệ thống không ngừng quá 4 giờ; log đủ trường để phân tích.

### 5.3 Hậu kiểm và khảo sát

- **Người:** A \+ giảng viên ngoài nhóm · **Tuần:** T20  
- **Cần làm:** hậu kiểm bằng đề còn lại; SUS \+ UMUX-Lite/TAM \+ câu hỏi mở; sau đó mở quyền dùng hệ thống cho nhóm đối chứng.  
- **Xong khi:** ≥ 70% sinh viên làm hậu kiểm.

### 5.4 Phân tích RQ3

- **Người:** A \+ C · **Tuần:** T20–T21  
- **Cần làm:**  
  1. **Phân tích chính:** ANCOVA, điểm hậu kiểm theo nhóm, có kiểm soát điểm tiền kiểm. Code: `pingouin.ancova(data, dv='post', between='group', covar='pre')`.  
  2. Hedges' g kèm khoảng tin cậy 95%: `pingouin.compute_effsize(..., eftype='hedges')`.  
  3. **Phân tích độ nhạy:** Mann-Whitney U \+ rank-biserial r.  
  4. **Phép đo trong từng sinh viên** (nhóm can thiệp, xem Đ4): với mỗi sinh viên, tính mức tăng điểm (hậu kiểm − tiền kiểm) ở các khái niệm từng được chẩn đoán là lỗ hổng, và ở các khái niệm còn lại. So hai mức tăng bằng kiểm định Wilcoxon ghép cặp, báo cáo hiệu số trung vị kèm khoảng tin cậy. Làm tương tự với nhóm đối chứng để làm mốc so sánh.  
  5. **Chỉ để mô tả:** Hake normalized gain; SUS ± CI so với 68; Cronbach's alpha của SUS.  
  6. Viết kết quả dạng "ước lượng ± khoảng tin cậy", gọi đúng tên là **pilot khả thi**. Với 20 sinh viên mỗi nhóm, pilot chỉ phát hiện được hiệu quả rất lớn.  
- **Cần đọc/học:**  
  - pingouin `ancova`: [https\://pingouin-stats.org/generated/pingouin.ancova.html](https://pingouin-stats.org/generated/pingouin.ancova.html) và `compute_effsize`.  
  - statsmodels formula (`ols('post ~ C(group) + pre')`) để đối chiếu.  
  - Lakens 2013\.  
- **Sản phẩm:** `experiments/analysis_pilot.ipynb`, bảng RQ3.  
- **Xong khi:** phân tích đúng kế hoạch đã khai báo; mọi điểm làm khác kế hoạch đều ghi rõ.  
- **Không nên:** kết luận "hệ thống làm tăng điểm" nếu khoảng tin cậy chứa 0; thử nhiều kiểm định rồi chỉ báo cáo cái có ý nghĩa.

### 5.5 Báo cáo tổng kết

- **Người:** cả nhóm, A tổng hợp · **Tuần:** T19–T21  
- **Cần làm:**  
  1. Cấu trúc theo mẫu của trường:  
     - Mở đầu;  
     - Ch1 Tổng quan;  
     - Ch2 Cơ sở lý thuyết và phương pháp;  
     - Ch3 Hệ thống và dữ liệu;  
     - Ch4 Thực nghiệm (RQ1–RQ4);  
     - Kết luận và hướng phát triển;  
     - Phụ lục: phiếu đồng ý, sổ mã, đề A/B, bảng số liệu.  
  2. Bản ẩn danh (không tên sinh viên, giảng viên, trường) để dự giải.  
  3. Slide bảo vệ.  
  4. Phát hành đồ thị, Q-matrix và mã nguồn đã khử nhận dạng trên GitHub.  
- **Sản phẩm:** báo cáo \+ tóm tắt \+ slide \+ bản phát hành.  
- **Xong khi:** GVHD ký; nộp trước 14/03/2027.

---

## Lịch hành chính (tính từ 15/10/2026)

| Mốc | Thời gian dự kiến | Người | Ghi chú |
| :---- | :---- | :---- | :---- |
| Lấy quy định, biểu mẫu, hạn nộp, kinh phí; hỏi về rà soát đạo đức | 16–23/10/2026 | A | Bắt buộc tự xác minh với trường |
| Nộp phiếu đăng ký \+ thuyết minh | ≤ 06/11/2026, hoặc theo hạn trường | A | Chưa kiểm chứng hạn của trường |
| Xét duyệt thuyết minh, quyết định giao đề tài | Khoảng T11–T12/2026 | A | Chưa kiểm chứng |
| Phiếu đồng ý được duyệt, trước khi thu dữ liệu | T11/2026 | A | Theo Luật 91/2025 và NĐ 356/2025 |
| Báo cáo tiến độ | 28/12/2026 – 10/01/2027 | A | Chưa kiểm chứng |
| Nộp bài báo 1 | 01–14/02/2027 | A \+ D | Hạn của nơi nộp chưa kiểm chứng |
| Nộp báo cáo tổng kết | ≤ 14/03/2027 | A |  |
| Phản biện, nghiệm thu | Khoảng T4–T6/2027 | Cả nhóm | Chưa kiểm chứng |
| Giải sinh viên NCKH Bộ GD&ĐT 2027 | Nộp khoảng 30/5–30/6/2027 nếu giống năm 2025; báo cáo ẩn danh | A | Theo TT45/2020; lịch 2027 chưa kiểm chứng |
| Euréka lần 29 (2027) | Khởi động khoảng T7–T8/2027 | A | Lịch 2027 chưa kiểm chứng |

Thang chấm giải sinh viên NCKH của Bộ (TT45/2020) gồm: tổng quan 10, nội dung 20, phương pháp 15, kết quả 40, trình bày 5, công bố 10\. **Kết quả và công bố chiếm một nửa điểm**, nên bài báo 1 ở GĐ4 rất quan trọng.

---

## Kiểm tra cuối cùng (trước khi nộp báo cáo tổng kết)

- [ ] Mọi API dùng trong code có trong tài liệu chính thức của phiên bản đã ghim (Neo4j, neo4j-graphrag, pyBKT, EduCDM, Gemini, Ollama). Tìm trong code các hàm deprecated như `db.index.vector.queryNodes`.  
- [ ] `requirements.txt` và `docker-compose.yml` ghim phiên bản; không có `latest`.  
- [ ] `run_sim.py` chạy lại cho đúng số liệu trong báo cáo (cùng seed).  
- [ ] Test tự động: chẩn đoán đúng 5 ca dựng tay; 100% lộ trình đúng thứ tự tiên quyết; 0 trích dẫn ngoài ngữ cảnh.  
- [ ] Dữ liệu phát hành không chứa tên, MSSV hay khóa giải bí danh.  
- [ ] Báo cáo có mục "Định nghĩa và giả định" và "Phạm vi và hạn chế" khớp với phần Đ1–Đ5; mọi kết quả chẩn đoán trong demo hiển thị xác suất và dấu vết bằng chứng.  
- [ ] Mọi tài liệu trích dẫn đã mở bài gốc kiểm tra, có trong Zotero.  
- [ ] Mọi điểm làm khác kế hoạch phân tích đã ghi rõ trong báo cáo.

## Các điểm chưa kiểm chứng

- Hạn nộp, biểu mẫu, kinh phí, lịch nghiệm thu của trường nhóm.  
- Lịch nghỉ Tết 2027 theo lịch trường.  
- Có cần hội đồng đạo đức rà soát hay không.  
- Lịch giải Bộ GD&ĐT 2027, Euréka 2027; nguyên văn điều kiện thời gian công bố trong TT45/2020.  
- Kỹ thuật: mệnh đề `SEARCH … WHERE` có hỗ trợ `IN` không; EduCDM chạy ổn khi số khái niệm mỗi chương lớn hơn 20 không; giới hạn tốc độ của Gemini bản miễn phí (các nguồn mâu thuẫn).  
- Số câu tối thiểu mỗi khái niệm để DINA cho kết quả tin cậy (tra thêm de la Torre).  
- Chưa có bản SUS tiếng Việt đã được kiểm định; chưa có bản Python của hàm `Qval`.  
- Chưa kiểm tra CS2023 có danh sách khái niệm CTDL\&GT đủ chi tiết để đối chiếu từng khái niệm hay chỉ ở mức chủ đề.  
- Số giờ học là ước tính; các khóa GraphAcademy không ghi thời lượng.