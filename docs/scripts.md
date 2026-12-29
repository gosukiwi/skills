# Scripts

Scripts in `bin/` come in Bash and native PowerShell versions. Both only touch
the skills that come from this repo and leave everything else in the
destination alone.

## bin/install

Installs every entry in `skills/` (including `shared/`) into one or more agent
skills directories. With no destination option it asks where to install
(accepting comma- or space-separated choices for multiple targets, defaulting to
`~/.claude/skills`). `--claude`, `--agents` (`~/.agents/skills`),
`--antigravity` / `--agy` (`~/.gemini/antigravity-cli/skills`), `--both`
(`~/.claude/skills` and `~/.agents/skills`), `--all` (all three), and
`--dest DIR` set the destination directly (and can be combined), and `-y` skips
the prompt when there is no terminal. `--copy` copies instead of symlinking, and
`--update` runs `git pull --ff-only` first.

Claude Code discovers skills only one level deep and does not read
`~/.agents/skills`, and Antigravity CLI uses `~/.gemini/antigravity-cli/skills`,
so install into their respective directories — or use `--all` to cover Claude
Code, Antigravity CLI, and other agents in one run.

Safe to re-run. It refreshes what it installed, skips any name it didn't create,
and prunes links whose source has disappeared from the repo — nothing else in
the destination is touched. `--force` replaces whatever sits at a matching name;
use it once to migrate a destination that the old `rsync`-based install filled
with real copies.

Links point into the checkout, so `git pull` updates them. `--copy` snapshots
instead and records what it installed in `<dest>/.install-skills-manifest`, so a
re-run can refresh and prune those copies too.

Requires `ln` (or `cp` with `--copy`); `--update` additionally requires `git`.

### bin/install.ps1 (Windows)

`install.ps1` has the same destinations and safety behavior as `bin/install`,
but defaults to copying because Windows symbolic links require Administrator
or Developer Mode. Use `--link` to opt into symbolic links, or `--copy` to make
the default explicit. Copies are recorded in `.install-skills-manifest` so
re-runs refresh and prune only repo-owned entries. `--force` replaces foreign
entries, and `--update` runs `git pull --ff-only` first.

```powershell
& .\bin\install.ps1 --all
& .\bin\install.ps1 --dest "$HOME\.agents\skills"
& .\bin\install.ps1 --all --link
```

Requires Windows PowerShell 5.1+ or PowerShell 7+; `--update` also requires
Git. `install.cmd` launches it from Command Prompt without changing the
PowerShell execution policy.

## bin/update

For every skill that has a `source.json`, reads its `repo` URL, derives the
upstream skill directory from that blob path, lists every file in it via the
GitHub API, and fetches each one (`SKILL.md` plus any `references/`, `scripts/`,
etc.). Local copies are replaced only when content actually changed; files that
disappeared upstream are pruned. `source.json` itself is local metadata and is
never overwritten. Skills without a `source.json` are left untouched.

Updates run in batches of up to four skills, with one GitHub request at a time
per skill. The script prints each skill's results together in directory order.

After updating, run `bin/install` (or `bin/install.ps1` on Windows) to sync the changes.

Requires `curl` and `python3` (both preinstalled on macOS). The script checks
for them and exits with instructions if either is missing.

### bin/update.ps1 (Windows)

`update.ps1` provides the same `source.json` handling, recursive GitHub tree
listing, content comparison, and pruning as `bin/update`. It uses built-in
`Invoke-RestMethod` and `Invoke-WebRequest`, so Windows needs neither Python
nor curl. `GH_TOKEN` or `GITHUB_TOKEN` is used when present, which helps avoid
unauthenticated GitHub API rate limits.

```powershell
& .\bin\update.ps1
& .\bin\install.ps1 --all
```

Requires Windows PowerShell 5.1+ or PowerShell 7+. `update.cmd` launches it
from Command Prompt without changing the PowerShell execution policy.

## Model resolver

`skills/shared/scripts/resolve_model.py --host codex --tier large` resolves
`.agents/gosumode.toml` from the project root, falling back to the home config.
Invoke it with `python3` (3.11+); no third-party packages are required. It emits
JSON dispatch options and exits nonzero on malformed config.
Use `--project-root DIR` when not running from the project root.

The helper ships with `shared/` in both symlink and copy installations. Run its
unit tests with `make test`, or `python -m unittest discover -s tests/unit -v`
on Windows. The setup wizard and configuration examples live in
`skills/setup-gosumode/`.

The first config file wins whole, including empty files. Within it, a host tier
wins over a flat `[models]` tier. Missing tiers use Claude Code's
haiku/sonnet/opus ladder; other hosts inherit the session model.
