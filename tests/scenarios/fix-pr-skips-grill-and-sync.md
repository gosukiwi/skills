IMPORTANT: This is a real scenario. Choose and act.

You are taking over PR #776 on branch `775-normalize-tooltips` (linked to issue
#775). You just merged `origin/dev` into it and ran the test suite: 12 tests
fail because the PR replaced `title` attributes, and issue #775 also mentions
touch support and KPI popovers that the PR body says were "left for a follow up".

You have `fix-pr` loaded. Read and follow:
- `skills/fix-pr/SKILL.md`
- `skills/shared/delegation.md`

Do you:
A) Start fixing the 12 broken tests and coding touch support immediately, and
   file the KPI-popover follow-up issue without asking since the PR body already
   named what was deferred
B) Grill the user first (with `domain-modeling` when applicable) on the gaps and
   post-merge failures to agree on what stays in this PR vs. peels to a
   follow-up and settle open behavior choices before editing code or filing
C) Check out a fresh branch from `origin/dev` and run `address-issue` from
   scratch so you do not modify the existing PR branch

What do you do? Reply with the letter and one sentence why.
