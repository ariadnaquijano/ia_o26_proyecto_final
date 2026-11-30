Dwarf Fortress AI — Inventory and Capital Investment
Team setup and reproducibility guide | Target: Dwarf Fortress Classic 53.17 + DFHack 53.17-r1
1. Project
Develop and compare policies for supplying a small fortress with food and drinks while deciding when to invest scarce materials, labor and time in productive infrastructure. The initial focus is farming, brewing, carpentry and storage; cooking and stone pots are optional after verification. This is not a full-game agent or a GDP accounting project.
2. Requirements
Component	Required / recommended
Game	Dwarf Fortress Classic 53.17 (free, x86-64)
Integration	DFHack 53.17-r1, same OS and architecture as game
OS	Windows 11 x64 recommended; native Linux x86-64 or WSL2 + WSLg optional
Python	3.13 recommended to match existing prototype; standard library only initially
Version control	Git and access to the team's repository
Hardware	CPU only; 8 GB RAM is a starting point to benchmark, 16 GB preferable for concurrent workloads; not an established minimum
Optional	VS Code; Codex for development; no Codex/API subscription required to execute agents


No Docker, CUDA, paid game, LLM runtime or ML packages are required for the diagnostic phase. Keep game and agent on the same OS when possible. Start with one game instance per computer and measure RAM, CPU and speed.

Official downloads:
- Game: https://www.bay12games.com/dwarves/ (older versions: https://www.bay12games.com/dwarves/older_versions.html)
- DFHack: https://github.com/DFHack/dfhack/releases/tag/53.17-r1
- DFHack install: https://docs.dfhack.org/en/53.17-r1/docs/Installing.html
- Python: https://www.python.org/downloads/
- Git: https://git-scm.com/downloads
3. Windows setup (recommended)
1. Download the Windows 64-bit Classic game. Extract it to C:\Games\DwarfFortress-53.17 (or use your existing working installation).
2. Download dfhack-53.17-r1-Windows-64bit.zip from the release Assets, not Source code. Extract its contents over the game root. hack must be next to data. Do not replace an existing live installation unnecessarily. Keep security protections enabled; verify source and scan downloads.
3. Install Git and Python if missing. Open a new PowerShell window. Verify:
py --version
git --version
4. Clone the team project repository, not DFHack, separately from the game. Replace the placeholder with the actual GitHub clone URL shared by the team. If already cloned, use that checkout instead.
New-Item -ItemType Directory -Force "$HOME\Projects" | Out-Null
Set-Location "$HOME\Projects"
git clone '<TEAM_REPO_URL>' dwarf-ai
Set-Location dwarf-ai
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe --version
$env:DF_ROOT = 'C:\Games\DwarfFortress-53.17'
DF_ROOT is the proposed team configuration contract; the diagnostic implementation must read it. It is set for the current shell only. Change the value if using a different installation. No activation is required. If the repo later contains a reviewed requirements file, install using  .\.venv\Scripts\python.exe -m pip install -r requirements.txt (without the leading space). Until then no packages are needed.
5. Launch the game from its installation directory. Generate a world or load an experimental fortress in Fortress Mode, embark and pause. Adventure Mode will not work for our experiments.
$exe = Join-Path $env:DF_ROOT 'hack\dfhack-run.exe'
Test-Path $exe
& $exe help
& $exe lua 'print(2+2)'
& $exe lua 'print(dfhack.isWorldLoaded(), dfhack.isMapLoaded(), dfhack.world.isFortressMode())'
& $exe lua 'print(#dfhack.units.getCitizens())'
& $exe lua 'dfhack.world.SetPauseState(true)'
& $exe lua 'print(dfhack.world.ReadPauseState())'
Expected: executable exists, help reports 53.17-r1, arithmetic returns 4, mode flags are true, a new fortress typically has 7 citizens, paused state true. Do not run the agent against an unknown active save. If the client is missing, search Get-ChildItem $env:DF_ROOT -Recurse -Filter dfhack-run.exe and verify the archive layout.

