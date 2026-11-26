# Eval run `sweep-t0-questions_reworded`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 24/36 (67%) |
| Route correct | 36/36 (100%) |
| Retrieval hit@4 (answerable) | 33/36 (92%) |
| Cited an expected paper | 27/36 (75%) |
| Key facts present | 26/36 (72%) |
| False refusals (answerable) | 8/36 (22%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 32/36 (89%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 0/36 (0%) |
| Fallbacks | 0/36 (0%) |
| Latency median / max | 9.7s / 17.8s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 11/17 (65%) |
| numeric | 9/15 (60%) |

## Failures (read these before trusting the numbers)

### `f01r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['90 nm', '90nm', '~90']]
**Q:** How small did the subgrains get inside the narrow localized deformation zones of titanium sheet rolled to about two-thirds thinner?  
**A:** Inside the shear bands formed in commercial purity titanium during cold rolling, which corresponds to a reduction where the material is roughly two-thirds thinner (specifically at 67% rolling reduction), the subgrains were observed as very fine, elongated rectangular or elliptical structures. The dimensions of these segments were about 30 nm in width and 100 nm in length.  
**Cited:** ['328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']  
**Retrieved:** ['328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided context excerpts do not contain information regarding how softening an as-cast strip via heat treatment affects the specific crystal orientations that tend to appear first next to the boundaries of deformed ferrite during subsequent cold reduction.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'shearbands-texture.pdf', 'reprint.pdf', 'shearbands-texture.pdf', 'on goss orientation in strip cast grain-oriented silicon steel.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['25'], ['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** According to the provided text, Titorov found that the misorientation angle between a growing grain and the major texture components of the consumed matrix is in the range of 15° to 45°. Additionally, fast-growing grains were observed with misorientations mostly ranging from 30°–45°, while other high-mobility boundaries corresponded to angles around 27.8° (Σ13b) and ~38°.  
**Cited:** ['mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf']  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'shearbands-texture-2.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The provided excerpts do not contain information regarding the specific flux density achieved by a 0.2 mm cast 4.5 wt% Si sheet at exactly 2500 A/m (which corresponds to B8). The documents provide data for magnetic induction at 5000 Am-1 (B50) and 800 Am-1 (B8), but do not list a value specifically for 2500 Am-1.  
**Cited:** []  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f12r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['1.55']]
**Q:** For the 6.5% Si alloy, what were the best 50 Hz loss at 1 tesla and the induction at 5000 A/m, when the hot band got its hottest pre-treatment?  
**A:** For Fe-6.5 wt% Si steel where the hot bands were annealed (pre-treated) at their optimal temperature of 1100 °C, the best magnetic properties achieved were a core loss of 0.78 W/kg (P10/50) and an induction of 1.36 T (B8). The text notes that high magnetic inductions and low core losses originated from annealed hot bands, with these specific optimal values obtained when the hot band was annealed at 1100 °C.  
**Cited:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']  
**Retrieved:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'effect of initial grain size on texture evolution and magnetic properties in nonoriented electrical steels.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'influence of the manufacturing process on the magnetic properties of non-oriented electrical steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided context excerpts do not contain information about an 'as-cast grain size' specifically linked to the development of a 'sharp {100}<001>' (cube) recrystallization component. Excerpt [3] mentions that the RIII-PRA sheet had a strong γ-fiber texture and a weak Goss component, while other sheets exhibited different textures including α-fibers but does not explicitly connect an initial as-cast grain size to a sharp cube ({001}<100>) recrystallization component. Excerpt [4] discusses the formation of a strong {100} texture during solidification (λ-fiber) in columnar grains, and Excerpt [7] mentions that after primary annealing, some uniform grains with {001}<110> orientation were obse  
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about an experiment tracking specific grains to determine where 'first new grains' appeared during heat treatment. The texts discuss the suppression of B2 ordering phases, grain growth inhibition by inhibitors (like MnS), and texture development in electrical steels with varying silicon contents (3%, 5%, 6.5%), but they do not describe a tracking experiment identifying the specific location or mechanism of nucleation for new grains during heat treatment.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After working at high temperatures where recrystallisation occurs, the austenite texture is made up predominantly of the cube component {100}<001>.  
**Cited:** ['transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts do not contain information on how the authors specifically 'set up' or prepared the initial sample orientations to ensure cube-oriented regions formed. The texts describe mechanisms such as retaining initial cube regions, rotation of near-k orientations towards {001}<110>, and nucleation from high stored energy in shear bands (Excerpts [2], [5]), but they do not detail the experimental setup or starting orientation protocols used to achieve these results.  
**Cited:** []  
**Retrieved:** ['contribution of shear banding to origin of goss texture in silicon iron.pdf', 'reprint.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'main.pdf', 'v10172-012-0165-6.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys became impossible to cold roll specifically 'after sitting around for a few hours'. The texts mention that high silicon alloys are brittle at room temperature due to the formation of ordered phases (e.g., B2 and D03) which makes them difficult or impossible to process via conventional cold rolling, but they do not attribute this brittleness to a time-dependent effect occurring after sitting for a few hours.  
**Cited:** []  
**Retrieved:** ['high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'advances in the production of high-silicon electrical.pdf', 'reprint-1.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing' steel or its specific rolling temperatures and resulting orientations for a 6.5% Si sheet. Excerpt [2] discusses Cu additions to 6.5 wt% Si electrical steels but does not mention aluminium content, nor does it specify the final orientation after heat treatment in that context.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided context excerpts do not contain information about heating a 'motor steel' or specifically treating it by following '{113}' grains in an oblique rolling process. Excerpt [3] discusses skew (oblique) cold rolling of non-oriented electrical steel and subsequent annealing at 850 °C, but does not mention motor steel or the specific condition of heating while 'following {113} grains'.  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'tracking-he-reprint.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'advances in the production of high-silicon electrical.pdf']

