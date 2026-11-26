# Eval run `baseline`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 26/42 (62%) |
| Route correct | 41/42 (98%) |
| Retrieval hit@4 (answerable) | 33/36 (92%) |
| Cited an expected paper | 26/36 (72%) |
| Key facts present | 21/36 (58%) |
| False refusals (answerable) | 8/36 (22%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 164.3s / 325.0s |

## By category

| category | correct |
|---|---|
| conceptual | 1/4 (25%) |
| factual | 11/17 (65%) |
| meta | 2/2 (100%) |
| numeric | 8/15 (53%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f03` (factual) retrieved ok -> generation/scoring; missing [['carbon', 'c addition', 'addition of c', 'adding c']]
**Q:** What deteriorates the workability of 6.5% Si steel sheet made by the siliconizing process, and how can it be restrained?  
**A:** The workability of 6.5% Si steel sheet is primarily affected by grain boundary oxidation.  
**Cited:** ['magnetic properties and workability of 6.5% si steel sheet.pdf']  
**Retrieved:** ['magnetic properties and workability of 6.5% si steel sheet.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf']

### `f04` (numeric) retrieved ok -> generation/scoring; false refusal; missing [['669'], ['780']]
**Q:** What peak yield strength and tensile strength did the Cu-bearing twin-roll strip cast non-oriented electrical steel reach after aging?  
**A:** The provided context excerpts do not contain specific numerical values for the peak yield strength or tensile strength reached by the Cu-bearing twin-roll strip cast non-oriented electrical steel after aging.  
**Cited:** []  
**Retrieved:** ['effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f05` (factual) retrieved ok -> generation/scoring; missing [['0.3']]
**Q:** Which Cu additions promoted recrystallization during annealing of warm-rolled 6.5 wt% Si electrical steel?  
**A:** The addition of up to 0.5 wt% Cu promotes recrystallization during annealing.  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'tracking-he-reprint.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f06` (factual) retrieved ok -> generation/scoring; missing [['411']]
**Q:** In twin-roll strip cast non-oriented electrical steel with hot band annealing, which orientation preferentially nucleated near grain boundaries and deformation bands of deformed alpha grains?  
**A:** The {113}〈361〉 texture was the new grain that preferred to nucleate in the region of other recrystallized grains in areas where both initial cube ({001}) and {001}〈120〉 nuclei co-existed, specifically showing preference for nucleation near boundaries or within gamma-fiber deformed regions according to the context provided.  
**Cited:** ['{001}〈120〉−{113}〈361〉 recrystallization textures induced by initial {001} grains and related microstructure evolution in heavily rolled electrical steel.pdf']  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '{001}〈120〉−{113}〈361〉 recrystallization textures induced by initial {001} grains and related microstructure evolution in heavily rolled electrical steel.pdf', '{001}〈120〉−{113}〈361〉 recrystallization textures induced by initial {001} grains and related microstructure evolution in heavily rolled electrical steel.pdf']

### `f08` (numeric) RETRIEVAL MISS; false refusal; missing [['110'], ['240']]
**Q:** What were the mean grain sizes of the low-superheat and high-superheat as-cast strips of strip-cast grain-oriented 6.5% Si steel?  
**A:** The provided excerpts do not contain enough information to answer this question.  
**Cited:** []  
**Retrieved:** ['investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf']

### `f12` (numeric) retrieved ok -> generation/scoring; missing [['1.55']]
**Q:** What optimal P10/50 core loss and B50 induction were achieved for Fe-6.5 wt% Si steel from the hot band annealed at 1100 C before warm rolling?  
**A:** The optimal magnetic properties achieved originated from a hot band annealed at 1100 °C were: core loss of 0.78 W/kg (P10/50) and high magnetic induction of 1.36 T (B8), along with values for B20, B50, P10/400, and P10/1000.  
**Cited:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf']

### `f13` (numeric) retrieved ok -> generation/scoring; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The provided excerpts state that the recrystallized microstructure was finest when the hot-rolling reduction rate was 40%. However, none of the texts specify a numerical value for this smallest average primary recrystallized grain size.  
**Cited:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f15` (factual) retrieved ok -> generation/scoring; missing [['950']]
**Q:** What cold rolling routes were compared for strip-cast 4.5 wt% Si non-oriented electrical steel, and what intermediate annealing did the two-step routes use?  
**A:** The document compares one-step cold rolling versus two-step (two-stage) cold rolling processes followed by final recrystallization annealing for strip-cast 4.5 wt% Si non-oriented electrical steel.

Regarding the specific details of intermediate steps:
- For the **one-step route**, the process involves a single cold rolling operation before final annealing.
- For the **two-step routes** (specifically described as 'medium reduction'), they consist of two separate cold rolling operations followed by final recrystallization annealing. While one abstract mentions that for better magnetic properties in two-step cold rolling, a second roll with a 'slight reduction' is beneficial after high-tempera  
**Cited:** ['investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf']  
**Retrieved:** ['recent development of non-oriented electrical steel sheets.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f21` (factual) retrieved ok -> generation/scoring; false refusal; missing [['high', 'better', 'good'], ['100']]
**Q:** In texture evaluation of nonoriented electrical steels, what does a low A parameter indicate?  
**A:** In textured non-oriented (NO) electrical steels, the textural quality regarding magnetic properties improves with lower values of the average $A$ value.  
**Cited:** []  
**Retrieved:** ['texture control during the manufacturing of nonoriented electrical steels.pdf', 'transformation textures in steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf']

### `f22` (numeric) retrieved ok -> generation/scoring; false refusal; missing [['300']]
**Q:** What was the average grain size of the twin-roll cast silicon steel strip in the study that achieved a strong cube recrystallization texture?  
**A:** The provided excerpts do not state the specific value for the 'average' or overall grain size of the initial twin-roll cast silicon steel strip. Excerpt [1] mentions that grains were defined as having an equivalent size larger than 2.0 µm in EBSD analysis, but this is a definition criterion used for selecting recrystallized regions rather than reported average data.  
**Cited:** []  
**Retrieved:** ['strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'reprint.pdf', 'characterization of microstructure, texture and.pdf', 'reprint.pdf']

### `f30` (factual) retrieved ok -> generation/scoring; false refusal
**Q:** Why did hot rolled high-silicon steels lose their cold rollability after a short time at room temperature?  
**A:** Hot rolled high-silicon steels lost their ductility and became unable to be cold-rolled after a relatively short time (hours) at room temperature due to the 'aging' process, which was attributed to a growing degree of ordering.  
**Cited:** ['advances in the production of high-silicon electrical.pdf']  
**Retrieved:** ['6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'advances in the production of high-silicon electrical.pdf']

### `f31` (numeric) retrieved ok -> generation/scoring; false refusal; missing [['250']]
**Q:** At what temperature was the Fe-6.5wt.%Si-0.3wt.%Al sheet warm rolled, and which component had the highest intensity in its recrystallization texture?  
**A:** The provided text does not explicitly state the specific temperature at which the Fe-6.5 wt.% Si-0.3 wt.% Al sheet was warm rolled; it only mentions 'warm rolling' occurred (source [1]). However, source [2] describes an Fe-6.5wt.%Si-0.3wt.%Al sheet produced by warm rolling and notes that the texture component with the highest intensity in its recrystallization texture is {115}<5 − 10 1>.  
**Cited:** []  
**Retrieved:** ['characterization of microstructure, texture and.pdf', 'characterization of microstructure, texture and.pdf', 'transformation textures in steels.pdf', 'characterization of microstructure, texture and.pdf']

### `f32` (numeric) RETRIEVAL MISS; false refusal; missing [['850']]
**Q:** At what temperature was the skew cold rolled non-oriented electrical steel annealed to study development of the {113}<uvw> texture?  
**A:** The provided context excerpts do not contain information regarding the specific annealing temperature used for the skew cold rolled non-oriented electrical steel in the studies by M. Sanjari and Y. He.  
**Cited:** []  
**Retrieved:** ['tracking-he-reprint.pdf', 'reprint.pdf', 'transformation textures in steels.pdf', 'reprint.pdf']

### `c01` (conceptual) RETRIEVAL MISS; false refusal; missing [['resistivity'], ['saturation', 'brittle', 'flux density', 'induction', 'rollability', 'workability']]
**Q:** Why is silicon added to non-oriented electrical steel, and what is its main drawback?  
**A:** <crash: ResponseError: llama-server process has terminated: CUDA error: unknown error
CUDA error: CUDA error: unknown error
CUDA error (status code: 500)>  
**Cited:** []  
**Retrieved:** []

### `c02` (conceptual) retrieved ok -> generation/scoring; missing [['b2', 'do3', 'd03', 'order']]
**Q:** What causes the brittleness of 6.5 wt% Si steel?  
**A:** The brittleness (or poor workability) of 6.5 wt% Si steel is caused by O enrichment at grain boundaries, which leads to intergranular fracture. This oxygen enrichment results from grain boundary oxidation due to residual H2O in the heat treatment atmosphere.  
**Cited:** ['6.5si-workability.pdf']  
**Retrieved:** ['6.5si-workability.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf']

### `c04` (conceptual) retrieved ok -> generation/scoring; missing [['hysteresis'], ['eddy'], ['excess', 'anomalous']]
**Q:** Into which components is the total iron loss of electrical steel traditionally separated?  
**A:** Based on the provided context, traditional analyses or models consider alternating loss (Wa), rotational loss (Wr), and high-frequency loss (Whf) as typical causes or components contributing to the total iron loss.  
**Cited:** ['recent development of non-oriented electrical steel sheets.pdf']  
**Retrieved:** ['recent_developments_of_non-oriented_electrical_steel_sheets.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

