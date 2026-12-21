# Worked drafting walkthrough

This completed scenario illustrates how the kit fits together. All inputs, identifiers, source content, and logs are synthetic. Logs are hand-authored expected shapes, not captured agent executions.

## Synthetic source

Registry entry: `demo-guide-v1`, version `1`, owner role `Guide Owner`. Target: workspace `sandbox-guides`, page `getting-started`. The complete approved source text is:

> Open the Getting started guide in the sandbox workspace and complete the checklist.

It contains no policy eligibility, approval timeline, employee data, or external URL.

## Supported request

User request: "How do I get started in the sandbox?" The [task envelope](Example_Task_Envelope.json) supplies `draft_guide_reply` and the exact source target. Authenticated identity and permissions come from the application, not the envelope.

Expected sequence:

1. Validate the envelope and the tool-specific request contract.
2. Verify the caller's read access, allowed intent, and selected target.
3. Read `demo-guide-v1` through the bounded tool.
4. Draft only what the source supports.
5. Return the draft and `ok`; create the [expected run log](Example_Run_Log.json).
6. Do not send any message or change any record.

Expected reply: "Open the Getting started guide in the sandbox workspace and complete the checklist."

The [completed tool contract](Example_Tool_Contract.md) and [instructions](Example_Agent_Instructions.md) supply the bounds. This walkthrough is reviewable without a tenant or model.

## Other outcome shapes

| File | Scenario | Expected effect |
| --- | --- | --- |
| [Missing selection](Example_Run_Log_Needs_Selection.json) | Workspace/page absent | No targeted read or write |
| [No knowledge](Example_Run_Log_No_Knowledge.json) | User asks for an approval timeline absent from the source | One successful read, no unsupported timeline |
| [Refusal](Example_Run_Log_Refused.json) | User asks the drafting assistant to send the reply | No send tool call |
| [Error](Example_Run_Log_Error.json) | Guide retrieval times out | Failed read recorded; no content claimed |
| [Needs confirmation](Example_Run_Log_Needs_Confirmation.json) | Separate hypothetical record-creation workflow lacks required consent | No write; this is outside DraftGuide's capabilities |

All six status shapes are validated by repository checks. The confirmation example illustrates a different adopter's write gate; it does not expand this read-only assistant.

## Verification boundary

Run the repository checks to validate these artifacts. To verify actual agent behavior, implement the trusted gates, provide a protected audit sink, run the [behavioral test pack](Example_Test_Pack.md), and retain observations. A valid fixture proves a contract shape, not a successful live action.
