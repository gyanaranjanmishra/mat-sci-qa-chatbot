# Eval run `sweep-t1-questions_reworded`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 23/36 (64%) |
| Route correct | 36/36 (100%) |
| Retrieval hit@4 (answerable) | 33/36 (92%) |
| Cited an expected paper | 27/36 (75%) |
| Key facts present | 25/36 (69%) |
| False refusals (answerable) | 8/36 (22%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 32/36 (89%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 1/36 (3%) |
| Fallbacks | 1/36 (3%) |
| Latency median / max | 8.0s / 14.8s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 10/17 (59%) |
| numeric | 9/15 (60%) |

## Failures (read these before trusting the numbers)

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided context excerpts do not contain information regarding the effect of softening via heat treatment on the specific crystal orientations that appear first next to the boundaries of deformed ferrite. While Excerpt [2] discusses initial texture and rotation paths leading to cube deformation bands, it does not address the scenario where an as-cast strip is softened by heat treatment before cold reduction.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'shearbands-texture.pdf', 'reprint.pdf', 'shearbands-texture.pdf', 'on goss orientation in strip cast grain-oriented silicon steel.pdf']

### `f08r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['110'], ['240']]
**Q:** How coarse were the as-solidified grains when the melt was poured with little versus a lot of overheating, for the high-silicon GO strip?  
**A:** When the melt had low superheat (little overheating), the resulting solidified grains in the as-cast strip were fine and equiaxed. In contrast, when the melt had high superheat (a lot of overheating) or high melt superheat was employed for a grain-oriented electrical steel strip, it resulted in a coarse-grained structure composed of large columnar dendrites/grains.  
**Cited:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf']  
**Retrieved:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'characterization of microstructure, texture and.pdf', 'the effects of superheating on texture and microstructure of fe–4.5 wt% si steel strip by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f09r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['reduc', 'decreas', 'lower', '24.5']]
**Q:** Does heating faster during the final heat treatment of cast thin strip leave more or fewer gamma-fibre grains?  
**A:** Heating faster during the final heat treatment leaves fewer gamma-fiber grains.  
**Cited:** ['evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf']  
**Retrieved:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['25'], ['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** According to the provided text, early works by Russian scientists Titorov [58,59] found that the misorientation angle between a growing grain and the major texture components of the consumed matrix is in the range of **15° to 45°**. Additionally, subsequent analyses mentioned indicate that fast-growing new grains often have misorientations with respect to their deformed matrices ranging from **20° to 45°**, specifically noting peaks at approximately **38°, ~39°, or around Σ7 CSL boundaries (implied as high mobility angles within this range)**.  
**Cited:** ['mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'shearbands-texture-2.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The provided excerpts do not contain enough information to answer this question. While one excerpt lists magnetic induction values for a Twin-roll casting strip with 0.2 mm thickness (1.686 T), it defines the measurement condition as B50, which corresponds to an applied field of 5000 Am-1 in another context and does not explicitly label any value specifically at exactly 2500 A/m.  
**Cited:** []  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f14r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['1020']]
**Q:** In the Brazilian 3% Si study, how much manganese did the steel contain and how hot was its last heat treatment?  
**A:** In the Brazilian 3% Si study (non-oriented grain steel), the steel contained 0.55% Mn and the final annealing temperature used to simulate coiling conditions was 550 °C for 2 h.  
**Cited:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf']  
**Retrieved:** ['mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'reprint.pdf', 'tracking-he-reprint.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** I could not produce a reliably grounded answer to this question from the indexed papers after 2 attempt(s) (last validation error: the answer gives information but 'sources' is empty. List the excerpt numbers the answer relies on, or, if the excerpts do not contain the answer, say so explicitly).  
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about an experiment following specific grains or identifying the location of the first appearance of new grains (nucleation sites) during heat treatment for a low-silicon steel.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After working at high temperatures where recrystallization occurs, the texture of austenite is made up predominantly of the cube component {100}<001>.  
**Cited:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts do not contain specific information regarding how the experimental setup (such as initial sample preparation or pre-straining protocols) was configured to ensure that the starting crystal orientations were suitable for forming cube-oriented regions inside localized shear zones. The texts describe the mechanisms of rotation, stable orientations, and nucleation sites once deformation occurs (e.g., citing an 'initial strong cube texture' in source [5] as a prerequisite), but they do not explain the procedural steps taken by authors to set up these starting conditions.  
**Cited:** []  
**Retrieved:** ['contribution of shear banding to origin of goss texture in silicon iron.pdf', 'reprint.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'main.pdf', 'v10172-012-0165-6.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys would specifically 'become impossible to cold roll' simply by 'sitting around for a few hours'. The texts mention that high-silicon alloys have poor workability at room temperature due to the formation of ordered phases which make them brittle, and they discuss strategies like special thermomechanical processing or rapid solidification to mitigate this brittleness. However, none of the excerpts link the loss of cold-roll capability specifically to a time delay (a few hours) after hot working.  
**Cited:** []  
**Retrieved:** ['high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'advances in the production of high-silicon electrical.pdf', 'reprint-1.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing 6.5% Si sheet'. The documents discuss silicon contents of 4.5% to 6.82%, additions of copper (Cu), and manganese/other elements, but none specifically identify a sheet as both aluminium-bearing and having exactly 6.5% Silicon content in the context of determining its rolling temperature or final crystallographic orientation after heat treatment.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided context excerpts do not contain information about heating treating 'obliquely' (or skew/ inclined) cold-rolled motor steel specifically to follow '{113}' grains. While Excerpt [3] discusses developing {113} texture during the annealing of a skew-cold rolled non-oriented electrical steel at 850 °C, and Excerpt [4] mentions heating samples after conventional rolling for recrystallization studies between 620–780 °C or final annealing at 1020 °C, none explicitly describe the specific heat treatment conditions to 'follow' {113} grains in an obliquely cold-rolled motor steel.  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'tracking-he-reprint.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'advances in the production of high-silicon electrical.pdf']

