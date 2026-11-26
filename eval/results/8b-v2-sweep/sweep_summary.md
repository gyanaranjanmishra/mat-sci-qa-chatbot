# Retrieval sweep

36 answerable questions. *facts* = every must_contain group present in the retrieved text.

| mode | k | paper hit | facts in context | ms/query | facts missing |
|---|---|---|---|---|---|
| dense | 4 | 34/36 | **28/36** | 7 | f03 f04 f08 f13 f15 f22 f32 c04 |
| dense | 6 | 35/36 | **30/36** | 5 | f03 f08 f13 f15 f32 c04 |
| dense | 8 | 35/36 | **31/36** | 5 | f03 f08 f13 f15 f32 |
| hybrid | 4 | 35/36 | **31/36** | 13 | f08 f13 f15 f32 c01 |
| hybrid | 6 | 36/36 | **32/36** | 12 | f08 f13 f15 f32 |
| hybrid | 8 | 36/36 | **35/36** | 14 | f13 |
| rerank | 4 | 36/36 | **33/36** | 132 | f13 f15 f32 |
| rerank | 6 | 36/36 | **34/36** | 138 | f13 f32 |
| rerank | 8 | 36/36 | **34/36** | 136 | f13 f32 |