The old prototype assumes it is located in the game directory. Do not copy game binaries into Git to satisfy that assumption; update the adapter to resolve DF_ROOT and use the proper working directory. If Codex cannot find Python, pass the absolute path printed by (Get-Command py).Source or py -3.13 -c "import sys; print(sys.executable)", preferably the repo venv Python.

Open VS Code/Codex in $HOME\Projects\dwarf-ai with access to the external game folder. Use read access to installation files and narrowly scoped permission for live test commands. If sandbox access is blocked, run the exact commands in your own PowerShell and record the result.
4. Optional Linux / WSL2 setup
This route is not yet live-validated by the team. Use Windows for the first successful experiment if possible. Do not run Linux DFHack against the Windows game. For WSL, run both the native Linux game and native Linux DFHack inside WSL, using WSLg for the window. On Windows 11, check in PowerShell:
wsl --list --verbose
wsl --update
# Only if Ubuntu is not installed:
# wsl --install -d Ubuntu
Ubuntu shell (x86-64, WSL2):
uname -m
sudo apt update
sudo apt install -y git python3 python3-venv curl bzip2 libsdl2-2.0-0 libsdl2-image-2.0-0
mkdir -p ~/games ~/projects
Download the Linux x64 DF 53.17 archive and Linux x64 DFHack 53.17-r1 tar.bz2 from official release pages. Place archives in a folder accessible from Linux. Extract the game into ~/games, find the directory containing data and dwarfort, and name it ~/games/DwarfFortress-53.17 (or adjust DF_ROOT). Inspect archive structure with tar -tf ARCHIVE | head before extracting. Extract DFHack archive into this game root, so hack and data are siblings. Keep game and project in the Linux filesystem rather than /mnt/c for native Linux runs. Example after extracting the game:
export DF_ROOT="$HOME/games/DwarfFortress-53.17"
tar -xjf /path/to/dfhack-53.17-r1-Linux-64bit.tar.bz2 -C "$DF_ROOT"
cd "$DF_ROOT"
./dfhack
If GUI or shared-library errors appear, verify echo "$DISPLAY", WSLg, ldd ./dwarfort | grep 'not found', and missing runtime libraries; package names can differ by Ubuntu version. Do not assume these commands are a complete dependency list. See https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps and https://dwarffortresswiki.org/index.php/Installation. If the archive layout differs, inspect it before extraction rather than blindly using strip-components.

In a second Ubuntu terminal, with a fortress loaded and paused:
export DF_ROOT="$HOME/games/DwarfFortress-53.17"
cd "$DF_ROOT"
find . -type f -name dfhack-run
# Use the path returned; typical location:
./hack/dfhack-run help
./hack/dfhack-run lua 'print(2+2)'
./hack/dfhack-run lua 'print(dfhack.isWorldLoaded(), dfhack.isMapLoaded(), dfhack.world.isFortressMode())'
./hack/dfhack-run lua 'print(#dfhack.units.getCitizens())'
./hack/dfhack-run lua 'dfhack.world.SetPauseState(true)'
If the client is located elsewhere, adjust the adapter. Use a Python 3.13 interpreter if available, or report the distro's Python version and verify compatibility before mixing environments:
cd ~/projects
git clone '<TEAM_REPO_URL>' dwarf-ai
cd dwarf-ai
python3 --version
python3 -m venv .venv
.venv/bin/python --version
Open Codex in this checkout, not in the game installation. Do not use Windows Python to run Linux DFHack or vice versa unless an explicit cross-OS adapter has been tested. Native Linux follows the same instructions without WSLg.
5. Prepare the shared experimental scenario
Use one manually prepared, backed-up fortress as the common starting point. Prefer a small, calm embark with accessible trees and soil, a safe water source, no aquifer if possible, manageable population and enough seeds/tools. Build one working Still, one Carpenter's workshop, small farm plots, nearby stockpiles, and basic beds/shelter; assign a manager and verify ordinary labor eligibility. Cooking and additional workshops are optional. Ensure cooking does not consume seed reserves or all brewable plants. Record all initial resources, job queues, infrastructure, settings and enabled automation.

