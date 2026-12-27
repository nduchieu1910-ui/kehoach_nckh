"""Kiem tra du lieu do thi 2 lop (dang bai <-> khai niem theo chuong) ma khong can Neo4j.

Chay tu thu muc goc repo:
    python scripts/check_two_layer.py            # chi in bao cao
    python scripts/check_two_layer.py --write    # them file data/problem_q_template_v0.csv

Ma thoat 1 neu co LOI (du lieu sai), 0 neu chi co CANH BAO hoac khong co gi.
"""
import ast
import csv
import sys
from collections import defaultdict

ROLES = {"core", "variant", "support"}
MAX_ASSESSED = 4  # qua nhieu khai niem tren mot dang bai lam hong chan doan (KH 1.5)


def read_csv(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_requires_edges(path="scripts/init_db.py"):
    """Lay INITIAL_REQUIRES_EDGES tu init_db.py ma khong import neo4j."""
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            getattr(t, "id", None) == "INITIAL_REQUIRES_EDGES" for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise SystemExit("Khong tim thay INITIAL_REQUIRES_EDGES trong init_db.py")


def ancestors(graph, start):
    """Tat ca khai niem tien quyet (truc tiep va gian tiep) cua start."""
    seen, stack = set(), [start]
    while stack:
        for nxt in graph.get(stack.pop(), ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def chapter_of(concept_id):
    return "CH" + concept_id[1:3]


def main():
    errors, warnings = [], []
    concepts = {r["concept_id"]: r for r in read_csv("data/concepts_v0.csv")}
    chapters = {r["chapter_id"]: r for r in read_csv("data/chapters_v0.csv")}
    problems = {r["problem_id"]: r for r in read_csv("data/problem_types_v0.csv")}
    links = read_csv("data/problem_concepts_v0.csv")

    requires = defaultdict(set)  # A -> {B}: hoc A can vung B
    for a, b in read_requires_edges():
        requires[a].add(b)

    # 1. Tham chieu va vai tro hop le
    for cid in concepts:
        if chapter_of(cid) not in chapters:
            errors.append(f"Khai niem {cid} khong co chuong {chapter_of(cid)} trong chapters_v0.csv")
    by_problem = defaultdict(lambda: defaultdict(list))
    seen_pairs = set()
    for r in links:
        pid, cid, role = r["problem_id"], r["concept_id"], r["role"]
        if pid not in problems:
            errors.append(f"{pid}: khong co trong problem_types_v0.csv")
        if cid not in concepts:
            errors.append(f"{pid}: khai niem {cid} khong co trong concepts_v0.csv")
        if role not in ROLES:
            errors.append(f"{pid}-{cid}: vai tro '{role}' khong hop le")
        if (pid, cid) in seen_pairs:
            errors.append(f"{pid}-{cid}: lap lai")
        seen_pairs.add((pid, cid))
        by_problem[pid][role].append(cid)

    # 2. Moi dang bai phai danh gia it nhat mot khai niem
    for pid in problems:
        roles = by_problem.get(pid)
        if not roles:
            errors.append(f"{pid}: chua gan khai niem nao")
            continue
        core, variant = roles.get("core", []), roles.get("variant", [])
        if not core and not variant:
            errors.append(f"{pid}: khong co khai niem core/variant (chi co support)")
        if len(variant) == 1:
            errors.append(f"{pid}: chi co 1 variant; hay doi thanh core")
        if len(core) + (1 if variant else 0) > MAX_ASSESSED:
            warnings.append(
                f"{pid}: moi cau hoi danh gia {len(core) + (1 if variant else 0)} khai niem (> {MAX_ASSESSED})"
            )
        # support nen la kien thuc nen cua khai niem duoc danh gia
        assessed = set(core) | set(variant)
        background = set().union(*(ancestors(requires, c) for c in assessed)) if assessed else set()
        for s in roles.get("support", []):
            if s not in background:
                warnings.append(
                    f"{pid}: support {s} khong phai tien quyet cua khai niem duoc danh gia nao"
                    " (can xem lai: thieu canh REQUIRES, hay nen la core?)"
                )

    # 3. Thong ke
    used_by = defaultdict(set)
    assessed_by = defaultdict(set)
    multi_chapter = []
    for pid, roles in by_problem.items():
        for role, cids in roles.items():
            for c in cids:
                used_by[c].add(pid)
                if role != "support":
                    assessed_by[c].add(pid)
        chs = sorted({chapter_of(c) for cids in roles.values() for c in cids})
        if len(chs) > 1:
            multi_chapter.append((pid, chs))

    not_used = sorted(c for c in concepts if c not in used_by)
    only_support = sorted(c for c in concepts if c in used_by and c not in assessed_by)
    shared = sorted((c for c in concepts if len(used_by[c]) >= 2), key=lambda c: -len(used_by[c]))

    print("=== DO THI 2 LOP: BAO CAO KIEM TRA ===")
    print(f"Chuong: {len(chapters)} | Khai niem: {len(concepts)} | Dang bai: {len(problems)} | Canh USES: {len(links)}")
    print(f"Canh REQUIRES (tu init_db.py): {sum(len(v) for v in requires.values())}")
    print(f"Dang bai lay khai niem tu >= 2 chuong: {len(multi_chapter)}/{len(problems)}")
    for pid, chs in multi_chapter:
        print(f"   {pid} {problems[pid]['name_vi']}: {', '.join(chs)}")
    print(f"Khai niem dung chung boi >= 2 dang bai: {len(shared)}")
    for c in shared[:10]:
        print(f"   {c} ({len(used_by[c])} dang): {', '.join(sorted(used_by[c]))}")
    print(f"Khai niem duoc danh gia (core/variant): {len(assessed_by)}/{len(concepts)}")
    if only_support:
        print(f"Khai niem chi xuat hien o vai tro support (chua co dang bai danh gia): {', '.join(only_support)}")
    if not_used:
        print(f"Khai niem chua thuoc dang bai nao: {', '.join(not_used)}")

    for w in warnings:
        print(f"[CANH BAO] {w}")
    for e in errors:
        print(f"[LOI] {e}")

    if "--write" in sys.argv and not errors:
        write_q_template(concepts, problems, by_problem)

    print(f"\nKet qua: {len(errors)} loi, {len(warnings)} canh bao.")
    return 1 if errors else 0


def write_q_template(concepts, problems, by_problem, path="data/problem_q_template_v0.csv"):
    """Mot dong cho moi (dang bai, variant): 1 o cac khai niem duoc danh gia.

    Cau hoi moi chi can khai bao problem_id (+ variant) la co san dong Q-matrix;
    nguoi gan nhan van duoc sua dong do theo so ma (codebook).
    """
    cids = sorted(concepts)
    rows = []
    for pid in sorted(problems):
        roles = by_problem[pid]
        variants = roles.get("variant") or [""]
        for v in variants:
            assessed = set(roles.get("core", [])) | ({v} if v else set())
            rows.append([pid, v] + [1 if c in assessed else 0 for c in cids])
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["problem_id", "variant"] + cids)
        w.writerows(rows)
    print(f"[OK] Da ghi {len(rows)} dong vao {path}")


if __name__ == "__main__":
    sys.exit(main())
