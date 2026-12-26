# 01 · Discover the right task
Sources [KRUG] [NORMAN] [RESEARCH] [WAF]. The examples below are hypothetical.

1. Collect inputs from the brief, current UI, support issues, analytics with legitimate access, brand assets, content owners and technical constraints. Separate observed evidence, owner requests and hypotheses. Rank by task frequency, consequence of failure and reach. Document dissent where revenue goals conflict with a user's informed choice.
2. Write one sentence: “When …, the visitor needs to … so they can …”. Name the main entry path, success event and harm to avoid. Define the smallest useful end-to-end scope and one explicit exclusion. Record offline/slow connection, languages, maintenance capacity, privacy, cost and release constraints.
3. Translate each priority into a test. Example: “Given an expired notice, when a guardian opens the old link, show its date and status and provide a current notice link.” Define a measurement method before setting a numeric target. Unknown baselines remain unknown.
4. Inventory pages by intent, actual content, data owner, expiry, access level and destination. Identify the riskiest assumption. Validate with a small prototype, neutral task and representative people if available. Record evidence dates, recruitment bias, excluded groups, consent, recording access and deletion date. Observe hesitation and recovery without hints, with consent. Assign translation, review and expiry owners by locale. An agent walkthrough is a hypothesis check.
5. Choose a scope. A copy fix needs the affected views and wrapping check. A new storefront needs a purchase journey, business rules and safe payment boundaries. A public demo may stop at a clearly simulated confirmation. A migration needs compatibility and recovery evidence.

| Product | First useful decision | Objective evidence |
|---|---|---|
| School | Find a current notice by class and date on a phone | Locate a real item without knowing an internal department name |
| Store | Choose an available variant at a known delivered cost | Price and stock match through cart and confirmation |
| Portfolio | Assess capability for a specific problem | Open relevant work, understand role and reach contact |
| Operations tool | Find the next exception needing action | Correct record, permissions and understandable result |
| Editorial site | Understand recency and relevance | Find author/date and navigate to related material |

Use the brief template when context must survive a handoff. Keep one shared source of truth. For a multi-agent project identify the current writer, edited areas, pending checks and explicit authority before switching tools.
