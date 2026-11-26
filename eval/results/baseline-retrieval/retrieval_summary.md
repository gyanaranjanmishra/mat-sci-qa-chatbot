# Retrieval-only eval (36 answerable questions)

- **hit@1**: 27/36 = 75%
- **hit@4**: 34/36 = 94%
- **hit@10**: 36/36 = 100%
- **MRR@10**: 0.844

## Top-1 cosine score: answerable vs unanswerable
- answerable:   min 0.595 / median 0.698 / max 0.802
- unanswerable: min 0.422 / median 0.468 / max 0.527

## Misses at k=4

- `f08` first hit rank=5 top-4: ['investigation of microstructure and properties of strip-cast 4.5 wt% si non-oriented electrical steel by different rolling processes.pdf', 'fabrication and properties of strip casting 4.5 wt% si steel thin sheet.pdf', 'effect of primary recrystallization microstructure on abnormal growth of goss grains in a twin-roll cast grain-oriented electrical steel.pdf', 'texture and microstructure evolution during different rolling methods instrip-cast grain-oriented 6.5% si steel.pdf']
- `f32` first hit rank=9 top-4: ['tracking-he-reprint.pdf', 'reprint.pdf', 'transformation textures in steels.pdf', 'reprint.pdf']
