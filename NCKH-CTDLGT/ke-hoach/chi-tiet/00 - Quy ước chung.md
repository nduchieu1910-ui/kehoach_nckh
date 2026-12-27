# 00 — Quy ước chung cho cả nhóm

Đọc file này trước file của riêng mình. Các file A–E đều dùng tên thư mục, định dạng dữ liệu và quy trình ở đây, nên không nhắc lại.

| File | Người |
| :---- | :---- |
| `A - Trưởng nhóm.md` | A |
| `B - Đồ thị 2 lớp.md` | B |
| `C - Câu hỏi, Q-matrix, mô phỏng.md` | C |
| `D - Chẩn đoán và lộ trình.md` | D |
| `E - Graph-RAG và demo.md` | E |

Lịch tổng theo tuần: `../Lịch công việc theo tuần (29-12-2026 – 28-02-2027).md`.

---

## 1. Bức tranh chung: dữ liệu đi qua những ai

```
            B: lớp chương                     C: câu hỏi + Q-matrix
   concepts_v0 + REQUIRES ──┐          items_v1 (problem_id, variant)
                            ├──► graph-v1.1 ◄─── Q_v1.1 ◄── problem_q_template
   problem_types + roles ───┘          │                │
            B + C (kappa)              │                │
                                       ▼                ▼
                        D: chẩn đoán M1 / M2 theo cụm / M3
                           đầu vào: Q, đồ thị, câu trả lời
                           đầu ra: P(vững) từng khái niệm, nút gốc
                                       │
                 ┌─────────────────────┼─────────────────────┐
                 ▼                     ▼                     ▼
        C: mô phỏng (RQ1)     E: Graph-RAG B1/B2/B3   D: lộ trình + BKT
        sinh dữ liệu giả      học liệu + giải thích        │
                                       │                    │
                                       └──► E: demo Streamlit ◄┘
                                                │
                              A: khảo sát thật, pilot, RQ3, báo cáo
```

Hai nguyên tắc tách vai, không được phá:

1. **C viết bộ sinh dữ liệu mô phỏng, D viết bộ chẩn đoán.** Hai người không đọc code của nhau cho đến khi có kết quả RQ1, để chẩn đoán không vô tình "khớp" với cách sinh dữ liệu. Hai bên chỉ trao đổi qua định dạng file ở mục 3.
2. **Người chia nhóm pilot (B) không tham gia tuyển sinh viên.** A và C tuyển, B chạy script chia nhóm.

## 2. Cấu trúc repo

Thư mục nào chưa có thì người phụ trách tạo ra khi làm việc đầu tiên trong đó.

```
nckh-ctdlgt/
├── data/                 # B, C: dữ liệu đã phiên bản hóa (chỉ CSV, UTF-8)
│   ├── concepts_v0.csv, chapters_v0.csv
│   ├── problem_types_v0.csv, problem_concepts_v0.csv (→ _v1 sau khi gắn vai trò)
│   ├── problem_q_template_v0.csv, dina_clusters_v0.csv
│   ├── items_v1.csv, Q_v1.csv (→ Q_v1.1)
│   ├── gold_set.csv
│   └── real/             # KHÔNG commit, đã có trong .gitignore (xem mục 6)
├── db/schema.cypher      # B
├── scripts/              # B: init_db.py, check_two_layer.py, dina_clusters.py, edge_consistency.py
├── sim/                  # C: generator.py, corruption.py
├── diag/                 # D: m1.py, dina.py (M2), dina_graph.py (M3), roots.py
├── path/                 # D: planner.py, bkt.py
├── rag/                  # E: ingest.py, b1.py, b2.py, b3.py, explain.py
├── app/                  # E: Streamlit
├── experiments/          # D, C, A: run_sim.py, analysis_pilot.ipynb, results/
├── tests/                # mọi người: pytest
├── report/               # A ghép: ch1.md … ch5.md, figures/
├── docs/                 # tài liệu kỹ thuật
└── CHANGELOG.md          # B giữ
```

## 3. Định dạng dữ liệu dùng chung

Mọi file CSV: UTF-8 không BOM, dấu phẩy, có dòng tiêu đề. Mã khái niệm có dạng `C05_09`, mã chương `CH05`, mã dạng bài `P30`, mã câu hỏi `I0001`.

### `data/items_v1.csv` — C giữ

| Cột | Ví dụ | Ghi chú |
| :---- | :---- | :---- |
| `item_id` | `I0123` | Không đổi sau khi đã dùng |
| `stem` | "Cho cây nhị phân…" | Đề bài |
| `options` | `A) …|B) …|C) …|D) …` | Để trống nếu tự luận |
| `answer` | `B` | |
| `problem_id` | `P30` | **Bắt buộc** từ `v1.1` |
| `variant` | `C06_04` | Khái niệm `variant` mà câu này chọn; trống nếu dạng bài không có variant |
| `difficulty` | `1`/`2`/`3` | Dễ, vừa, khó, do người soạn đánh giá |
| `form` | `A`, `B`, `S` | Đề pilot A, đề pilot B, đề khảo sát đợt 1; trống nếu chỉ dùng mô phỏng |
| `source` | `slide Ch6 tr.14` / `tự soạn` | |

### `data/Q_v1.1.csv` — C giữ

