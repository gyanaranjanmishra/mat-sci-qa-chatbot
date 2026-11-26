# Eval run `current-questions (rescored)`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 37/42 (88%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 34/36 (94%) |
| Key facts present | 31/36 (86%) |
| False refusals (answerable) | 0/36 (0%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Answered but cited nothing | 1/36 (3%) |
| Facts were in retrieved context | 35/36 (97%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 6.9s / 22.0s |

## By category

| category | correct |
|---|---|
| conceptual | 3/4 (75%) |
| factual | 15/17 (88%) |
| meta | 2/2 (100%) |
| numeric | 13/15 (87%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f05` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['0.3'], ['0.5']]
**Q:** Which Cu additions promoted recrystallization during annealing of warm-rolled 6.5 wt% Si electrical steel?  
**A:** According to the provided context, adding suitable amounts of copper promotes recrystallization during annealing.  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; uncited; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The provided context excerpts state that after warm and cold rolling followed by primary annealing, 'the re-crystallized microstructure was the finest if the hot-rolling reduction rate was the highest (40%)' [3]. Furthermore, it notes that for samples with 40% hot rolling reduction, they showed the 'finest and most homogeneous microstructure' after primary annealing which led to desired abnormal grain growth during secondary annealing [2]. However, neither excerpt explicitly states a specific numerical value in micrometers or millimeters for this smallest average primary recrystallized grain size.  
**Cited:** []  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf']

### `f21` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['100']]
**Q:** In texture evaluation of nonoriented electrical steels, what does a low A parameter indicate?  
**A:** In texture evaluation of nonoriented electrical steels, a low value of the _A_ parameter corresponds to a high magnetic quality of the texture.  
**Cited:** ['texture control during the manufacturing of nonoriented electrical steels.pdf']  
**Retrieved:** ['texture control during the manufacturing of nonoriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of initial grain size on texture evolution and magnetic properties in nonoriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'tracking-he-reprint.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f31` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['115']]
**Q:** At what temperature was the Fe-6.5wt.%Si-0.3wt.%Al sheet warm rolled, and which component had the highest intensity in its recrystallization texture?  
**A:** The provided context excerpts state that an Fe-6.5 wt.% Si-0.3 wt.% Al as-cast sheet was treated with hot rolling and 'warm rolling' (excerpts [1], [4]). However, the specific temperature at which this warm rolling occurred is not explicitly mentioned in the text; only a reference to another study mentions warm rolling at 250 °C for a different material or context without confirming it applies here as a definitive value for *this* sheet's process (excerpt [2] discusses Fig. 2 but does not state the temperature of that figure clearly, nor explicitly links it back definitively in the main text provided). Regarding intensity: excerpt [1] mentions 'extremely weak γ-fiber texture' and beneficial   
**Cited:** ['characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf']  
**Retrieved:** ['characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'transformation textures in steels.pdf']

### `c04` (conceptual) FACT WAS IN CONTEXT -> generation miss; missing [['hysteresis'], ['eddy'], ['excess', 'anomalous']]
**Q:** Into which components is the total iron loss of electrical steel traditionally separated?  
**A:** The total iron loss of electrical steel is traditionally separated into three components:  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['recent_developments_of_non-oriented_electrical_steel_sheets.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', '6.5si-workability.pdf']

