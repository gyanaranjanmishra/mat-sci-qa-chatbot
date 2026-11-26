# Eval run `sweep-t07-questions`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 35/42 (83%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 34/36 (94%) |
| Key facts present | 29/36 (81%) |
| False refusals (answerable) | 1/36 (3%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 35/36 (97%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 1/42 (2%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 6.9s / 16.2s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 13/17 (76%) |
| meta | 2/2 (100%) |
| numeric | 12/15 (80%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f03` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['carbon', 'c addition', 'addition of c', 'adding c']]
**Q:** What deteriorates the workability of 6.5% Si steel sheet made by the siliconizing process, and how can it be restrained?  
**A:** The workability of 6.5% Si steel sheet is deteriorated by grain boundary oxidization caused by oxygen (O) enrichment at the grain boundaries due to residual water vapor in the heat treatment atmosphere. This deterioration manifests as intergranular fracture, making it difficult to achieve room temperature ductility and form intricate components.

This issue can be restrained through two primary methods:
1. Controlling the dew point of the heat treatment atmosphere (specifically keeping it low), though this is noted as difficult to maintain below 215 K.  
**Cited:** ['6.5si-workability.pdf']  
**Retrieved:** ['magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf', '6.5si-workability.pdf', '6.5si-workability.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf']

### `f07` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['epstein', 'single sheet']]
**Q:** Under what standard test conditions are electrical steels commercially graded for losses?  
**A:** Electrical steels are commercially graded for losses under AC magnetization conditions, specifically by testing with sinusoidally time-varying flux density at peak values of 1.5 or 1.7 T and frequencies of 50 or 60 Hz.  
**Cited:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf']  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', 'es-review.pdf']

### `f12` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['1.55']]
**Q:** What optimal P10/50 core loss and B50 induction were achieved for Fe-6.5 wt% Si steel from the hot band annealed at 1100 C before warm rolling?  
**A:** The optimal magnetic properties achieved originated from the hot band annealed at 1100 °C included a P10/50 core loss of **0.78 W/kg** and B50 induction values that were part of an optimization where high magnetic inductions (B8: 1.36 T, B20: 1.46 T) and low core losses were obtained simultaneously.  
**Cited:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']  
**Retrieved:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The provided context states that after primary annealing (recrystallization), the sample with a hot rolling reduction of **40%** showed the finest microstructure [2]. However, neither excerpt nor any other source in the context provides the specific numerical value for this grain size.  
**Cited:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f14` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['1020']]
**Q:** What was the Mn content of the 3% Si non-oriented steel produced by ArcelorMittal Inox Brazil, and at what temperature was it finally annealed?  
**A:** The Mn content of the 3% Si non-oriented steel produced by ArcelorMittal Inox Brazil was 0.55%. The samples were finally annealed in air after cooling from a holding period at 550 °C for 2 hours, and also underwent intermediate recrystallization annealing at temperatures ranging from 620 to 780 °C.  
**Cited:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf']  
**Retrieved:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'transformation textures in steels.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'transformation textures in steels.pdf']

### `f24` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['shear', 'grain boundar']]
**Q:** Where did nucleation preferentially start during recrystallization of the inclined cold rolled 0.88 wt% Si steel tracked by quasi in-situ EBSD?  
**A:** During the recrystallization of the inclined cold-rolled 0.88 wt% Si steel, nucleation preferentially started from the deformed <111>//ND grains.  
**Cited:** ['tracking-he-reprint.pdf']  
**Retrieved:** ['tracking-he-reprint.pdf', 'tracking-he-reprint.pdf', 'tracking-he-reprint.pdf', 'tracking-he-reprint.pdf', 'reprint-1.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'reprint.pdf']

### `f32` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['850']]
**Q:** At what temperature was the skew cold rolled non-oriented electrical steel annealed to study development of the {113}<uvw> texture?  
**A:** The skew cold rolled non-oriented electrical steel containing 0.88 wt% silicon was annealed at 840 °C for ~60 h (Excerpt [5]). Another excerpt mentions a sample held in the furnace under argon, though it does not specify the exact temperature for that specific test.  
**Cited:** []  
**Retrieved:** ['tracking-he-reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'tracking-he-reprint.pdf', 'reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

