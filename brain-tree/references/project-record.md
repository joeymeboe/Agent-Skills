# Brain Tree project record

Use this structure for the current project's authoritative record. Adapt the
presentation to its size and domain while retaining the information needed to
execute, verify, and resume. Keep this as a working project record, not a diary.
Use Markdown for readable plans, or an existing structured project format when
available. Do not create redundant formats without a practical need.

## Contents

- Project brief
- Tree index
- Leaf record
- Parent integration record
- Scheduling and progress
- Decisions, changes, and continuation

## Project brief

```text
Project:
Original request and intended outcome:
Requested scope: planning only / planning and execution
N:
M:
Plan revision:
Expected counts: leaves / internal nodes / total
Actual expansion: complete / explicitly listed unexpanded branches
Final acceptance criteria and verification methods:
Requirements and constraints:
Scope boundaries:
Existing inputs and work:
Available resources and responsible roles:
Budget or deadline, if supplied:
Proposed schedule and estimate uncertainty:
Assumptions and open questions:
Authoritative record and output locations:
```

Record proposed roles or schedules as proposals. Leave unknown facts explicitly
unknown and identify their resolution condition. Record supplied dates with their
relevant timezone or working-calendar assumptions.

## Tree index

Use one row per node when practical. For a large tree, use expandable branch
sections or indexed records and state which details remain unexpanded.

| ID | Parent | Depth | Outcome | Kind | Blocking dependencies | Status | Record/output |
|---|---|---:|---|---|---|---|---|
| root | — | 0 | Project outcome | Integration | As required | planned | Project brief |

Give each nonroot node one parent. Give every node above depth M exactly N
children. Use the IDs returned by the helper if available; the descriptors are
only a structural scaffold and do not establish a meaningful decomposition.
Reference shared work instead of creating duplicate children in another branch.
Record an available specification as a reference input, not a dependency on the
completion of the future activity it describes. Check blocking completion links
for cycles, including links across branches and parent integration requirements.

## Leaf record

Create one record per lowest-level piece:

```text
ID / parent / depth:
Title:
Status:

S — Specific result
  Required deliverable and scope:
  Available inputs and reference specifications:
  Output and handoff format:

M — Measurable acceptance
  Criterion:
  Verification method:
  Required evidence:
  [Repeat for each material criterion.]

A — Achievable
  Executor or proposed role:
  Available tools and resources:
  Blocking prerequisites and dependency IDs:
  Feasibility assumptions and unresolved limitations:

R — Relevant
  Contribution to the parent:
  Original requirements served:

T — Time-bound
  Start condition:
  Active effort estimate and confidence:
  Waiting time / elapsed-duration estimate:
  Supplied deadline or proposed completion window:
  Timing assumptions and dependencies:

Execution steps:
Verification results and evidence locations:
Actual output locations:
Blocker and resolution condition, if any:
Next action:
Material changes and affected dependents:
```

Keep leaf records concise. Use all five SMART labels in the same order on
every leaf, either on separate labeled lines or in five dedicated table columns.
Use the same format throughout the project record. Keep an unresolved field
visible, mark it Provisional, and state what will resolve it. Use `complete`
only for work with verified outputs.

### Example leaf · Verify an Android update preserves work

- **Specific** — Produce a device test record for the staged in-app upgrade.
  Hand off the recorded device, build versions, and results to the release owner.
- **Measurable** — Install the prior signed build, create an unfinished answer
  and representative scores, review dates, and settings, then accept the staged
  update. Pass when the candidate version is installed and every saved value
  matches the pre-update record. Capture the before-and-after values.
- **Achievable** — The QA owner needs a supported phone and both signed builds
  on the approved staging channel. Confirm device and build access before the run.
- **Relevant** — This satisfies the release parent's requirement to verify a
  real upgrade with retained working state.
- **Time-bound** — Start when both signed builds and the phone are available.
  Allow a proposed 1–2 active hours and complete the check before promotion.
  Track access waits separately.

If the same leaf also checks launch performance and its threshold is unknown,
add a Provisional criterion under Measurable. For example, have QA measure the
prior build on the agreed test phone and define the allowed launch-time
regression before evaluating the candidate.

## Parent integration record

Include every internal node and the root:

```text
ID / parent / depth:
Required outcome and acceptance criteria:
Children and expected contributions:
Additional blocking prerequisite IDs:
Available inputs and reference specifications:
Interface agreements or unresolved interface questions:
Integration steps:
Executor or proposed role:
Integration effort and scheduled window, including verification:
Acceptance checks and required evidence:
Actual checks, results, and evidence locations:
Integrated output location:
Status / blocker / next action:
```

Account for integration work in these records without changing the number of
children. Require child completion, satisfied prerequisites, completed integration,
and passing parent checks before assigning `complete` to a parent.

## Scheduling and progress

Track cross-branch dependencies, constrained resources, waiting periods, and the
next executable actions. Identify the dependency sequence controlling completion
when that improves scheduling. Distinguish work estimates from promised dates.

Use these statuses consistently:

| Status | Meaning |
|---|---|
| planned | Described; may still have identified prerequisites or provisional details |
| ready | Required prerequisites, resources, and acceptance criteria allow work to start |
| in_progress | Work has actually begun |
| blocked | An identified issue prevents the next needed action |
| awaiting_verification | Output exists; required checks or evidence are pending |
| complete | Required output and checks are finished; parents also passed integration |

Use counts by status to report progress without implying equal effort per leaf.
Do not convert “10 of 25 leaves complete” into a reliable percentage of total
effort unless effort estimates support that interpretation.

## Decisions, changes, and continuation

Record consequential decisions, evidence, estimate revisions, and scope changes.
When a change invalidates completed work, reopen affected records and mark stale
checks. Preserve valid work and map replaced or moved IDs to the new revision.

At a pause, record:

- Current revision, actual expansion, and execution status.
- Completed outputs and verification evidence.
- In-progress work, blockers, and the condition that resolves each blocker.
- Unexpanded or provisional plans and important outstanding assumptions.
- The next executable actions and dependencies to check first on resumption.

On resumption, check the record against the current artifacts. Do not assume an
external activity happened merely because it was scheduled or assigned.
