# Eval run `8b-hybrid-k8 (rescored)`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 40/42 (95%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 34/36 (94%) |
| Key facts present | 34/36 (94%) |
| False refusals (answerable) | 1/36 (3%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 35/36 (97%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 7.0s / 29.8s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 16/17 (94%) |
| meta | 2/2 (100%) |
| numeric | 14/15 (93%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f13` (numeric) right paper, fact not in retrieved chunks; false refusal; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The sample with a 40% hot rolling reduction showed the finest microstructure after warm and cold rolling and primary annealing (leading to abnormal grain growth). However, the specific average grain sizes for different reductions are not explicitly listed; only that samples with 32% and 40% had finer shear bands than others. Thus, while a higher reduction rate is indicated as producing finer microstructures/grains after processing steps in excerpt [2] (which mentions it showed 'the finest' microstructure), the exact numerical value for this grain size at each percentage cannot be determined from these excerpts.  
**Cited:** []  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf']

### `f25` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** What are the two major texture components of deformed austenite?  
**A:** The two major texture components of deformed austenite are {110}<112> and {112}<111>.  
**Cited:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

