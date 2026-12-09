# Purdue AI protocol

Primary route: `ai_component.py::interpret_scenario`, using the endpoint in [RCAC's guide](https://docs.rcac.purdue.edu/services/genai/api/). The environment had no API key; an unauthenticated access check on December 1, 2026 returned HTTP 401. This is an authentication failure, not evidence of a Purdue outage. No token was exposed. The student logged into the browser and the documented manual route was used.

1. In the app's AI scenario review, use the included hypothetical narrative or a cited public source. Download the exact prompt.
2. Paste it into Purdue GenAI Studio. Record the displayed model ID and interaction date. Retain the entire response; do not quietly fix malformed output.
3. Paste the response into the app and validate it. The guard requires exact fields, finite bounded numbers, matching source quotation, assumptions and uncertainties.
4. Challenge unsupported causal claims, calibration, units, time horizon and portfolio implications. Keep the challenge and revised response alongside the original.
5. Record your own review. Apply only after checking meaning and explicitly accepting the scenario assumptions. A passed guard is not proof of truth.
6. Download AI evidence and committee run, put them in `evidence/` and `outputs/`, and commit both. Record any manual overrides. Keep a rejected response as evidence, not as model input.

No fake fallback is returned when the API fails. Missing credentials, timeouts, null responses, malformed JSON and rejected outputs stop the AI path. Numerical baseline calculations remain available and are labeled separately.
