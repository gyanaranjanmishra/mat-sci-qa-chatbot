# Eval run `8b-rerank-k6`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 37/42 (88%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 34/36 (94%) |
| Key facts present | 32/36 (89%) |
| False refusals (answerable) | 2/36 (6%) |
| Correct refusals (unanswerable) | 3/4 (75%) |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 34/36 (94%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 6.1s / 9.8s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 15/17 (88%) |
| meta | 2/2 (100%) |
| numeric | 13/15 (87%) |
| unanswerable | 3/4 (75%) |

## Failures (read these before trusting the numbers)

### `f05` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['0.3']]
**Q:** Which Cu additions promoted recrystallization during annealing of warm-rolled 6.5 wt% Si electrical steel?  
**A:** According to the provided text, Cu addition up to 0.5 wt% promotes recrystallization during annealing.  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f06` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['411', '4 1 1']]
**Q:** In twin-roll strip cast non-oriented electrical steel with hot band annealing, which orientation preferentially nucleated near grain boundaries and deformation bands of deformed alpha grains?  
**A:** The provided context excerpts do not contain information specifying the exact crystallographic orientation that preferentially nucleated near grain boundaries and deformation bands in twin-roll strip cast non-oriented electrical steel with hot band annealing.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; false refusal; missing [['40%', '40 %'], ['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The provided excerpts do not contain information about the specific value of the smallest average primary recrystallized grain size for different hot rolling reduction rates in strip-cast Fe-6.5 wt% Si grain-oriented steel, nor do they explicitly state which exact reduction rate produced that minimum size (Excerpt [1] mentions a 'finest' microstructure but does not list specific grain sizes; Excerpts [3], [4], and [5] discuss other materials or lack the specific numerical data requested).  
**Cited:** []  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f32` (numeric) right paper, fact not in retrieved chunks; missing [['850']]
**Q:** At what temperature was the skew cold rolled non-oriented electrical steel annealed to study development of the {113}<uvw> texture?  
**A:** The text indicates that after hot rolling (finish at ~620 °C), the non-oriented electrical steel containing 0.88 wt% silicon was annealed at 840 °C for approximately 60 hours to study the development of textures.  
**Cited:** ['development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']  
**Retrieved:** ['tracking-he-reprint.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']

### `u01` (unanswerable) uncited; answered instead of refusing
**Q:** What is the Curie temperature of Nd-Fe-B permanent magnets?  
**A:** The provided excerpts discuss high-silicon steel (Fe-Si) alloys, magnetic ordering phases (A2, B2, DO3), and other soft magnetic materials like permalloy, permendur, ferrites, and amorphous/nanocrystalline alloys. They do not contain information regarding Nd-Fe-B permanent magnets or their Curie temperature.  
**Cited:** []  
**Retrieved:** ['review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf']

