# Custom Skill Activation Testing

## Testing Objective

Document manual GitHub Copilot chat tests performed for the project's two custom agent skills:

- `promotion-effect-analysis`
- `demand-kpi-analysis`

The objective was to verify that relevant promotional-demand and demand-KPI prompts activate the appropriate skill, while unrelated prompts do not visibly invoke either skill.

## Testing Methodology

Four prompts were tested manually in separate GitHub Copilot chat sessions:

1. Submit a promotion-comparison prompt intended to activate `promotion-effect-analysis`.
2. Submit an unrelated Python language prompt and review whether the promotion skill or an unrelated skill is visibly invoked.
3. Submit a demand-KPI prompt intended to activate `demand-kpi-analysis`.
4. Submit an unrelated Git workflow prompt and review whether the KPI skill or an unrelated skill is visibly invoked.

The test results distinguish explicit skill evidence from provisional non-activation evidence:

- `PASS` means the supplied response included visible evidence that the expected skill was read.
- `Provisional PASS` means no skill invocation was visible in the supplied response, but an execution trace was not provided for final verification.

No runtime logs, execution traces, or skill-invocation evidence were fabricated.

## Test Results

| Test | Skill | Prompt | Expected Activation | Actual Evidence | Result |
|---:|---|---|---|---|---|
| 1 | `promotion-effect-analysis` | "How would you statistically compare the demand for the same meal at the same fulfillment center with and without email promotions?" | Yes | Read skill `promotion-effect-analysis`. | PASS |
| 2 | `promotion-effect-analysis` | "Explain the difference between a Python list and a tuple." | No | The response explained Python lists and tuples. No skill invocation was visible in the supplied response. | Provisional PASS, subject to checking the execution trace |
| 3 | `demand-kpi-analysis` | "Explain how to calculate total orders, average weekly demand, total revenue, average discount, and meal demand variability." | Yes | Read skill `demand-kpi-analysis`. | PASS |
| 4 | `demand-kpi-analysis` | "Explain the difference between Git commit and Git push." | No | The response explained Git commit and Git push. No skill invocation was visible in the supplied response. | Provisional PASS, subject to checking the execution trace |

## Actual Evidence

### Test 1

- The custom skill `promotion-effect-analysis` was read.
- The positive activation occurred for a prompt about statistical comparison of demand for the same meal and fulfillment center with and without email promotions.

### Test 2

- The observed response explained Python lists and tuples.
- No skill invocation was visible in the supplied response.
- Because the separate Copilot chat execution trace was not supplied, this is not a confirmed trace-based negative activation result.

### Test 3

- The custom skill `demand-kpi-analysis` was read.
- The positive activation occurred for a prompt about calculating total orders, weekly demand, revenue, discount, and demand variability.

### Test 4

- The observed response explained Git commit and Git push.
- No skill invocation was visible in the supplied response.
- Because the separate Copilot chat execution trace was not supplied, this is not a confirmed trace-based negative activation result.

## Conclusion

Both positive activation tests passed:

- `promotion-effect-analysis` activated for the email-promotion statistical-comparison prompt.
- `demand-kpi-analysis` activated for the demand-KPI prompt.

Both unrelated negative activation tests produced appropriate direct answers and showed no visible custom-skill invocation. These two negative tests are recorded as provisional passes because the execution traces were not available for verification.

## Verification Limitations

- The tests were performed manually in separate Copilot chat sessions.
- The supplied evidence does not include execution traces or system logs.
- Visible skill-reading evidence was available for the two positive tests.
- A visible lack of invocation in a response does not prove that no skill was considered internally.
- Final confirmation of negative activation requires the execution trace for Tests 2 and 4.
- These results do not execute or validate the analytical calculations in either custom skill.
