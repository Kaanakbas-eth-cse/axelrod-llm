# Literature search

Done on 19 December 2026, after a first quick search that missed several papers. It supports
the related work of the introduction, and in particular two negative statements: we found no
study that places strategies written as code by language models on networks, and none that
varies the noise level for such strategies.

## Protocol

1. **Queries.** Fourteen fixed queries on OpenAlex and on arXiv, 25 records per query and
   database (`scripts/literature_search.py`). Duplicates are merged on the title. Result: 387
   records, in `literature_hits.csv`, with the queries that found each one.
2. **Citations.** Papers that cite the closest ones (Willis et al., Sistla and Kleiman-Weiner,
   Payne and Alloui-Cros, Han et al.), as listed by OpenAlex.
3. **Web search.** A few free searches, to catch what the databases miss.
4. **Selection.** On titles, then on abstracts (about 40 read). A paper is kept if it studies
   (a) language models in a repeated dilemma, (b) strategies written as code by language models,
   (c) repeated strategies under noise, in finite populations or on networks.
5. **Reading.** The three closest papers were searched in full text for networks, noise levels
   and the handling of invalid programs. The others are cited for what their abstract states.
6. **Checking.** Authors, title, year, volume and pages come from Crossref or arXiv. Preprints
   since published are cited in their published version.

## Closest work

| Paper | Who plays | Noise | Structure | Invalid programs |
|---|---|---|---|---|
| Willis et al. 2025 (arXiv 2501.16173) | code, 2 models | 0 and 10% | none, Moran, 12 agents | repaired by hand or replaced |
| Zúñiga Bolívar 2026 (arXiv 2605.29874) | code, 4 models | 0 and 10% | none, Moran, 12 agents | regenerated |
| Zúñiga Bolívar 2026 (arXiv 2608.10262) | code, 4 models, one converter | 0 and 10% | none, Moran, 12 agents | regenerated |
| Sistla and Kleiman-Weiner 2025 | code that reads the opponent's code | none found | none, replicator dynamics | no count found |
| Han et al. 2025 | the model, move by move | not looked up | networks | does not apply |
| Sampani et al. 2026 (arXiv 2610.32726) | the model, move by move | none | line, cycle, star, up to 20 agents | does not apply |
| Ferraz de Arruda et al. 2026 (arXiv 2606.30454) | the model, move by move | no action errors; random agents added | networks of a human experiment | does not apply |
| This paper | code, 6 small open models | 0, 1, 2, 5 and 10% | 6 networks, 900 nodes | counted and reported |

The first three studies draw strategies by attitude (aggressive, cooperative, neutral) and ask
which attitude wins. We judge each program on its own, against generous Tit for Tat. The results
are therefore not directly comparable, although both point to a weakness under noise.

## Second check, 20 December 2026

- Title, year, volume and pages of all 29 entries were compared again with Crossref and arXiv. No
  error was found, and none of the five arXiv preprints lists a published version.
- The abstracts behind each sentence of the introduction were read again. The introduction now
  separates models that play each move from models that write a strategy in advance. In Willis et
  al. and Zúñiga Bolívar the strategy is first written in words, then converted to code.
- "Noise favours aggressive strategies" became "noise generally makes aggressive outcomes more
  frequent": in Willis et al. one of the conditions shown goes the other way.
- The full texts of Sistla and Kleiman-Weiner and of Ferraz de Arruda et al. were searched for
  noise and structure (table above).

## Limits

- One person's project and one pass: no second reader checked the selection.
- Two databases, in English. Titles and abstracts only, except for the closest papers.
- "Emergent Behavior in Iterated Prisoner's Dilemma" (Authorea, 2026,
  doi 10.22541/au.177023560.04735734) could not be opened. It may be relevant.
- The field moves fast: several of the papers kept are less than six months old. The search should
  be run again just before a submission.
