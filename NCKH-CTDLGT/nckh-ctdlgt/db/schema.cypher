CREATE CONSTRAINT concept_id_unique IF NOT EXISTS FOR (c:Concept) REQUIRE c.concept_id IS UNIQUE;
CREATE CONSTRAINT item_id_unique IF NOT EXISTS FOR (i:Item) REQUIRE i.item_id IS UNIQUE;
CREATE CONSTRAINT material_id_unique IF NOT EXISTS FOR (m:Material) REQUIRE m.material_id IS UNIQUE;
CREATE CONSTRAINT chunk_id_unique IF NOT EXISTS FOR (ch:Chunk) REQUIRE ch.chunk_id IS UNIQUE;

// Do thi 2 lop
// Lop chuong:  (:Concept)-[:BELONGS_TO]->(:Chapter), (:Concept)-[:REQUIRES]->(:Concept)
// Lop dang bai: (:ProblemType)-[:USES {role}]->(:Concept)
//   role = 'core'    : khong giai duoc dang bai neu thieu khai niem nay (vao Q-matrix)
//   role = 'variant' : moi cau hoi chon mot trong cac khai niem nay (vi du DFS hoac BFS)
//   role = 'support' : kien thuc nen, khong dua vao Q-matrix
// Canh suy ra (tinh lai moi lan nap): (:ProblemType)-[:DRAWS_FROM {n_concepts}]->(:Chapter)
// Cau hoi (sau nay): (:Item)-[:INSTANCE_OF {variant}]->(:ProblemType)
CREATE CONSTRAINT chapter_id_unique IF NOT EXISTS FOR (c:Chapter) REQUIRE c.chapter_id IS UNIQUE;
CREATE CONSTRAINT problem_id_unique IF NOT EXISTS FOR (p:ProblemType) REQUIRE p.problem_id IS UNIQUE;
