# E — Học liệu, Graph-RAG, demo: hướng dẫn chi tiết từng việc

**Vai trò:** E phụ trách các việc sau.
- Graph-RAG: ba hệ B1, B2, B3.
- Lời giải thích có trích dẫn, dùng ngữ cảnh của cả hai lớp.
- Đánh giá RQ2.
- Demo Streamlit, Docker.
- Gắn tag mã `v*`.
- Vận hành hệ thống trong pilot.

**Nguyên tắc riêng của E:**
- Ba hệ B1, B2, B3 dùng **chung** embedder, reranker, LLM, prompt và k. Ba hệ chỉ khác nhau ở phạm vi tìm kiếm.
- Dữ liệu thật (log, câu trả lời) không được gửi tới LLM trên mạng. Khi chạy với sinh viên thật, dùng Ollama chạy cục bộ.

Mỗi việc có năm phần: **Ý tưởng**, **Cách làm**, **Sản phẩm**, **Xong khi**, **Lỗi hay gặp**.

---

## Kiến thức dùng chung trong file này

### Lược đồ đồ thị
- `(a:Concept)-[:REQUIRES]->(b:Concept)` nghĩa là **học a cần vững b** (theo chú thích trong `init_db.py`). Đi theo chiều mũi tên là đi về phía tiên quyết.
- Các quan hệ khác:
  - `(:Concept)-[:BELONGS_TO]->(:Chapter)`
  - `(:ProblemType)-[:USES {role}]->(:Concept)`
  - `(:Chunk)-[:ABOUT]->(:Concept)`, làm ở nhiệm vụ 2.6.

### Vector index
Vector index cho Chunk (tạo ở 2.6; nếu chưa có thì thêm vào `db/schema.cypher`):
```cypher
CREATE VECTOR INDEX chunk_embedding IF NOT EXISTS
FOR (c:Chunk) ON c.embedding
OPTIONS {indexConfig: {`vector.dimensions`: 768, `vector.similarity_function`: 'cosine'}};
```
Số chiều phải đúng với embedder đang dùng.

---

## Tuần 0 (29/12 – 03/01)

### E0.1 Hoàn thiện B2 và B3 (3.2)

**Ý tưởng.**
- **B2** tìm vector trên toàn bộ kho học liệu.
- **B3** chỉ tìm trong học liệu gắn với khái niệm yếu và các tiên quyết của nó (0–2 bước trên đồ thị), rồi xếp hạng theo độ giống.

Giả thuyết của RQ2: thu hẹp phạm vi bằng đồ thị thì ra học liệu đúng hơn.

**Cách làm.**

1. **Câu truy vấn chung cho cả ba hệ** (`rag/query.py`). Ghép tên các khái niệm yếu và đề bài các câu làm sai thành một chuỗi, rồi embed một lần. Ba hệ dùng chung vector này.

2. **B2** (`rag/b2.py`), dùng `neo4j-graphrag`:
   ```python
   from neo4j_graphrag.retrievers import VectorRetriever
   retriever = VectorRetriever(driver, index_name="chunk_embedding", embedder=embedder,
                               return_properties=["chunk_id", "text", "source", "page", "t_sec"])
   result = retriever.search(query_text=query, top_k=K_CANDIDATES)
   ```
   Kiểm tra tên tham số trong tài liệu của phiên bản `neo4j-graphrag` đã ghim. Không tự đặt tham số không có trong tài liệu.

3. **B3** (`rag/b3.py`). Viết thẳng bằng Cypher để kiểm soát được phạm vi tìm:
   ```cypher
   MATCH (c:Concept) WHERE c.concept_id IN $weak
   MATCH (c)-[:REQUIRES*0..2]->(n:Concept)          // chính nó và tiên quyết đến 2 bước
   MATCH (ch:Chunk)-[:ABOUT]->(n)
   WITH DISTINCT ch
   RETURN ch.chunk_id AS chunk_id, ch.text AS text, ch.source AS source, ch.page AS page, ch.t_sec AS t_sec,
          vector.similarity.cosine(ch.embedding, $qvec) AS score
   ORDER BY score DESC LIMIT $k
   ```
   - `$qvec` là vector của câu truy vấn ở bước 1.
   - Ghi trong báo cáo: B3 dùng `vector.similarity.cosine` (hàm Cypher của Neo4j 5) thay cho `VectorCypherRetriever`, vì cần lọc trước theo đồ thị.
   - Có thể làm theo cách tương đương là `VectorCypherRetriever` với `retrieval_query`. Nhưng vector index tìm trên toàn kho rồi mới lọc, nên dễ thiếu kết quả khi phạm vi hẹp.