Định dạng rộng giống `problem_q_template_v0.csv`: một dòng mỗi `item_id`, mỗi cột là một khái niệm, ô có giá trị 0 hoặc 1. Chỉ khái niệm `core` và `variant` được ghi 1; khái niệm `support` không vào Q.

### Câu trả lời — dùng chung cho mô phỏng và dữ liệu thật

Định dạng dài, một dòng mỗi lượt trả lời:

```
student_id,item_id,correct,time_sec,session
S0001,I0123,1,42,pre
```

- `student_id` là bí danh (dữ liệu thật) hoặc mã giả `S0001` (mô phỏng).
- `session` có giá trị `survey` (đợt 1), `pre`, `post` hoặc `quiz` (mini-quiz trong lộ trình).

Mô phỏng ghi thêm `data/sim/truth_<run>.csv`: `student_id,concept_id,mastered` (0/1), kèm `is_root`. **Chỉ file đánh giá được đọc file này; bộ chẩn đoán không bao giờ được đọc.**

### Kết quả chẩn đoán — D xuất, E và A dùng

```
student_id,concept_id,p_mastery,is_root,method,evidence
S0001,C06_04,0.18,1,M3,"sai 3/4 câu P30 (CH06); vững C06_01 (p=0.91)"
```

## 4. Quy trình Git

1. **Nhánh theo nhiệm vụ:** `<người>/<mã>-<mô tả>`, ví dụ `d/2.4-m2-theo-cum`, `c/2.5-sinh-theo-dang-bai`.
2. **Không push thẳng lên `main`.** Mở Pull Request, một người khác duyệt:

   | Người viết | Người duyệt |
   | :---- | :---- |
   | B | C |
   | C | B (trừ code mô phỏng: A duyệt, để D không đọc) |
   | D | E (trừ code chẩn đoán: A duyệt, để C không đọc) |
   | E | D |
   | A | B |

3. **Commit message:** `[2.4] M2 chạy theo cụm, K01 tách theo chương`.
4. **Tag:** chỉ B (dữ liệu, `graph-v*`, `Q_v*`) và E (mã, `v*`) gắn tag. Lệnh: `git tag -a graph-v1.1 -m "…"` rồi `git push origin graph-v1.1`.
5. **`CHANGELOG.md`** — mỗi thay đổi dữ liệu sau đóng băng có một dòng:

   ```
   ## graph-v1.1 (2027-01-14)
   - Thêm cạnh C05_09 → C06_01. Lý do: … Người quyết: B, GVHD duyệt email 08/01.
   - Bỏ liên kết P43–C01_03 (support). Lý do: …
   ```

## 5. Ghim phiên bản và seed

- `requirements.txt` ghim chính xác (`==`). Ai thêm thư viện thì thêm luôn vào file này trong cùng PR.
- Mọi thứ có ngẫu nhiên nhận `--seed`. Seed mặc định là **2027**. Lưới mô phỏng dùng seed `2027 + số thứ tự lần lặp`.
- Mỗi lần chạy thí nghiệm, ghi `experiments/results/<tên>/config.json` gồm tham số, seed, commit hash (`git rev-parse HEAD`) và ngày giờ.

## 6. Dữ liệu thật và quyền riêng tư

- **Dữ liệu thật để trong `data/real/` và không bao giờ commit lên GitHub.** Kiểm tra `.gitignore` có dòng `data/real/` trước khi thu dữ liệu.
- **Bí danh:**
  - Mỗi sinh viên nhận một mã ngẫu nhiên 6 ký tự, chỉ gồm chữ in hoa và số, bỏ các ký tự dễ nhầm `0 O 1 I`.
  - Sinh bằng `secrets.choice` trong Python, không tự nghĩ.
  - Bảng nối bí danh với người thật **chỉ A giữ**, trong một file nén có mật khẩu trên ổ của trường; không gửi qua chat.
- **Form không thu tên, MSSV, email.** Nếu dùng Google Forms thì tắt "Thu thập địa chỉ email" và tắt giới hạn một lần trả lời, vì tùy chọn này bắt đăng nhập.
- **Khi phân tích hoặc trích ví dụ, chỉ dùng bí danh.**

## 7. Nhịp tuần và cách báo tiến độ

- **Thứ Hai, 30 phút, họp online.** Mỗi người nói trong 3 phút:
  - tuần trước xong gì, có link PR hoặc file;
  - tuần này làm gì;
  - đang chờ ai.

  A ghi biên bản vào issue `Tuần N`.
- **Chủ nhật:** mỗi người push và comment 3 dòng vào issue `Tuần N`, theo cùng mẫu trên.
- **Chờ người khác quá 2 ngày:** nhắn thẳng người đó và A, không đợi họp.
- **Kanban (GitHub Projects):** bốn cột `Chưa làm`, `Đang làm`, `Chờ duyệt`, `Xong`. Mỗi thẻ ghi mã nhiệm vụ và người làm.

## 8. "Xong" nghĩa là gì

Một việc chỉ được chuyển sang cột `Xong` khi:

1. Sản phẩm đã có trên `main` (qua PR đã duyệt), hoặc đã nộp hay đã gửi, có bằng chứng (email, ảnh xác nhận).
2. Tiêu chí "xong khi" trong file của người đó đã đạt, và kết quả kiểm tra được ghi trong PR.
3. Nếu có code: có ít nhất một test trong `tests/`, và `pytest` chạy qua.
