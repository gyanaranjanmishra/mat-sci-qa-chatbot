# Eval run `sweep-t03g-questions`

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
| Latency median / max | 9.2s / 18.3s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 14/17 (82%) |
| meta | 2/2 (100%) |
| numeric | 14/15 (93%) |
| unanswerable | 4/4 (100%) |

## Failures (read these before trusting the numbers)

### `f03` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['carbon', 'c addition', 'addition of c', 'adding c']]
**Q:** What deteriorates the workability of 6.5% Si steel sheet made by the siliconizing process, and how can it be restrained?  
**A:** The workability of 6.5% Si steel sheet is deteriorated by grain boundary oxidization (specifically oxygen enrichment at the grain boundaries). This deterioration manifests as intergranular fracture.

It can be restrained in two ways:
1. By controlling the heat treatment atmosphere to maintain a low dew point, which prevents residual H2O from causing oxidation.  
**Cited:** ['6.5si-workability.pdf']  
**Retrieved:** ['magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf', '6.5si-workability.pdf', '6.5si-workability.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf', 'magnetic properties and workability of 6.5% si steel sheet.pdf', '6.5si-workability.pdf']

### `f07` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['epstein', 'single sheet']]
**Q:** Under what standard test conditions are electrical steels commercially graded for losses?  
**A:** Electrical steels are commercially graded for losses under AC magnetization conditions, specifically by testing under sinusoidally time varying flux density with peak values of 1.5 or 1.7 T at 50 or 60 Hz.  
**Cited:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf']  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', 'es-review.pdf']

### `f13` (numeric) right paper, fact not in retrieved chunks; missing [['7.6']]
**Q:** Which hot rolling reduction gave the smallest average primary recrystallized grain size in strip-cast Fe-6.5 wt% Si grain-oriented steel, and what was that grain size?  
**A:** The sample with a 40% hot rolling reduction showed the finest (smallest) average primary recrystallized microstructure after warm and cold rolling and primary annealing. However, the specific numerical value for the grain size is not provided in the excerpts.  
**Cited:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f14` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['1020']]
**Q:** What was the Mn content of the 3% Si non-oriented steel produced by ArcelorMittal Inox Brazil, and at what temperature was it finally annealed?  
**A:** The Mn content of the 3% Si non-oriented steel produced by ArcelorMittal Inox Brazil was 0.55%. The samples were initially cooled in air after being held at 550°C for 2 hours, and then subsequently annealed with partial recrystallization at temperatures ranging from 620 to 780°C (specifically 620, 660, 700, 740, and 780°C) for 30 seconds.  
**Cited:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf']  
**Retrieved:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'transformation textures in steels.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'transformation textures in steels.pdf']