4. **Xếp hạng lại (nếu dùng):** cả ba hệ lấy `K_CANDIDATES = 20` ứng viên, cho qua cùng một reranker, rồi lấy `k = 10`. Ghi cấu hình vào `rag/config.yaml`, cả ba hệ đọc chung file này.

5. **Lời giải thích dùng ngữ cảnh hai lớp** (`rag/explain.py`):
   1. **Lấy ngữ cảnh từ kết quả chẩn đoán:**
      - nút gốc `c` và chương của nó: `MATCH (c:Concept {concept_id:$c})-[:BELONGS_TO]->(h:Chapter) RETURN h.name_vi`;
      - các dạng bài sinh viên làm sai: lấy `problem_id` của các câu sai, kèm `name_vi` của dạng bài;
      - dấu vết bằng chứng (`evidence`) do D xuất.
   2. **Đánh số nguồn:**
      - lấy top-3 đến top-5 học liệu của B3 (hoặc của hệ đang thử);
      - đánh số `[S1]`, `[S2]`…;
      - mỗi nguồn ghi tên tài liệu kèm trang hoặc phút.
   3. **Prompt.** Gồm ba phần.
      - **Phần hệ thống:**
        - chỉ dùng thông tin trong các nguồn được đưa;
        - mỗi câu khẳng định phải có trích dẫn `[S#]`;
        - viết tiếng Việt, tối đa 120 từ.
      - **Phần ngữ cảnh:**
        - khuôn mẫu: *"Bạn sai dạng X vì chưa vững khái niệm Y, học ở Chương Z [S1]"*;
        - các nguồn đã đánh số.
      - **Yêu cầu trả về JSON:** `{"explanation": str, "citations": [str]}`.
        - Ollama: truyền JSON schema vào tham số `format` (xem trang Structured Outputs của Ollama).
        - Gemini: dùng `response_schema`.
   4. **Hậu kiểm (bắt buộc).**
      - Tìm mọi `[S\d+]` trong `explanation` bằng regex.
      - Mọi trích dẫn tìm được và mọi phần tử của `citations` đều phải thuộc các nguồn đã đưa vào.
      - Nếu sai: gọi LLM lại một lần.
      - Nếu vẫn sai: bỏ những câu chứa trích dẫn lạ, và ghi log `citation_violation`.

**Sản phẩm:** `rag/b1.py`, `rag/b2.py`, `rag/b3.py`, `rag/explain.py`, `rag/config.yaml`, `tests/test_citations.py`.
**Xong khi:** ba hệ chạy chung cấu hình; trên 50 tình huống thử, 0 trích dẫn ngoài ngữ cảnh lọt qua hậu kiểm.
**Lỗi hay gặp:**
- **Hybrid retriever cho B3:** không dùng, vì loại này không nhận bộ lọc.
- **Trả cả nút trong `retrieval_query`:** chỉ nên trả thuộc tính.
- **Đổi prompt cho riêng một hệ:** ba hệ phải dùng cùng một prompt.

---

## Tuần 1 (04/01 – 10/01, thi)

### E1.1 Đánh giá RQ2 (3.4)

**Ý tưởng.** So B1, B2, B3 trên gold set do B và C chấm. Câu hỏi chính: B3 có tốt hơn B2 về nDCG@10 không?

**Cách làm** (`experiments/rq2.py`).

**1. Chạy và chấm.**
- Với mỗi tình huống trong `gold_set.csv`, chạy ba hệ và lấy top-10.
- Tra điểm gold của từng học liệu trả về.
- Học liệu không có trong gold thì coi là chưa chấm:
  - ghi số lượng học liệu chưa chấm;
  - nếu hơn 10%, nhờ B và C chấm bổ sung.

