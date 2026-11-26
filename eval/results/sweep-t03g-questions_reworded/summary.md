# Eval run `sweep-t03g-questions_reworded`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 22/36 (61%) |
| Route correct | 36/36 (100%) |
| Retrieval hit@4 (answerable) | 33/36 (92%) |
| Cited an expected paper | 27/36 (75%) |
| Key facts present | 24/36 (67%) |
| False refusals (answerable) | 8/36 (22%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 32/36 (89%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 0/36 (0%) |
| Fallbacks | 0/36 (0%) |
| Latency median / max | 9.6s / 19.5s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 10/17 (59%) |
| numeric | 8/15 (53%) |

## Failures (read these before trusting the numbers)

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided context excerpts do not contain information regarding the specific crystal orientations that tend to appear first next to the boundaries of deformed ferrite when an as-cast strip is softened by a heat treatment before cold reduction. The texts discuss precipitation behavior, texture evolution in shear bands (specifically Goss nuclei from {111}<112> and {111}<110> grains), deformation band formation, and the effects of two-stage rolling on hysteresis losses, but they do not explicitly describe the initial crystal orientation appearing at ferrite boundaries under the specific condition of pre-softening via heat treatment followed by cold reduction.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'shearbands-texture.pdf', 'reprint.pdf', 'shearbands-texture.pdf', 'on goss orientation in strip cast grain-oriented silicon steel.pdf']

### `f08r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['110'], ['240']]
**Q:** How coarse were the as-solidified grains when the melt was poured with little versus a lot of overheating, for the high-silicon GO strip?  
**A:** When the melt had low superheat (little overheating), the as-cast strips exhibited equiaxed microstructures with random texture and fine grain sizes (~10–270 μm). In contrast, high melt superheat (lot of overheating) resulted in coarse-grained structures composed of large columnar grains or dendrites.  
**Cited:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf']  
**Retrieved:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'characterization of microstructure, texture and.pdf', 'the effects of superheating on texture and microstructure of fe–4.5 wt% si steel strip by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['25'], ['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** New grains (nuclei) typically had a rotation of approximately 20° and ±35° with respect to the rolling direction, or misorientations in the range of 15°–45°, which corresponded to high-mobility boundaries.  
**Cited:** ['mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'shearbands-texture-2.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The text does not contain a specific value for flux density (magnetic induction) measured exactly at 2500 A/m for the 0.2 mm sheet; however, it provides values for B8 (measured at 800 Am-1 or 5000 Am-1 depending on context in different excerpts) and lists a value of 1.482 T for the 0.2 mm twin-roll casting sample under specific test conditions.  
**Cited:** []  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f12r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['1.55']]
**Q:** For the 6.5% Si alloy, what were the best 50 Hz loss at 1 tesla and the induction at 5000 A/m, when the hot band got its hottest pre-treatment?  
**A:** For Fe-6.5 wt% Si steel where the hot bands were annealed (pre-treated) at their optimal temperature of 1100 °C, the best magnetic properties achieved were a core loss of 0.78 W/kg (P10/50) and an induction of 1.36 T (B8).  
**Cited:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']  
**Retrieved:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'effect of initial grain size on texture evolution and magnetic properties in nonoriented electrical steels.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'influence of the manufacturing process on the magnetic properties of non-oriented electrical steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f14r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['1020']]
**Q:** In the Brazilian 3% Si study, how much manganese did the steel contain and how hot was its last heat treatment?  
**A:** In the Brazilian 3% Si study (non-oriented grain steel), the steel contained 0.55% Mn. Its last heat treatment involved annealing at temperatures of 620, 660, 740, and 780 °C for 30 s to evaluate recrystallization and shear band formation.  
**Cited:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf']  
**Retrieved:** ['mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'reprint.pdf', 'tracking-he-reprint.pdf']

### `f15r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['950']]
**Q:** For the 4.5% Si cast strip, how did the single-pass and split cold reduction schedules differ, and how was the metal softened between stages?  
**A:** The two-step (split) schedule involved an intermediate annealing step at 900–1020 °C for 5–60 minutes in a nitrogen atmosphere before continuing to cold rolling. The single-pass (one-step) schedule proceeded directly from the hot-rolled or as-cast state to final thickness without this intermediate heat treatment.  
**Cited:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided context excerpts do not contain information linking specific initial as-cast grain sizes to the development of a 'sharp' cube ({100}<001>) recrystallization texture. While Excerpt [3] mentions that an RIII-PRA sheet (which had a strong γ-fiber and Goss components) started from an as-cast strip with large columnar ferrite grains, it does not specify the exact size of those initial grains nor confirm if this specific condition led to a 'sharp' cube texture. Excerpt [5] discusses how low melt superheat leads to equiaxed microstructures with random textures (LS sample) and high superheat leads to coarse solidified structures with λ-fiber texture (HS sample), but does not explicitly   
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about an experiment tracking specific grains to identify where 'new grains' (nucleation/recrystallization nuclei) appeared during heat treatment for low-silicon steels. The texts discuss the suppression of B2 ordering phases, changes in silicon content effects on phase stability, and general mechanisms of grain growth or recrystallization involving inhibitors, but they do not describe a specific experiment tracking individual grains to locate the first appearance of new ones.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After being worked at high temperature (where static recrystallization occurs), austenite is predominantly composed of the cube component, {100}<001>. Upon transformation to ferrite under these conditions, this results in a weak texture consisting mostly of the {100}<011> component.  
**Cited:** ['transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts do not contain information on how the authors set up the starting orientation specifically for forming cube-oriented regions inside localized shear zones. Excerpt [5] discusses that strong cube recrystallization texture relies on an initial strong cube texture and describes rotation paths from k or near-k orientations, but it does not detail the experimental setup of the starting orientation.  
**Cited:** []  
**Retrieved:** ['contribution of shear banding to origin of goss texture in silicon iron.pdf', 'reprint.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'main.pdf', 'v10172-012-0165-6.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys became impossible to cold roll specifically 'after sitting around for a few hours'. The texts mention that high silicon alloys are brittle at room temperature due to the formation of ordered phases (e.g., B2 and D03) which makes them difficult or impossible to process via conventional cold rolling, but they do not attribute this brittleness to a time-dependent effect occurring after sitting for a few hours.  
**Cited:** []  
**Retrieved:** ['high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'advances in the production of high-silicon electrical.pdf', 'reprint-1.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing' (Al) or 'aluminum-bearing' electrical steel with 6.5% Si content, nor do they specify a rolling temperature for such a material after the final heat treatment.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided excerpts do not contain information about a specific furnace temperature used to 'heat treat' (anneal) obliquely cold-rolled motor steel specifically for the purpose of following or developing {113} grains. Excerpt [3] mentions annealing skew rolled samples at 850 °C, but it does not explicitly link this step to 'following {113} grains', nor does it describe a process involving oblique cold rolling followed by heat treatment specifically for that texture component in the manner described in your question. Excerpt [7] mentions annealing strip-cast steel at 850 °C and heating up to 1200 °C, but this is for grain-oriented electrical steel (Fe-6.5 wt% Si), not necessarily 'motor ste  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'tracking-he-reprint.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'advances in the production of high-silicon electrical.pdf']

