# Retrieval sweep

36 answerable questions. *facts* = every must_contain group present in the retrieved text.

| mode | k | paper hit | facts in context | ms/query | facts missing |
|---|---|---|---|---|---|
| dense | 4 | 34/36 | **26/36** | 9 | f03 f04 f06 f08 f13 f15 f22 f23 f32 c04 |
| dense | 6 | 35/36 | **28/36** | 5 | f03 f06 f08 f13 f15 f23 f32 c04 |
| dense | 8 | 35/36 | **29/36** | 6 | f03 f06 f08 f13 f15 f23 f32 |
| hybrid | 4 | 35/36 | **29/36** | 12 | f06 f08 f13 f15 f23 f32 c01 |
| hybrid | 6 | 36/36 | **30/36** | 12 | f06 f08 f13 f15 f23 f32 |
| hybrid | 8 | 36/36 | **33/36** | 11 | f06 f13 f23 |
| rerank | 4 | 36/36 | **31/36** | 90 | f06 f13 f15 f23 f32 |
| rerank | 6 | 36/36 | **32/36** | 92 | f06 f13 f23 f32 |
| rerank | 8 | 36/36 | **33/36** | 90 | f06 f13 f23 |