**2. Chỉ số.**
   ```python
   import numpy as np
   def p_at_5(scores):   return np.mean(np.array(scores[:5]) >= 2)
   def recall_at_10(scores, n_rel_total): return sum(s >= 2 for s in scores[:10]) / n_rel_total
   def ndcg_at_10(scores, pool_scores):
       # scores: điểm gold của các học liệu theo đúng thứ tự hệ trả về
       # pool_scores: điểm gold của mọi học liệu trong pool của tình huống (để tính thứ tự lý tưởng)
       dcg = sum((2 ** s - 1) / np.log2(i + 2) for i, s in enumerate(scores[:10]))
       ideal = sorted(pool_scores, reverse=True)[:10]
       idcg = sum((2 ** s - 1) / np.log2(i + 2) for i, s in enumerate(ideal))
       return dcg / idcg if idcg else 0.0
   ```
   - `n_rel_total` là số học liệu có điểm ≥ 2 trong toàn bộ pool của tình huống.
   - Thứ tự lý tưởng phải lấy từ cả pool, không chỉ từ 10 học liệu mà hệ trả về. Nếu chỉ lấy từ 10 học liệu đó, một hệ trả về toàn học liệu kém nhưng xếp đúng thứ tự vẫn được nDCG = 1.
   - `sklearn.metrics.ndcg_score` mà kế hoạch (3) nhắc tới chỉ dùng để đối chiếu trên một ca mà pool trùng với danh sách trả về.

**3. Kiểm định.**
- Ghép cặp theo tình huống, dùng `scipy.stats.wilcoxon(ndcg_B3, ndcg_B2)`.
- Tính khoảng tin cậy 95% của hiệu số trung bình bằng bootstrap, 10.000 lần.

**4. Tiêu chí kết luận** (đã khai báo trước): B3 > B2 về nDCG@10, và khoảng tin cậy không chứa 0.

**5. Faithfulness.**
- Chạy RAGAS faithfulness trên lời giải thích của B2 và B3; ghim phiên bản RAGAS.
- **Soát tay 30 mẫu** vì LLM-judge chưa được kiểm định cho tiếng Việt: với mỗi câu khẳng định, đánh dấu "nguồn có ủng hộ" hoặc "không".
- Báo cáo mức trùng khớp giữa RAGAS và chấm tay.

---

## Tuần 2 (11/01 – 17/01, thi)

### E2.1 Phân tích lỗi và kết luận RQ2
**Chọn tình huống.** Lấy 10 tình huống B3 thua B2 nhiều nhất về nDCG@10.

**Gán nhóm nguyên nhân.** Mỗi tình huống gán một nhóm:
- mở rộng đồ thị kéo vào tiên quyết không liên quan;
- học liệu thiếu nhãn `ABOUT`;
- chunk quá dài, chứa nhiều chủ đề;
- câu truy vấn kém;
- gold set chấm lệch.

**Ghi kết quả.** Viết bảng và kết luận vào `docs/rq2.md` trước 17/01.

### E2.2 Khung demo Streamlit
```
app/
├── Home.py              # nhập bí danh
├── pages/
│   ├── 1_Lam_de.py
│   ├── 2_Ket_qua.py
│   └── 3_Lo_trinh.py
└── lib/
    ├── db.py            # driver Neo4j, dùng @st.cache_resource
    ├── state.py         # khởi tạo st.session_state: alias, answers, diag, path, step
    └── log.py           # ghi log
```
- **Đăng nhập:** chỉ nhận bí danh có trong danh sách được phép (`data/real/allowed.csv`).
- **Quyền theo nhóm:** cờ `config.allow_group` quyết định nhóm nào được dùng hệ thống. Trong pilot chỉ nhóm can thiệp được dùng; nhóm đối chứng được mở sau 23/02.

---

## Tuần 3 (18/01 – 24/01)

### E3.1 Luồng demo đầy đủ (4.2)

**Ý tưởng.** Sinh viên phải thấy được ba điều:
- mình yếu ở đâu (theo chương);
- vì sao làm sai (theo dạng bài);
- nên học gì trước (lộ trình).

**Cách làm.**

1. **Trang Làm đề.**
   - Hiện câu hỏi trong đề chẩn đoán của hệ thống, mỗi câu dùng `st.radio`, nộp bằng một `st.form`.
   - Khi nộp, gọi M3 của D (`diag.dina_graph.diagnose(responses)`).
   - Dùng tham số s, g đã ước lượng trên dữ liệu đợt 1. **Không ước lượng lại cho từng sinh viên.**