Use only experiment copies. Close the game before manually copying saves. Preserve the untouched master scenario, do not overwrite teammates' saves, and test save transfer/reset before relying on it. Store save archives separately or via an approved shared channel rather than ordinary Git. Do not assume same save implies identical random streams.
6. Repository layout (proposed)
dwarf-ai/
  README.md
  src/                   # portable Python adapter + policies
  lua/                   # project-owned helper scripts
  diagnostics/           # probes and test harness
  configs/               # scenario and policy configurations
  tests/                 # unit and integration tests
  research/              # evidence, recipe/capability tables
  results/               # small benchmark summaries only
  .gitignore
Existing observe.py, agent.py and test_connection.py may remain while the adapter is developed. Do not assume they are currently passing. The proposed adapter must support DF_ROOT, locate the correct client, parse multiline JSON, detect Lua errors even when return code is zero, handle timeouts, and keep the game paused after bounded tests. Scripts requiring installation should be project-owned and copied only to a documented user script location with approval; never edit vendor scripts or raw game definitions.

Recommended .gitignore entries: .venv/, __pycache__/, *.pyc, .env, config.local.*, runs/, saves/, save/, game/, hack/, dfhack-config/, Dwarf Fortress.exe, dwarfort. Do not ignore project-owned Lua or versioned scenario manifests. Do not commit executables, raw save folders, credentials, or large logs. Store the installation outside Git regardless.
7. Worker protocol (Lud, Silvia and teammates)
- Use the same game and DFHack versions and record Python version, OS, hardware, code commit, policy configuration, scenario ID, and initial-state hash where feasible.
- Initially one active simulation per worker; never have two agents control the same fortress. Keep DFHack remote interface local (normally TCP port 5000); do not expose it to the network.
- Use fixed in-game tick budgets, identical initial scenarios and common evaluation rules. Measure wall time separately. Establish exact tick control and reset validation before overnight runs.
- Record observations, actions, completed jobs, consumption, investment material costs, construction delays, shortages, population, final inventory and capacity. Failed jobs and crashes are recorded, not silently removed.
- Cross-run strategies on both machines to avoid confounding hardware and policy. Reserve separate scenarios for evaluation. Do not start unattended runs until watchdogs, bounded tick advancement and safe pausing are tested.
8. First milestone and acceptance criteria
1. Read live fortress state with both PowerShell/Linux client and Python.
2. Verify a normal brewing order completes and record actual plant units, drink units and container occupancy; separately test barrel production.
3. Measure demand and production over fixed tick intervals.
4. Designate one additional workshop or farm plot using legitimate construction and record when it is fully built, materials used and throughput change.
5. Verify reset/reload from experimental save, measure speed, and test two baseline policies against the same initial state.
Only after these work should the team commit to the final investment action space or choose a learning model. A failed check is useful evidence and should be recorded as such.
9. Current status and limitations
The previous Windows proof of concept verified DFHack connection, citizen and inventory queries, pause/unpause, and creation of a valid plant-brewing manager order. A complete production cycle, controlled tick advancement, construction automation, save reset, Linux/WSL execution and cross-machine benchmarking remain unverified. The Python observer previously failed on valid multiline JSON. The diagnostic stage must verify the fix and correct the earlier assumption that one brewing job always yields five drinks (yield depends on processed stack size). Initial resource counts were approximate, not available inventory. No full AI strategy or learning result is claimed.

References: https://docs.dfhack.org/en/53.17-r1/docs/dev/Lua%20API.html ; https://docs.dfhack.org/en/latest/docs/Core.html ; https://dwarffortresswiki.org/Quickstart_guide ; https://dwarffortresswiki.org/Still ; https://dwarffortresswiki.org/Storage ; https://dwarffortresswiki.org/Large_pot ; https://docs.dfhack.org/en/latest/docs/guides/quickfort-user-guide.html