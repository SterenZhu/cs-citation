# Medical AI citations

Identify whether each claim concerns an AI method, diagnostic accuracy, effects of using the tool in clinical practice, or the safety and benefit of a treatment. Search the computing and clinical claims separately when their evidence comes from different sources.

- **AI methods and benchmarks.** Search DBLP, Crossref, and official proceedings for architectures, training methods, baselines, and public benchmark results. Use the skill's recency and CCF A preference for these claims.
- **Clinical evaluation.** Search PubMed, the journal article, and the study registry when relevant. Prioritize a matching population, intervention or intended use, comparator, outcome, and study design. Use systematic reviews for evidence across studies and the underlying study for a specific performance estimate.
- **Treatment indications, contraindications, and recommendations.** Match the clinical question to the applicable guideline or official product information for the relevant jurisdiction and version. Use comparative clinical studies for treatment effects, with the relevant population and outcome stated.

## AI-assisted diagnosis

Separate algorithm-only accuracy, external clinical validation, clinician performance with AI assistance, and patient outcomes. Match the clinical setting and population, unit of analysis, target diagnosis, reference standard, and operating threshold. For accuracy claims, record sensitivity and specificity or the relevant metric and uncertainty. For claims about generalization, check patient-level splits and whether the external site, time period, or population was actually independent.

Use [STARD-AI](https://www.nature.com/articles/s41591-025-03953-8) to identify the diagnostic accuracy study details needed to judge applicability. A claim that clinicians benefit from assistance calls for a reader study or other comparison of clinician performance. A claim about changes in care or patient outcomes calls for evidence measuring that outcome in the intended workflow.

## Medication recommendation

Define the recommendation target, such as drug class, drug choice, or a medication combination. For EHR-based benchmarks, check the patient split, prediction time, and whether the target is a recorded prescription, an adjudicated decision, or a later outcome. Match metrics such as ranking quality and drug–drug interaction rates to their definitions in the paper.

For a claim about use in practice, check the indication, patient population, comparator, outcome and follow-up. Review how the study handles relevant contraindications, interactions, and adverse events. Agreement with historical prescriptions supports a claim about agreement on that dataset. Clinical effectiveness and safety claims require evidence that measures those outcomes.

## Search examples

| Claim to investigate | PubMed query | Evidence to look for |
| --- | --- | --- |
| An AI screening tool identifies referable diabetic retinopathy across clinical sites. | `diabetic retinopathy autonomous artificial intelligence multicenter diagnostic accuracy` | Target condition, reference grading, site-level validation, sensitivity and specificity. |
| Electronic drug interaction alerts improve prescribing or safety outcomes. | `electronic prescribing drug drug interaction alerts randomized trial adverse drug events` | A deployed or prospective comparison that measured interactions. Offline DDI scores can support a separate benchmark claim. |

For a clinical question, use clinical terminology for the workflow or intervention (such as electronic prescribing alerts), then screen for the actual outcome. Use an additional model-specific query when the claim concerns an AI recommender; include the model name or AI terms and compare its role with the evaluated intervention.

Report the study design and validation setting beside each recommended citation. When the study supports a narrower conclusion, identify that conclusion in the evidence note.