2. **Trang Kết quả.** Hai tab.
   - **Theo chương.** Vẽ đồ thị khái niệm bằng `st.graphviz_chart`:
     - mỗi chương là một `subgraph cluster_CHxx`;
     - màu nút: xanh = vững (p ≥ 0,5), đỏ = chưa vững, cam viền đậm = nút gốc;
     - nhãn nút ghi tên khái niệm kèm p.
   - **Theo dạng bài.** Một bảng với các cột:
     - dạng bài;
     - số câu đúng / tổng số câu;
     - khái niệm gây sai (nút gốc nằm trong số khái niệm `core` của dạng đó);
     - chương của khái niệm đó.

   Mỗi kết quả hiện kèm xác suất và dấu vết bằng chứng (yêu cầu của danh mục kiểm tra cuối), cùng lời giải thích có trích dẫn từ `rag/explain.py`.

3. **Trang Lộ trình.**
   - Mỗi bước là một thẻ, gồm:
     - khái niệm và chương;
     - 1–2 học liệu có link tới đúng trang hoặc phút (`https://youtu.be/<id>?t=<giây>`);
     - 2–3 bài tập;
     - mini-quiz 3–5 câu.
   - Nộp mini-quiz thì gọi `path.bkt.bkt_update`, cập nhật p, rồi chuyển bước theo quy tắc của D (vững khi p ≥ 0,95; kẹt thì đổi học liệu).

4. **Log** (SQLite tại `data/real/logs.sqlite`, nằm trong thư mục không commit). Chỉ ghi các trường cần cho phân tích:
   - `sessions(alias, start, end)`;
   - `steps(alias, step, concept_id, p_before, p_after, quiz_correct, ts)`;
   - `events(alias, ts, type, detail)`, gồm cả `citation_violation` và lỗi.

5. **Lưu sẵn lời giải thích.** Lời giải thích chỉ phụ thuộc vào (nút gốc, tập dạng bài làm sai), nên lưu kết quả lại theo khóa đó. Như vậy giảm thời gian chờ khi dùng Ollama chạy cục bộ.

**Sản phẩm:** demo chạy hết luồng trên máy của nhóm.

---

## Tuần 4 (25/01 – 31/01)

### E4.1 Chọn nơi chạy hệ thống cho pilot — quyết định trước 31/01
Sinh viên pilot cần truy cập từ xa trong 7 ngày, còn dữ liệu là dữ liệu thật. Có ba phương án, ưu tiên theo thứ tự:
1. **Máy chủ của trường hoặc khoa**, nếu xin được. A hỏi giúp.
2. **Một máy của nhóm chạy liên tục** (RAM ≥ 16 GB nếu chạy Ollama), mở ra ngoài qua dịch vụ tunnel mà nhóm chọn.
3. **Dịch vụ cloud miễn phí:** chỉ dùng khi đã xác nhận được nơi lưu dữ liệu, và GVHD đồng ý, vì dữ liệu sinh viên sẽ đi qua bên thứ ba.

Ghi phương án đã chọn và lý do vào `docs/pilot/ha-tang.md`. Cập nhật phiếu đồng ý nếu dữ liệu được lưu ngoài trường.

### E4.2 Docker Compose đầy đủ và bản v0.9
1. **Thêm dịch vụ vào `docker-compose.yml`:**
   - `app`: build từ `app/Dockerfile`, chạy `streamlit run app/Home.py`, cổng 8501;
   - `ollama`: đặt trong `profiles: ["llm"]` để là tùy chọn.

   Ghim phiên bản image, không dùng `latest`.
2. **Thử trên máy sạch.** Clone repo mới, chạy `docker compose up -d`, mở `http://localhost:8501`. Ghi mọi bước phải làm tay vào README, rồi tìm cách bỏ bớt.
3. **Thử với người dùng.** Mời 3–5 sinh viên (không thuộc danh sách pilot) dùng thử 20 phút. Mỗi lỗi ghi một issue với nhãn `chặn` hoặc `không chặn`.

