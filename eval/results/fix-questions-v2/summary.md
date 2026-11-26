# Eval run `fix-questions-v2`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 40/42 (95%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 32/36 (89%) |
| Key facts present | 34/36 (94%) |
| False refusals (answerable) | 2/36 (6%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Answered but cited nothing | 1/36 (3%) |
| Facts were in retrieved context | 35/36 (97%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 7.5s / 14.8s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 17/17 (100%) |
| meta | 2/2 (100%) |
| numeric | 13/15 (87%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f13` (numeric) right paper, fact not in retrieved chunks; false refusal; missing [['40%', '40 %'], ['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The provided excerpts do not contain the specific numerical value for the smallest average primary recrystallized grain size.  
**Cited:** []  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf']

### `f31` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['250']]
**Q:** At what temperature was the Fe-6.5wt.%Si-0.3wt.%Al sheet warm rolled, and which component had the highest intensity in its recrystallization texture?  
**A:** The text does not explicitly state the specific temperature at which the Fe-6.5 wt.% Si-0.3 wt.% Al sheet was warm rolled for all described scenarios, though it mentions a general range in another study (below 550 °C) and one instance of annealing after rolling. However, regarding the component with the highest intensity: In the specific case where deformation banding occurred leading to strong recrystallization textures mentioned in Excerpt [2], the {115}<5 −10 1> component had the highest intensity.  
**Cited:** []  
**Retrieved:** ['characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'transformation textures in steels.pdf']

