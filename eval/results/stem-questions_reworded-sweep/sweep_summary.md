# Retrieval sweep

36 answerable questions. *facts* = every must_contain group present in the retrieved text.

| mode | k | paper hit | facts in context | ms/query | facts missing |
|---|---|---|---|---|---|
| dense | 4 | 29/36 | **25/36** | 6 | f06r f10r f11r f14r f15r f22r f25r f31r f32r c01r c04r |
| dense | 6 | 31/36 | **27/36** | 5 | f06r f11r f14r f15r f22r f25r f32r c01r c04r |
| dense | 8 | 31/36 | **29/36** | 5 | f06r f11r f14r f15r f25r f32r c04r |
| hybrid | 4 | 32/36 | **26/36** | 11 | f06r f10r f13r f20r f22r f24r f25r f31r f32r c04r |
| hybrid | 6 | 32/36 | **30/36** | 9 | f06r f13r f22r f24r f31r c04r |
| hybrid | 8 | 32/36 | **31/36** | 10 | f06r f13r f22r f24r f31r |
| rerank | 4 | 30/36 | **26/36** | 127 | f01r f06r f08r f11r f13r f22r f24r f25r f27r f31r |
| rerank | 6 | 31/36 | **30/36** | 130 | f01r f06r f11r f13r f27r f31r |
| rerank | 8 | 32/36 | **30/36** | 136 | f01r f06r f11r f13r f27r f31r |
