# Eval run `sweep-t0g-questions_reworded`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 25/36 (69%) |
| Route correct | 36/36 (100%) |
| Retrieval hit@4 (answerable) | 33/36 (92%) |
| Cited an expected paper | 28/36 (78%) |
| Key facts present | 27/36 (75%) |
| False refusals (answerable) | 8/36 (22%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 0/36 (0%) |
| Facts were in retrieved context | 32/36 (89%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 0/36 (0%) |
| Fallbacks | 0/36 (0%) |
| Latency median / max | 10.7s / 24.0s |

## By category

| category | correct |
|---|---|
| conceptual | 4/4 (100%) |
| factual | 11/17 (65%) |
| numeric | 10/15 (67%) |

## Failures (read these before trusting the numbers)

### `f01r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['90 nm', '90nm', '~90']]
**Q:** How small did the subgrains get inside the narrow localized deformation zones of titanium sheet rolled to about two-thirds thinner?  
**A:** Inside the narrow localized deformation zones (shear bands) of titanium sheet rolled to approximately two-thirds thinner (67% rolling reduction), the microstructure consisted mainly of fine elongated subgrains with dimensions of about 30 nm in width and 100 nm in length. At this stage, some roughly equiaxed nanosized (sub)grains were also observed within these regions.  
**Cited:** ['328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']  
**Retrieved:** ['328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided context excerpts do not contain information regarding the specific crystal orientations that tend to appear first next to the boundaries of deformed ferrite when an as-cast strip is softened by a heat treatment before cold reduction. The texts discuss precipitate behavior, texture evolution in shear bands (specifically Goss nuclei), and deformation mechanisms, but they do not describe the initial recrystallization orientation sequence at grain boundaries following pre-annealing of an as-cast strip.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'shearbands-texture.pdf', 'reprint.pdf', 'shearbands-texture.pdf', 'on goss orientation in strip cast grain-oriented silicon steel.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; missing [['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** New grains (nuclei) were found to have misorientations of 15°–45°, with a peak at approximately 38°. Additionally, specific observations noted new {111} recrystallized grains nucleating in deformed {111} grains where the orientation was different from their parent due to higher stored energy. In one study, fast-growing grains showed misorientations of 25°–40°, while others were close to Σ7 CSL boundaries (~38°) or Σ13b CSL boundaries (27.8°).  
**Cited:** ['mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf']  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'shearbands-texture-2.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The text does not contain a specific value for flux density (magnetic induction) at exactly 2500 A/m for the 0.2 mm sheet, but it provides values for B8 (at 800 Am-1 or 6400 A/m in some contexts, though typically B8 refers to saturation near that field strength) and B50 (at 5000 Am-1). For a 0.2 mm twin-roll casting sheet of Fe-4.5 wt% Si, the magnetic induction at 5000 Am-1 (B50) is listed as 1.686 T.  
**Cited:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided context excerpts do not contain information about an 'as-cast grain size' specifically for a thin strip that later developed a 'sharp {100}<001>' (cube) recrystallization component. While Excerpt [3] mentions the RIII-PRA sheet had a strong γ-fiber texture and weak Goss components, it does not state this sample developed a sharp cube ({100}<001>) component after annealing; rather, Excerpt [1] notes that increasing annealing time to 20 min causes an α*-fiber (which includes {114} < 481 > , etc.) and the cube component to develop. The text does not explicitly link a specific initial as-cast grain size in a thin strip directly to the formation of a sharp cube texture.  
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about an experiment tracking specific 'same grains' to determine where the first 'new grains' (nucleation recrystallization nuclei) appeared during heat treatment. The texts discuss suppressing B2 ordering phases, grain growth inhibition by solutes/inhibitors, and texture control in electrical steels with varying silicon contents, but they do not describe a specific experiment tracking individual grains to identify the location of initial nucleation.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After being worked at high temperature (where static recrystallisation takes place), the texture of deformed/recrystallised austenite is made up predominantly of the cube component, {100}<001>. The other major components ({332}<113> and {113}<110>) originate from deformation textures in unrecrystallised (deformed) austenite.  
**Cited:** ['transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts do not contain information on how the authors set up the starting orientation specifically to ensure cube-oriented regions formed inside localized shear zones. Excerpt [5] discusses that 'cube deformation bands originate from the retention of initial cube regions' and notes that formation efficiency relies on 'initial cube and near-cube texture components', but it does not describe a specific setup procedure or method used by authors to achieve this.  
**Cited:** []  
**Retrieved:** ['contribution of shear banding to origin of goss texture in silicon iron.pdf', 'reprint.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'main.pdf', 'v10172-012-0165-6.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys became impossible to cold roll specifically 'after sitting around for a few hours'. The texts mention that high silicon alloys are brittle at room temperature due to the formation of ordered phases (e.g., B2 and D03) which makes them impossible for conventional cold rolling, but they do not attribute this brittleness or processing difficulty to a time delay of 'a few hours' after hot working.  
**Cited:** []  
**Retrieved:** ['high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'reprint-1.pdf', 'tracking-he-reprint.pdf', 'advances in the production of high-silicon electrical.pdf', 'reprint-1.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing' (Al) 6.5% Si sheet or its specific rolling temperatures and resulting orientations after final heat treatment. The documents discuss silicon contents of 4.5%, 5%, 5.5%, 5.62%, 5.75%, 5.87%, and 6.5%, but do not mention aluminium-bearing variants with these specifications.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided excerpts do not contain information about a specific furnace temperature used to 'heat treat' (anneal) obliquely cold-rolled motor steel specifically for the purpose of following or developing {113} grains. Excerpt [3] discusses skew rolling and mentions annealing at 850 °C, but does not explicitly link this process to following {113} grains in an 'oblique' (skew) cold-rolled sample as a primary goal; it notes that after skew rolling, a strong near-cube texture ({001}<130>) forms. Excerpt [7] mentions annealing at 850 °C for secondary recrystallization but does not mention following {113} grains.  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'tracking-he-reprint.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'advances in the production of high-silicon electrical.pdf']

