# Retrieval sweep

36 answerable questions. *facts* = every must_contain group present in the retrieved text.

| mode | k | paper hit | facts in context | ms/query | facts missing |
|---|---|---|---|---|---|
| dense | 4 | 29/36 | **25/36** | 11 | f06r f10r f11r f14r f15r f22r f25r f31r f32r c01r c04r |
| dense | 6 | 31/36 | **27/36** | 6 | f06r f11r f14r f15r f22r f25r f32r c01r c04r |
| dense | 8 | 31/36 | **29/36** | 6 | f06r f11r f14r f15r f25r f32r c04r |
| hybrid | 4 | 30/36 | **25/36** | 11 | f06r f10r f13r f14r f22r f24r f25r f27r f31r f32r c04r |
| hybrid | 6 | 30/36 | **28/36** | 13 | f06r f13r f14r f22r f24r f25r f31r f32r |
| hybrid | 8 | 32/36 | **32/36** | 9 | f06r f14r f24r f31r |
| rerank | 4 | 31/36 | **24/36** | 127 | f01r f06r f08r f11r f13r f20r f22r f24r f25r f27r f31r c01r |
| rerank | 6 | 31/36 | **29/36** | 138 | f01r f06r f11r f13r f24r f27r f31r |
| rerank | 8 | 32/36 | **29/36** | 136 | f01r f06r f11r f13r f24r f27r f31r |
