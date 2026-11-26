# Eval run `sweep-t1-questions`

42 questions

| metric | value |
|---|---|
| **Overall correct** | 38/42 (90%) |
| Route correct | 42/42 (100%) |
| Retrieval hit@4 (answerable) | 36/36 (100%) |
| Cited an expected paper | 35/36 (97%) |
| Key facts present | 32/36 (89%) |
| False refusals (answerable) | 0/36 (0%) |
| Correct refusals (unanswerable) | 4/4 (100%) |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 35/36 (97%) |
| Crashes | 0/42 (0%) |
| Questions needing a retry | 1/42 (2%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 7.1s / 66.7s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 16/17 (94%) |
| meta | 2/2 (100%) |
| numeric | 12/15 (80%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f07` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['epstein', 'single sheet']]
**Q:** Under what standard test conditions are electrical steels commercially graded for losses?  
**A:** Electrical steels are commercially graded under AC magnetization conditions with sinusoidally time varying flux density, typically at peak values of 1.5 or 1.7 T and frequencies of 50 or 60 Hz.  
**Cited:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf']  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', 'es-review.pdf']

### `f12` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['1.55']]
**Q:** What optimal P10/50 core loss and B50 induction were achieved for Fe-6.5 wt% Si steel from the hot band annealed at 1100 C before warm rolling?  
**A:** The optimal magnetic properties, comprising high magnetic inductions of 1.36 T (B8), 1.46 T (B20) and **low core losses of 0.78 W/kg (P10/50)**, were achieved from the hot band annealed at 1100°C.  
**Cited:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']  
**Retrieved:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The sample with a 40% hot rolling reduction showed the finest microstructure after warm/cold rolling and primary annealing [2]. However, the specific numerical value for the smallest average primary recrystallized grain size is not provided in the excerpts.  
**Cited:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f32` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['850']]
**Q:** At what temperature was the skew cold rolled non-oriented electrical steel annealed to study development of the {113}<uvw> texture?  
**A:** The skew cold rolled non-oriented electrical steel containing 0.88 wt% silicon was annealed at 840 °C for approximately 60 hours. In a related description of the experimental procedure within the same study, samples were also noted to be heated in an argon protected environment and subsequently quenched after holding for pre-determined times (specifically mentioning one instance where a tube furnace was raised to a designated temperature before inserting the sample).  
**Cited:** ['development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']  
**Retrieved:** ['tracking-he-reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'tracking-he-reprint.pdf', 'reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

