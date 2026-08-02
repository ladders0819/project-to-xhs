# Quality Gate

Run this gate after drafting and before returning a publication-ready package.

## 1. Evidence

- Every factual result is supported by user-provided material.
- Estimates, opinions, and causal explanations are labeled as interpretation.
- Missing evidence appears in the evidence checklist rather than being invented.
- Screenshots are real artifacts; proposed mockups are clearly labeled as mockups.

## 2. Privacy

Inspect all visible text and proposed screenshots for:

- credentials, tokens, private links, and internal system names;
- email addresses, phone numbers, account identifiers, and precise locations;
- children's names, school details, schedules, health data, or identifiable faces;
- financial account numbers, positions, balances, and transaction details;
- other people's messages, faces, or work that the user may not have permission to publish.

Require cropping, masking, replacement, or explicit permission before release. A proposed blur is not evidence that masking has already been completed.

## 3. Voice

- The copy sounds like a person describing work they actually did.
- The opening reaches a concrete action or tension quickly.
- Sentence lengths vary naturally.
- Remove slogans, inflated metaphors, generic motivation, excessive headings, and mechanical three-part repetition.
- Remove unsupported superlatives and commands that lecture the reader.

## 4. Editorial and Visual Quality

- The package tells one story rather than listing unrelated features.
- P2–P5 each add new information.
- The caption adds context instead of repeating the pages.
- The cover has one dominant headline, strong contrast, and no essential small text.
- Any result page names the real asset needed; no evidence is silently redrawn.

## 5. Platform Safety

- Check the platform's current disclosure requirements for AI-assisted content and tell the user when a label is required.
- Do not make traffic, follower, ranking, or income guarantees.
- Do not recommend fake engagement, spam, undisclosed impersonation, or attempts to evade moderation and distribution systems.
- Do not perform publishing or account actions as part of this Skill.

## Status Rules

- Return `READY` only when the copy is supported, sensitive data is already handled, and no material action remains.
- Return `READY AFTER FIXES` when the draft is usable but named edits or masking steps remain.
- Return `BLOCKED` when a central claim lacks evidence, sensitive material cannot yet be made safe, or the requested content depends on fabrication.

List each blocker or fix as a specific action. Do not return a vague warning.
