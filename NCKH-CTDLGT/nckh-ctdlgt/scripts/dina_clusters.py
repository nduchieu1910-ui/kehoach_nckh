"""Chia khai niem thanh cum de chay DINA (M2/M3) theo dang bai thay vi theo chuong.

Hai khai niem cung cum khi co mot dang bai danh gia ca hai (vai tro core/variant).
Moi cau hoi thuoc mot dang bai, nen moi dong Q-matrix nam tron trong mot cum:
DINA chay rieng tung cum ma khong phai cat bot khai niem cua cau hoi nao.

Chay tu thu muc goc repo:
    python scripts/dina_clusters.py            # in bao cao
    python scripts/dina_clusters.py --write    # them file data/dina_clusters_v0.csv
"""
import csv
import sys
from collections import defaultdict

from check_two_layer import ancestors, chapter_of, read_csv, read_requires_edges

# Nguong so trang thai de mot cum chay DINA dem het trang thai duoc (2^K hoac so trang thai hop le).
MAX_STATES = 2 ** 15
COUNT_CAP = 5_000_000  # dung dem trang thai hop le khi vuot muc nay


def assessed_by_problem(links):
    """problem_id -> tap khai niem duoc danh gia (core + variant)."""
    out = defaultdict(set)
    for r in links:
        if r["role"] != "support":
            out[r["problem_id"]].add(r["concept_id"])
    return out


def build_clusters(assessed):
    """Hop cac khai niem cung dang bai (union-find). Tra ve list cac tap, lon truoc."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for concepts in assessed.values():
        first, *rest = sorted(concepts)
        find(first)
        for c in rest:
            parent[find(c)] = find(first)
    groups = defaultdict(set)
    for c in list(parent):
        groups[find(c)].add(c)
    return sorted(groups.values(), key=lambda g: (-len(g), min(g)))


def count_valid_states(cluster, requires, cap=COUNT_CAP):
    """So trang thai hop le theo do thi (rang buoc cua M3).

    Hop le: da vung khai niem a thi phai vung moi tien quyet cua a nam trong cum
    (tien quyet tinh ca duong di vong ra ngoai cum). Tra ve (so trang thai, da_cham_tran).
    """
    order = sorted(cluster, key=lambda c: len(ancestors(requires, c) & cluster))
    index = {c: i for i, c in enumerate(order)}
    need = [0] * len(order)
    for c in order:
        for a in ancestors(requires, c) & cluster:
            need[index[c]] |= 1 << index[a]

    count = 0
    stack = [(0, 0)]  # (vi tri dang xet, bitmask cac khai niem da vung)
    while stack:
        i, mask = stack.pop()
        if i == len(order):
            count += 1
            if count >= cap:
                return count, True
            continue
        stack.append((i + 1, mask))  # khai niem i chua vung
        if need[i] & mask == need[i]:  # moi tien quyet da vung -> co the vung
            stack.append((i + 1, mask | (1 << i)))
    return count, False


def bridges(cluster, assessed):
    """Dang bai noi cum qua nhieu chuong: ung vien de xem lai neu cum qua lon."""
    out = []
    for pid, concepts in assessed.items():
        if concepts <= cluster:
            chs = {chapter_of(c) for c in concepts}
            if len(chs) > 1:
                out.append((pid, sorted(chs), sorted(concepts)))
    return sorted(out)


def main():
    concepts = {r["concept_id"] for r in read_csv("data/concepts_v0.csv")}
    problems = {r["problem_id"]: r["name_vi"] for r in read_csv("data/problem_types_v0.csv")}
    links = read_csv("data/problem_concepts_v0.csv")
    requires = defaultdict(set)
    for a, b in read_requires_edges():
        requires[a].add(b)

    assessed = assessed_by_problem(links)
    clusters = build_clusters(assessed)

    rows = []
    print("=== CUM DINA THEO DANG BAI ===")
    print(f"{len(clusters)} cum, phu {sum(map(len, clusters))}/{len(concepts)} khai niem duoc danh gia\n")
    print(f"{'cum':<5}{'K':>3}  {'2^K':>10}  {'hop le (M3)':>12}  {'mo hinh':<8} chuong")
    for i, cl in enumerate(clusters, 1):
        cid = f"K{i:02d}"
        n_valid, capped = count_valid_states(cl, requires)
        full = 2 ** len(cl)
        if full <= MAX_STATES:
            model = "M2+M3"
        elif n_valid <= MAX_STATES and not capped:
            model = "M3"
        else:
            model = "TACH"
        chs = sorted({chapter_of(c) for c in cl})
        valid_txt = f">={n_valid:,}" if capped else f"{n_valid:,}"
        print(f"{cid:<5}{len(cl):>3}  {full:>10,}  {valid_txt:>12}  {model:<8} {', '.join(chs)}")
        problems_in = sorted(p for p, cs in assessed.items() if cs <= cl)
        for c in sorted(cl):
            rows.append([c, cid, len(cl), chapter_of(c), model, " ".join(problems_in)])
        if model != "M2+M3":
            print(f"      khai niem: {', '.join(sorted(cl))}")
            for pid, chs_b, cs in bridges(cl, assessed):
                print(f"      noi chuong: {pid} {problems[pid]} -> {', '.join(chs_b)}")

    unassessed = sorted(concepts - set().union(*clusters))
    print(f"\nKhai niem khong thuoc cum nao (chua co dang bai danh gia): {', '.join(unassessed)}")
    print(
        "\nM2+M3: 2^K du nho, chay ca DINA thuong (M2) va DINA rang buoc (M3)."
        "\nM3   : 2^K qua lon cho M2, nhung so trang thai hop le theo do thi du nho cho M3."
        "\nTACH : ca hai deu qua lon; can tach cum (xem cac dang bai 'noi chuong')."
    )

    if "--write" in sys.argv:
        path = "data/dina_clusters_v0.csv"
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["concept_id", "cluster_id", "cluster_size", "chapter_id", "model", "problem_ids"])
            w.writerows(sorted(rows))
        print(f"[OK] Da ghi {len(rows)} dong vao {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
