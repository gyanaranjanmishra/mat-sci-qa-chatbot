# Retrieval sweep

36 answerable questions. *facts* = every must_contain group present in the retrieved text.

| mode | k | paper hit | facts in context | ms/query | facts missing |
|---|---|---|---|---|---|
| dense | 4 | 34/36 | **28/36** | 9 | f03 f04 f08 f13 f15 f22 f32 c04 |
| dense | 6 | 35/36 | **30/36** | 6 | f03 f08 f13 f15 f32 c04 |
| dense | 8 | 35/36 | **31/36** | 5 | f03 f08 f13 f15 f32 |
| hybrid | 4 | 36/36 | **30/36** | 11 | f08 f13 f15 f21 f32 c01 |
| hybrid | 6 | 36/36 | **32/36** | 11 | f13 f15 f32 c01 |
| hybrid | 8 | 36/36 | **35/36** | 12 | f13 |
| rerank | 4 | 36/36 | **33/36** | 123 | f13 f15 f32 |
| rerank | 6 | 36/36 | **35/36** | 133 | f32 |
| rerank | 8 | 36/36 | **36/36** | 137 |  |
