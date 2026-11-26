# Eval run `reworded-dense-k4`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 19/36 (53%) |
| Route correct | 35/36 (97%) |
| Retrieval hit@4 (answerable) | 28/36 (78%) |
| Cited an expected paper | 19/36 (53%) |
| Key facts present | 20/36 (56%) |
| False refusals (answerable) | 12/36 (33%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 3/36 (8%) |
| Facts were in retrieved context | 25/36 (69%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 0/36 (0%) |
| Fallbacks | 0/36 (0%) |
| Latency median / max | 6.2s / 152.4s |

## By category

| category | correct |
|---|---|
| conceptual | 2/4 (50%) |
| factual | 9/17 (53%) |
| numeric | 8/15 (53%) |

## Failures (read these before trusting the numbers)

### `f05r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['0.3']]
**Q:** Which copper levels sped up the formation of new grains when heat treating the warm-worked 6.5% Si alloy?  
**A:** The addition of Cu at levels between 0 and 0.5 wt% (specifically mentioned as promoting recrystallization in specimens with up to 0.5 wt% Cu) sped up the formation of new grains during heat treatment.  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']

### `f06r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** The provided excerpts do not contain information regarding softening the as-cast strip with heat treatment before cold reduction and does not describe which specific crystal orientations tend to appear first next to boundaries of the deformed ferrite under these conditions.  
**Cited:** []  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'the effects of superheating on texture and microstructure of fe–4.5 wt% si steel strip by twin-roll strip casting.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf', 'the effects of superheating on texture and microstructure of fe–4.5 wt% si steel strip by twin-roll strip casting.pdf']

### `f10r` (numeric) right paper, fact not in retrieved chunks; missing [['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** The document states that newly nucleated recrystallized grains (new grains) with fast growth, such as {113}⟨031⟩ and {113}⟨121⟩, typically show misorientations of approximately **38°⊕[1̄1̄1]⏞** relative to the deformed matrix grains (e.g., {001}⟨130⟩). Specific ranges mentioned include 30°–45° for fast-growing grains and 25°–30° for other orientations close to Σ CSL boundaries.  
**Cited:** ['development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']  
**Retrieved:** ['development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf']

### `f11r` (numeric) right paper, fact not in retrieved chunks; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The provided context excerpts do not contain information regarding a specific flux density value achieved by a 0.2 mm cast 4.5% Si foil at a magnetizing field of 2500 A/m.  
**Cited:** []  
**Retrieved:** ['texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'advances in the production of high-silicon electrical.pdf']

### `f14r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['0.55'], ['1020']]
**Q:** In the Brazilian 3% Si study, how much manganese did the steel contain and how hot was its last heat treatment?  
**A:** The provided context excerpts do not contain enough information to answer this question. While Excerpt [1] describes a Ti-stabilized interstitial free (IF) steel from CSN, Brazil with an Mn content of 0.19 wt% and mentions austenite regime rolling at 1070°C followed by air-cooling, it does not mention the Brazilian study involving '3% Si' or its specific last heat treatment conditions.  
**Cited:** []  
**Retrieved:** ['mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f15r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['two-step', 'two step', 'tc1'], ['950']]
**Q:** For the 4.5% Si cast strip, how did the single-pass and split cold reduction schedules differ, and how was the metal softened between stages?  
**A:** The provided context excerpts do not contain sufficient information to answer this question specifically regarding 'single-pass' versus 'split-cold-reduction' schedules or the softening methods for a 4.5% Si cast strip.

While excerpt [1] describes processing steps involving hot rolling, warm rolling (softened by heating), and cold rolling, it is performed on an Fe-6.5 wt% Si steel, not 4.5 wt% Si steel as specified in the question.  
**Cited:** []  
**Retrieved:** ['influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'the effects of superheating on texture and microstructure of fe–4.5 wt% si steel strip by twin-roll strip casting.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf']

### `f18r` (numeric) RETRIEVAL MISS (paper); uncited; missing [['3-5', '3–5', '3 to 5', '3% to 5', '3-5%']]
**Q:** How much fuel does a car save by switching from a pump-driven steering assist to a motor-driven one?  
**A:** This corpus covers the following papers:
- 328344920_Nanograin_Formation_within_Shear_Bands_in_Cold-Rolled_Titanium.pdf
- 6.5Si review.pdf
- 6.5Si-workability.pdf
- Advances in the production of high-silicon electrical.pdf
- Characterization of microstructure, texture and.pdf
- Contribution of shear banding to origin of Goss texture in silicon iron.pdf
- Deformation Substructures and Recrystallisation.pdf
- Development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf
- ES-review.pdf
- Effect of Cu addition on microstructure, texture and magnetic properties of 6.5 wt% Si electrical steel.pdf
- Effect of copper precipitates on mechanical an  
**Cited:** []  
**Retrieved:** []

### `f20r` (numeric) RETRIEVAL MISS (paper); uncited; missing [['150']]
**Q:** What grain size gives the lowest losses in premium motor laminations?  
**A:** The provided context states that there is an 'optimum grain size' for given magnetization conditions, but it notes that this optimum will be dependent on texture and silicon content. The text also mentions that a wide spread (non-uniformity) in grain size leads to higher losses rather than specifying a single absolute minimum dimension.  
**Cited:** []  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf', '6.5si-workability.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided excerpts describe grain sizes for specific studies but do not definitively link the 'thin strip' with both an initial as-cast microstructure and the subsequent development of a sharp {100}<001> recrystallization component. Excerpt [2] mentions average grain sizes around 270 µm (range 60-490 µm) for a strip containing a {115} texture, but does not mention the formation of a sharp cube ({001}<001>) recrystallization component. Excerpt [1] discusses the development of a strong alpha-fiber and weakening of other components including the cube component after annealing to 20 minutes in material with an initial microstructure of equiaxed grains and some columnar grains, but does not sp  
**Cited:** []  
**Retrieved:** ['reprint-1.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information regarding an experiment tracking grains through heat treatment to identify where the first new grains appeared specifically in **low-silicon** steel. The texts discuss high-silicon steels (e.g., 3%, 6.5% Si), abnormal grain growth of Goss grains, and B2 ordering reactions in medium-to-high silicon levels (5.5–6%), but do not describe the specific event or location for new grain appearance in low-silicon steel as requested.  
**Cited:** []  
**Retrieved:** ['recent development of non-oriented electrical steel sheets.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf']

### `f25r` (factual) right paper, fact not in retrieved chunks; false refusal; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** The provided excerpts do not explicitly state which two specific orientation components dominate austenite immediately after working at high temperature, except that one source mentions the 'cube (100)(001)' component of the austenite recrystallisation texture as a major component from which ferrite is produced [1] and another notes that under certain conditions (high temp rolling), the resulting ferrite consists mostly of the '{100}{<sup>^}</sup><span style="line-through"></span>(011)' component originating from the cube orientation [4]. The text does not list two components dominating austenite after high-temperature work.  
**Cited:** []  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided text does not explicitly state how the authors 'set up' or manipulated the initial crystallographic orientations to ensure cube regions formed. Instead, it describes that these formations occur based on existing 'initial texture components' and specific rotation paths derived from those starting conditions (Sections 4.1, 4.2). The text notes that for some matrices like M6 in Fe–2.8% Si twin-roll cast strip, the shear band orientation is closer to cube than others due to these initial matrix orientations [3]. It also states that strong cube recrystallization textures are obtained when there is an 'initial strong cube texture' rather than a weaker one found in previous columnar-gr  
**Cited:** []  
**Retrieved:** ['strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'shearbands-texture-2.pdf']

### `f30r` (factual) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** Why did hot-worked Fe-Si alloys with very high silicon become impossible to cold roll after sitting around for a few hours?  
**A:** The provided excerpts do not contain information explaining why hot-worked Fe-Si alloys became impossible to cold roll specifically due to 'sitting around for a few hours'. Excerpt [2] mentions that cold-rolled samples can lose ductility due to 'rapid domain growth' (likely referring to ordering) after processing, and excerpt [4] notes that time delays between hot and cold rolling affect mechanical properties because an order–disorder reaction may start to appear. However, neither text explicitly attributes the failure to a waiting period of 'a few hours', nor do they confirm this specific scenario occurred.  
**Cited:** []  
**Retrieved:** ['6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'advances in the production of high-silicon electrical.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an 'aluminium-bearing 6.5% Si sheet', nor do they specify the rolling temperatures or the strongest orientations for such a material.  
**Cited:** []  
**Retrieved:** ['texture control during the manufacturing of nonoriented electrical steels.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', 'through process texture evolution and magnetic properties of high si non-oriented electrical steels.pdf', 'reprint.pdf']

### `f32r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['850']]
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided context excerpts do not contain information about a specific furnace temperature used to heat treat 'obliquely cold-rolled motor steel' specifically for heating with '{113}' grains. Excerpt [4] mentions warm rolling followed by annealing at 950 C, and Excerpt [2] discusses conventional texture control but does not specify the requested experimental condition.  
**Cited:** []  
**Retrieved:** ['influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'reprint.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf']

### `c01r` (conceptual) right paper, fact not in retrieved chunks; missing [['resistivity']]
**Q:** What's the point of alloying motor steel with Si, and what does it cost you?  
**A:** Alloying motor steel (specifically non-oriented electrical steel) with Silicon (Si) provides soft magnetic material properties suitable for use in transformers, motors, and power generators. Higher silicon concentrations allow for low iron loss even at high frequencies and thin gauges (e.g., 4.5 wt% Si or 6.5 wt% Si). Specifically: 
- Lowers hysteresis loss.
- Reduces audible noise via almost zero magnetostriction in 6.5% Si steel.
- Enables fabrication of unconventional steels using advanced manufacturing like strip casting to improve energy economy and environmental protection.
The 'costs' or trade-offs include:
1) Brittleness: The room temperature brittleness caused by ordered phases make  
**Cited:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']  
**Retrieved:** ['recent development of non-oriented electrical steel sheets.pdf', 'es-review.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf']

### `c04r` (conceptual) right paper, fact not in retrieved chunks; false refusal; missing [['hysteresis'], ['eddy'], ['excess', 'anomalous']]
**Q:** How is total core loss usually broken down into parts?  
**A:** The provided excerpts do not contain enough information to answer how total core loss is usually broken down into its constituent parts, although they discuss measuring total core losses (B-H curve area) and list data for specific materials.  
**Cited:** []  
**Retrieved:** ['6.5si-workability.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'energy efficient electrical steels-magnetic performance prediction and optimization.pdf']