### E4.3 Top-5 học liệu cho hồ sơ chấm mù
- Với mỗi hồ sơ D chọn, chạy B1, B2, B3 lấy top-5 mỗi hệ.
- Xuất file theo mẫu của A: `profile, system, rank, chunk_id, text, source`.
- Gửi A cùng lúc với D, trước 31/01.

---

## Tuần 5 (01/02 – 07/02, Tết)

### E5.1 Chương 3 — phần hệ thống và Graph-RAG
Viết `report/ch3_system.md` gồm:
1. **Kiến trúc tổng thể:** một hình gồm Neo4j, các module diag, path, rag và app.
2. **Pipeline nạp học liệu (2.6):**
   - cách chia chunk;
   - cách gắn `ABOUT`;
   - số chunk theo từng chương.
3. **B1, B2, B3:**
   - mô tả ba hệ và bảng cấu hình chung;
   - câu Cypher của B3.
4. **Lời giải thích:** prompt, khuôn hai lớp, hậu kiểm trích dẫn.
5. **Giao diện:** 3 ảnh màn hình.
6. **Ghi log và bảo vệ dữ liệu.**

### E5.2 Sửa lỗi sau lượt thử
Sửa hết các issue có nhãn `chặn`. Issue `không chặn` thì sửa nếu mỗi cái mất dưới 1 giờ.

---

## Tuần 6 (08/02 – 14/02, Tết)

### E6.1 Gắn tag `v1.0` và khóa mã
1. Chạy `pytest` toàn bộ repo, rồi thử lại trên máy sạch.
2. Gắn tag: `git tag -a v1.0 -m "Bản dùng cho pilot"`, rồi `git push origin v1.0`.
3. Từ đây đến hết pilot chỉ sửa lỗi chặn. Mỗi lần sửa gắn tag `v1.0.1`, `v1.0.2`…, kèm một dòng trong `CHANGELOG`.
4. Triển khai lên hạ tầng đã chọn ở E4.1. Chạy thử từ một mạng khác (4G điện thoại).

### E6.2 Chương 4 — phần RQ2
Viết `report/ch4_rq2.md` gồm:
- bảng ba chỉ số;
- kết quả kiểm định và khoảng tin cậy;
- faithfulness, so sánh RAGAS với chấm tay;
- phân tích lỗi.

---

## Tuần 7 (15/02 – 21/02)

### E7.1 Vận hành can thiệp (cùng D)
1. **Ngày 15/02:**
   - nhận danh sách nhóm từ B, ghi `allowed.csv` chỉ gồm nhóm can thiệp;
   - nhận `diag_pre.csv` từ D, nạp để mỗi sinh viên có sẵn kết quả và lộ trình ngay khi đăng nhập;
   - **không bắt sinh viên làm lại đề chẩn đoán**.
2. **Ngày 16/02:** cùng A hướng dẫn sinh viên; trực nhóm chat báo lỗi.
3. **Mỗi ngày đến 22/02:**
   - kiểm tra hệ thống đang chạy;
   - xem log lỗi;
   - sao lưu `logs.sqlite` sang ổ của trường.

   Nếu hệ thống dừng thì phải chạy lại trong vòng 4 giờ, theo tiêu chí của 5.2.

---

## Tuần 8 (22/02 – 28/02)

### E8.1 Mở hệ thống cho nhóm đối chứng
Sau buổi hậu kiểm 23/02, thêm nhóm đối chứng vào `allowed.csv`. Nhóm đối chứng dùng hệ thống ngoài phạm vi phân tích, nên log của họ đánh dấu riêng.

### E8.2 Danh mục kiểm tra cuối (phần kỹ thuật)
- Mọi API đã dùng có trong tài liệu của phiên bản đã ghim: Neo4j, neo4j-graphrag, Ollama, Gemini, RAGAS.
- Tìm và thay các hàm đã cũ: `git grep -n "db.index.vector.queryNodes"`.
- `requirements.txt` và `docker-compose.yml` không có `latest`.
- Test 0 trích dẫn ngoài ngữ cảnh chạy qua.

### E8.3 Slide và video demo
- 3–4 slide phần hệ thống: kiến trúc, B3, kết quả RQ2, ảnh giao diện.
- Quay video demo 3 phút, dùng dữ liệu giả, để dự phòng khi trình chiếu trực tiếp bị lỗi lúc bảo vệ.
