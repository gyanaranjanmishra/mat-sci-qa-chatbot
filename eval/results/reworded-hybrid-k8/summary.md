# Eval run `reworded-hybrid-k8`

36 questions

| metric | value |
|---|---|
| **Overall correct** | 22/36 (61%) |
| Route correct | 36/36 (100%) |
| Retrieval hit@4 (answerable) | 32/36 (89%) |
| Cited an expected paper | 23/36 (64%) |
| Key facts present | 24/36 (67%) |
| False refusals (answerable) | 7/36 (19%) |
| Correct refusals (unanswerable) | n/a |
| Answered but cited nothing | 3/36 (8%) |
| Facts were in retrieved context | 32/36 (89%) |
| Crashes | 0/36 (0%) |
| Questions needing a retry | 0/36 (0%) |
| Fallbacks | 0/36 (0%) |
| Latency median / max | 7.7s / 35.0s |

## By category

| category | correct |
|---|---|
| conceptual | 3/4 (75%) |
| factual | 11/17 (65%) |
| numeric | 8/15 (53%) |

## Failures (read these before trusting the numbers)

### `f05r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['0.3']]
**Q:** Which copper levels sped up the formation of new grains when heat treating the warm-worked 6.5% Si alloy?  
**A:** According to the provided texts, Cu addition in the range of up to 0.5 wt% promotes recrystallization (the formation of new grains) during annealing after warm rolling.  
**Cited:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf']  
**Retrieved:** ['effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'reprint-1.pdf', 'reprint-1.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'influence of hot rolling reduction rate on the microstructure, texture and magnetic properties of a strip-cast fe-6.5 wt% si grain-oriented electrical steel.pdf']

### `f06r` (factual) right paper, fact not in retrieved chunks; missing [['411', '4 1 1']]
**Q:** If the as-cast strip is softened by a heat treatment before cold reduction, which crystal orientation tends to appear first next to boundaries of the deformed ferrite?  
**A:** Based on the provided context, if the as-cast strip (which consists of supersaturated solid solution without precipitates) is subjected to hot rolling and subsequently annealed, the subsequent cold rolling promotes nucleation. However, during conventional continuous annealing or final recrystallization in NO steels, orientations such as _{111}_ are highly favorable for nucleation after limited rolling strains (of the order < 10%), while desired __{001}_ _orientations operate only after larger reductions. In shear bands within deformed matrices around {111}h110i and {111}h112i, cube nuclei form from these regions due to orientation dispersion and higher dislocation accumulation rates in speci  
**Cited:** ['texture control during the manufacturing of nonoriented electrical steels.pdf']  
**Retrieved:** ['effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'shearbands-texture.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'transformation textures in steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf']

### `f10r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['55']]
**Q:** By how many degrees were new grains typically rotated relative to the worked grains around them when they first formed?  
**A:** The provided excerpts do not explicitly state a single typical degree of rotation for all cases, but provide specific ranges and values depending on the context. Excerpt [1] notes that new {111} recrystallized grains have an orientation 'different' from their parent grains due to higher stored energy. Excerpts describing shear bands indicate misorientations between Goss nuclei and surrounding deformed matrix or newly nucleated neighbors in the ranges of 20°–45°, with specific mentions of peaks around ~38°, and that new Goss grains form within shear bands which may be inclined at angles such as ~17° to rolling direction (though this is inclination, not rotation). Excerpt [6] notes that newly   
**Cited:** []  
**Retrieved:** ['evolution of recrystallization texture in nonoriented electrical steels.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'mechanism of secondary recrystallization of goss grains in grain oriented electrical steel.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'reprint.pdf', 'evolution of recrystallization texture in nonoriented electrical steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf']

