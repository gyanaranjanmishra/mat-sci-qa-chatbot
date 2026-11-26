# Eval run `sweep-t0-rerun-questions`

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
| Questions needing a retry | 0/42 (0%) |
| Fallbacks | 0/42 (0%) |
| Latency median / max | 9.0s / 13.2s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 15/17 (88%) |
| meta | 2/2 (100%) |
| numeric | 13/15 (87%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f07` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['epstein', 'single sheet']]
**Q:** Under what standard test conditions are electrical steels commercially graded for losses?  
**A:** Electrical steels are commercially graded for losses under AC magnetization conditions, specifically by testing under sinusoidally time varying flux density with peak values of 1.5 or 1.7 T at 50 or 60 Hz.  
**Cited:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf']  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', 'es-review.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The sample with a 40% hot rolling reduction showed the finest (smallest) average primary recrystallized microstructure/grain size.  
**Cited:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f27` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['55', '60', '90']]
**Q:** How can a rotated Goss orientation be created so that shear bands produce cube crystallites in 2.8 wt% Si electrical steel?  
**A:** A rotated Goss orientation is created by rotating the rolling direction of the hot band around the Normal Direction (ND) before cold rolling, a process known as inclined rolling. Specifically for high silicon steels (~2.8 wt% Si), this involves rotating the brass texture commonly found in hot-rolled and annealed steel to create the rotated Goss orientation on surfaces and central layers. Once created, plane-strain compression during subsequent cold rolling (e.g., 50% or 80% thickness reduction) deforms these grains, leading to localized deformation that forms shear bands within them. These shear bands contain cube crystallites which serve as nucleation seeds for the final cube texture during  
**Cited:** ['reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf']  
**Retrieved:** ['reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf', 'reprint.pdf']

### `f32` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['850']]
**Q:** At what temperature was the skew cold rolled non-oriented electrical steel annealed to study development of the {113}<uvw> texture?  
**A:** The skew cold rolled non-oriented electrical steel containing 0.88 wt% silicon was annealed at 840 °C for approximately 60 hours.  
**Cited:** ['development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']  
**Retrieved:** ['tracking-he-reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'tracking-he-reprint.pdf', 'reprint.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

