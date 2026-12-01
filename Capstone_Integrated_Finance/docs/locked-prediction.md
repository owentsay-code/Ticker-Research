# Locked Changed-Input Record — pre-run prediction

Author: Owen Tsay. Received 2026-12-01T18:55:48.435632+00:00.

The following text was supplied by the student in response to an explicit request for an AI-off prediction. The assistant preserves it verbatim and does not independently attest authorship. Experiment selection was AI-assisted.

Input: WACC 10% → 12%. Fixed: annual growth haircut 0 pp; transmission 50%; loss budget 4%; costs 25 bps; SGOV reserve proxy enabled; inherited prices and all other corporate assumptions unchanged. Terminal growth in the code is 3.5%; the prediction below is preserved without correction. No reserved run has occurred as of this commit.

## Student prediction (verbatim)

Corporate value: falls significantly, probably by 20–30%. A higher WACC discounts every future cash flow more heavily. Distant cash flows are hit hardest, and the terminal value is usually most of the total. With a Gordon-growth terminal value and growth around 2–3%, the denominator (WACC − g) goes from about 7–8% to about 9–10%. That alone cuts the terminal value by roughly a quarter. If your model's growth rate is closer to the WACC, the drop will be bigger. If most of the value comes from near-term cash flows, it will be smaller.

Allowed equity allocation and feasibility: shrinks, and may become infeasible. A lower value means less cushion against whatever limit the reserve's policy sets, whether that's a minimum margin of safety, a coverage ratio or a cap on loss relative to value. If the baseline was already close to a constraint, I'd expect the 2-point increase to push the allowed allocation down sharply, possibly to zero or below the minimum the policy requires. That would make the proposed allocation infeasible.

Committee recommendations: both stay at reject, with more conviction. The baseline already recommends reject, and a higher WACC hurts the investment case on every dimension: lower value, a thinner margin of safety and a tighter feasibility constraint. Nothing in the experiment should move either committee toward approval. The one way the outcome could shift is if one committee weighs feasibility differently. Then the reasoning could change from "the value doesn't justify it" to "it isn't allowed at all," even though the decision stays the same.

Why this is the reserved experiment: it isolates the cost of capital, the input everything is most sensitive to. It tests whether the model's valuation, its constraints and its recommendations all move in the same direction when only the discount rate changes.

## Integrity

The immutable commit URL and the later outcome belong in locked-result.md. Do not amend this prediction after observing its result. Any subsequent authorship confirmation is a separate addendum.