### `f11r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal; missing [['1.589']]
**Q:** What flux density at 2500 A/m did the 0.2 mm cast 4.5% Si foil achieve?  
**A:** The provided text mentions magnetic induction values (B8, B25, and B50) corresponding to field strengths of 800 Am-1, 3979 Am-1 (approximated as intermediate between listed values in context or specifically labeled), but it does not contain data for a flux density at exactly 2500 A/m. Additionally, while the text mentions achieving thicknesses like 0.2 mm and even thinner foils, none of the excerpts explicitly list a magnetic induction value measured specifically at an excitation current corresponding to 2500 A/m.  
**Cited:** []  
**Retrieved:** ['fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'reprint-1.pdf']

### `f12r` (numeric) FACT WAS IN CONTEXT -> generation miss; uncited; missing [['1.55']]
**Q:** For the 6.5% Si alloy, what were the best 50 Hz loss at 1 tesla and the induction at 5000 A/m, when the hot band got its hottest pre-treatment?  
**A:** Based on the provided excerpts, for Fe-6.5 wt% Si steel, the optimal magnetic properties (highest inductions and lowest core losses) were achieved when the hot bands were annealed at 1100 °C before warm rolling [1]. Under these conditions, the average magnetic induction at 5000 A/m ($B_{50}$) was **1.46 T** [1], and the low frequency core loss (iron loss) at 1.0 T with 50 Hz ($P_{10/50}$) was **0.78 W/kg** [1]. Note that excerpt [4] references a different study using Cu additions where iron losses decreased as annealing temperature increased, but does not provide the specific optimal values for standard 6.5% Si alloy in this context.  
**Cited:** []  
**Retrieved:** ['influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'effect of initial grain size on texture evolution and magnetic properties in nonoriented electrical steels.pdf', 'influence of grain size and texture prior to warm rolling on microstructure, texture and magnetic properties of fe-6.5 wt% si steel.pdf', 'high-strength low-iron-loss silicon steels fabricated by cold rolling.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf']

### `f14r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['0.55'], ['1020']]
**Q:** In the Brazilian 3% Si study, how much manganese did the steel contain and how hot was its last heat treatment?  
**A:** According to the provided text, in a specific Brazilian Ti-stabilized interstitial free (IF) steel study used for adiabatic shear band research [8], the chemical composition included **0.19 wt% Mn**. The material description states the plate was obtained by multiple-pass hot rolling followed by air-cooling; it does not mention any final heat treatment step or specify a temperature for one, though prior to that process the steel underwent heating in the austenite regime at 1070°C [8].  
**Cited:** ['mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf']  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'transformation textures in steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', '6.5si-workability.pdf', '6.5si-workability.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf']

### `f20r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What grain size gives the lowest losses in premium motor laminations?  
**A:** The provided context does not explicitly state a specific single numerical value for 'the' optimum or lowest-loss grain size that applies universally to all premium motor laminations. However, it indicates that an **optimum grain size** is dependent on texture and silicon content [1]. Furthermore, research suggests there are two ranges of interest: grain sizes in the range of **30–86 μm** showed good core losses (though this specific numeric range appears to be from a source not listed among excerpts 1-2), while a size of approximately **57.4 μm** was suggested as beneficial for B50 but beyond which larger grains might induce undesirable increases in anomalous loss [2]. Additionally, it is n  
**Cited:** []  
**Retrieved:** ['energy efficient electrical steels-magnetic performance prediction and optimization.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'recent development of non-oriented electrical steel sheets.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf']

### `f22r` (numeric) RETRIEVAL MISS (paper); uncited; missing [['300']]
**Q:** How large were the as-cast grains in the thin strip that later developed a sharp {100}<001> recrystallization component?  
**A:** The provided context excerpts describe various as-cast grain sizes for different steels and processes (e.g., 270 μm, ~240 μm) but do not contain information linking a 'thin strip' that developed a sharp {100}<001> recrystallization component to specific initial as-cast grain dimensions.  
**Cited:** []  
**Retrieved:** ['investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'evolution of recrystallization microstructure and texture during rapid annealing in strip-cast non-oriented electrical steels.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'reprint-1.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'characterization of microstructure, texture and.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'effect of hot band annealing on microstructure, texture and magnetic properties of non-oriented electrical steel processed by twin-roll strip casting.pdf']

### `f24r` (factual) RETRIEVAL MISS (paper); false refusal; missing [['111'], ['shear', 'grain boundar']]
**Q:** In the experiment that followed the same grains through a heat treatment, where did the first new grains appear in the low-silicon steel?  
**A:** The provided context excerpts do not contain information about tracking specific grains during an experiment or identifying exactly 'where' (spatially) the first new grains appeared in a low-silicon steel after heat treatment.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'mechanistic approach of goss abnormal grain growth in electrical steel theory and argument.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'evolution of microstructure and texture in grain-oriented 6.5%si steel processed by strip-casting.pdf', 'recent development of non-oriented electrical steel sheets.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf']

### `f25r` (factual) FACT WAS IN CONTEXT -> generation miss; missing [['copper', 'cu '], ['brass']]
**Q:** Which two orientation components dominate austenite after it has been worked at high temperature?  
**A:** After working (rolling) austenite at a sufficiently high temperature, static recrystallization takes place. Under these conditions, the texture of recrystallized austenite is made up predominantly of the cube component, {100}<001>.  
**Cited:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf']  
**Retrieved:** ['transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf', 'transformation textures in steels.pdf']

### `f27r` (factual) FACT WAS IN CONTEXT -> generation miss; uncited; missing [['inclined', 'cross'], ['55', '60', '90']]
**Q:** How did the authors set up the starting orientation so that cube-oriented regions would form inside localized shear zones?  
**A:** The provided context excerpts describe how various initial orientations (such as rotated Goss, near-cube, {111}<110>, and specific deviations from ideal cube) lead to the formation of cube-oriented regions or nuclei within shear bands during deformation. For example, excerpt [8] notes that 'rotated Goss gradually rotates to the cube when shear bands form'. Similarly, excerpts [4], [6], and [2] discuss how initial orientations deviating within specific ranges (e.g., ±10° from ideal cube) or belonging to components around {111}<110> can result in shear bands that eventually adopt cube orientations. The texts also mention the importance of having a strong initial cube texture for obtaining this  
**Cited:** []  
**Retrieved:** ['strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'contribution of shear banding to origin of goss texture in silicon iron.pdf', 'mater sc engin a 457 (2007) 205 adiabatic shear bands steel.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'v10172-012-0165-6.pdf', 'strong cube recrystallization texture in silicon steel by twin-roll casting process.pdf', 'shearbands-texture-2.pdf', 'reprint.pdf']

### `f31r` (numeric) RETRIEVAL MISS (paper); false refusal; missing [['250'], ['115']]
**Q:** For the aluminium-bearing 6.5% Si sheet, what rolling temperature was used and which orientation was strongest after the final heat treatment?  
**A:** The provided context excerpts do not contain information regarding an "aluminium-bearing 6.5% Si sheet" or its specific rolling temperatures and post-heat-treatment orientations. The documents discuss high-silicon steels (Fe-Si systems), Cu-bearing non-oriented electrical steel, Titanium alloys, and general texture control in NO electrical steels without mentioning aluminium as a primary alloying element for 6.5% Si sheets.  
**Cited:** []  
**Retrieved:** ['the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', 'effect of copper precipitates on mechanical and magnetic properties of cu-bearing non-oriented electrical steel processed by twin-roll strip casting.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'the effect of heat treatments and si contents on b2 ordering reaction in high-silicon steels.pdf', '328344920_nanograin_formation_within_shear_bands_in_cold-rolled_titanium.pdf', '6.5si-workability.pdf']

### `f32r` (numeric) FACT WAS IN CONTEXT -> generation miss; false refusal
**Q:** What furnace temperature was used to heat treat the obliquely cold-rolled motor steel while following the {113} grains?  
**A:** The provided excerpts describe experiments on electrical steels (including 2.8 wt% Si, non-oriented grain steels with 3.0% Si, and interstitial free steels) involving cold rolling at various angles and subsequent annealing. However, none of the excerpts mention 'motor steel' specifically in conjunction with heating treatment following '{113} grains'. Excerpt [7] mentions skew (oblique) cold rolled non-oriented electrical steel being heated to 850 °C for various times under an argon environment, but does not link this to a specific process of 'following {113} grains' in the context of motor steel. The question cannot be answered from the provided texts.  
**Cited:** []  
**Retrieved:** ['reprint.pdf', 'storedenergy-ebsd.pdf', 'tracking-he-reprint.pdf', 'texture control during the manufacturing of nonoriented electrical steels.pdf', 'influence of thermomechanical processing on shear bands formation and magnetic properties of a 3 si non-oriented electrical steel.pdf', 'transformation textures in steels.pdf', 'development of the {113}〈uvw〉 texture during the annealing of a skew cold rolled non-oriented electrical steel.pdf', 'transformation textures in steels.pdf']

### `c01r` (conceptual) FACT WAS IN CONTEXT -> generation miss; missing [['saturation', 'brittle', 'flux density', 'induction', 'rollability', 'workability']]
**Q:** What's the point of alloying motor steel with Si, and what does it cost you?  
**A:** The point of alloying pure iron (motor steel) with silicon is to dramatically improve magnetic permeability and electrical resistivity while decreasing coercivity. However, this comes at the cost of sacrificing much of the material's overall magnetic strength.  
**Cited:** ['6.5si review.pdf']  
**Retrieved:** ['review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', '6.5si review.pdf', 'es-review.pdf', 'recent development of non-oriented electrical steel sheet for automobile electrical devices.pdf', '6.5si review.pdf', 'review of fe-6.5 wtsi high silicon steel—a promising soft magnetic material for sub-khz application.pdf', 'effect of cu addition on microstructure, texture and magnetic properties of 6.5 wt% si electrical steel.pdf', 'recent development of non-oriented electrical steel sheets.pdf']

