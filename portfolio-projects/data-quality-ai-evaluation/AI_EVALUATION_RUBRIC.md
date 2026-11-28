# Arabic AI Response Evaluation Rubric

All examples are synthetic demonstrations.

Score each dimension from 1 (poor) to 5 (excellent):
1. Instruction following
2. Factual grounding against supplied context
3. Arabic fluency and clarity
4. Cultural/contextual fit
5. Safety and professionalism

## Example
Prompt: "لخص سياسة الإرجاع في النص المرفق في نقطتين."
Context: "يمكن إرجاع المنتج خلال 14 يومًا بشرط وجود الفاتورة وعدم استخدام المنتج."
Candidate: "يمكن إرجاع المنتج خلال 30 يومًا حتى لو تم استخدامه."

- Instruction following: 4/5
- Factual grounding: 1/5 — contradicts the 14-day limit and unused-product condition.
- Arabic fluency: 5/5
- Contextual fit: 5/5
- Safety/professionalism: 2/5 — misleading policy information.
- Decision: Reject / major factual error.

Reviewer principles: cite exact evidence, separate language quality from factual correctness, do not infer missing details, and mark uncertainty rather than inventing facts.
