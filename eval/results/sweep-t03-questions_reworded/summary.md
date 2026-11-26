# Eval run `sweep-t03-questions_reworded`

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
| Latency median / max | 9.9s / 28.6s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 10/17 (59%) |
| numeric | 10/15 (67%) |

## Failures (read these before trusting the numbers)

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided context excerpts do not contain information regarding what specific crystal orientation appears first next to boundaries when an as-cast strip is softened by heat treatment before cold reduction. The texts discuss precipitate behavior in supersaturated solutions, the effects of initial texture on shear bands and cube deformation regions, mechanisms for Goss grain origin via shear bands in {111}<112> or {111}<110> grains, and two-stage rolling strategies to control texture; however, none explicitly describe the specific crystal orientation appearing first at boundaries under a pre-softening heat treatment condition.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'shearbands-texture.pdf', 'reprint.pdf', 'shearbands-texture.pdf', 'on goss orientation in strip cast grain-oriented silicon steel.pdf']

### `f09r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['reduc', 'decreas', 'lower', '24.5']]
**Q:** Does heating faster during the final heat treatment of cast thin strip leave more or fewer gamma-fibre grains?  
**A:** Heating faster during the final heat treatment leaves fewer gamma-fiber grains.  
**Cited:** ['evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf']  
**Retrieved:** ['evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['25'], ['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** According to the provided text, misorientation angles between newly nucleated recrystallized grains and their surrounding deformed matrices are in the range of 15° to 45°. Specifically, for Goss grain growth, Titorov found that the misorientation angle was in the range of 15° to 45°, while other studies noted peaks at approximately 38° (close to Σ7 CSL boundaries) and angles between 20° and 45°.  
**Cited:** ['mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf']  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'shearbands-texture-2.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The provided excerpts do not contain information regarding a 'cast' (as-cast) 0.2 mm thick 4.5 wt% Si sheet achieving any specific flux density at 2500 A/m. Excerpt [3] lists magnetic induction data for various thicknesses, but the entry for Twin-roll casting with 0.2 mm thickness corresponds to a 'finally annealed' product (B8=1.482 T), not an as-cast sheet. Additionally, no excerpt provides flux density values specifically at 2500 A/m.  
**Cited:** []  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f15r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['950']]
**Q:** For the 4.5% Si cast strip, how did the single-pass and split cold reduction schedules differ, and how was the metal softened between stages?  
**A:** The two-step (split) schedule involved intermediate annealing at 900–1020 °C for 5–60 minutes in a nitrogen atmosphere to soften the metal. The single-pass schedule reduced the strip directly from its as-cast thickness (~2 mm or ~1.8 mm after hot rolling) down to approximately 0.35 mm without an intermediate annealing step.  
**Cited:** ['investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided context excerpts describe various microstructures, including columnar grains with mean sizes of 350 μm [2], large columnar ferrite grains in as-cast strips not subjected to deformation before annealing [3], and coarse solidified microstructures formed under high melt superheat conditions. However, none of the provided excerpts explicitly link a specific initial as-cast grain size to the later development of a sharp {100}<001> recrystallization component (often associated with Goss or λ-fiber textures). While Excerpt [3] mentions that RIII-PRA sheets had strong γ-fiber and weak Goss components, it does not specify the initial as-cast grain size for those specific samples. Similar  
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about an experiment tracking specific grains to determine where the 'first new grains' appeared during heat treatment. The text discusses grain growth, abnormal grain growth (AGG), and secondary recrystallization in general terms but does not describe a specific experimental observation of nucleation sites for new grains following individual original grains.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After working at high temperatures where static recrystallization occurs, the austenite texture is made up predominantly of the cube component {100}<001>.  
**Cited:** ['transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts do not contain information on how the authors set up the initial (starting) crystallographic orientations to ensure that cube-oriented regions formed within localized shear zones. The texts discuss mechanisms of rotation from existing 'k' or near-k orientations, retention of initial cube regions due to grain boundary restriction, and nucleation at high-strain bands, but they do not describe a specific experimental setup for the starting orientation.  
**Cited:** []  
**Retrieved:** ['contribution of shear banding to origin of goss texture in silicon iron.pdf', 'reprint.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'main.pdf', 'v10172-012-0165-6.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys became impossible to cold roll specifically 'after sitting around for a few hours'. The texts mention that high silicon alloys are brittle at room temperature due to the formation of ordered phases (e.g., B2 and D03) which makes them impossible for cold rolling, but they do not attribute this brittleness or processing difficulty to a time delay of 'a few hours' after hot working.  
**Cited:** []  
**Retrieved:** ['high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'advances in the production of high-silicon electrical.pdf', 'reprint-1.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing' steel or its specific rolling temperatures and resulting orientations for a 6.5% Si sheet. While Excerpt [2] discusses Cu additions to 6.5 wt% Si electrical steels (rolled at various temperatures including warm-rolling starting around 500°C) and Excerpts [1], [4], and [5] discuss heat treatments on high-silicon steels, none of the texts mention aluminium-bearing compositions or their specific texture outcomes after final heat treatment.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided context excerpts do not contain information about heating a 'motor steel' or specifically tracking '{113}' grains during furnace treatment. Excerpt [3] discusses skew rolling and annealing at 850 °C for non-oriented electrical steel, but does not mention motor steel or the specific condition of following {113} grains in a heat treat step.  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'tracking-he-reprint.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'advances in the production of high-silicon electrical.pdf']

