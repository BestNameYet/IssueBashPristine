# Utterance Space Reference

This reference lists the 60 non-embodied utterances across the 6 orthogonal trigger categories, each paired with its category label and why it maps to terminal, shell, or CLI execution.

## Utterance Array

```json
{
  "Environment & Runtime Inspection": [
    "Check available memory and free RAM inside the WSL2 container.",
    "Verify the installed Node and npm versions on the Windows path.",
    "Inspect git status and recent commits over an SSH session.",
    "Query the SQLite activity log for recent request and response rows.",
    "Check the active shell path and current working directory.",
    "List open pull requests and recent commit history on the service repo.",
    "Check recent email threads for retirement plan or HR documents.",
    "Verify which Python runtime and package versions are active in the environment.",
    "Inspect active background listeners and bound ports on the local host.",
    "Check disk space usage and remaining capacity on the primary drive."
  ],
  "Service & Network Lifecycle Control": [
    "Deploy the RustDesk signal, relay, and HTTP server stack on Ubuntu WSL2.",
    "Route tunnel traffic through vpc-tunnel.internal on port 8765 instead of the public subdomain.",
    "Restart the local FastMCP server process after a configuration change.",
    "Bring up the cloudflared tunnel using the updated private VPC ingress rule.",
    "Stop the stale background worker daemon and verify the port is released.",
    "Configure runtime environment variables for OAuth credentials before starting the service.",
    "Switch the reverse proxy target to point at the local host port.",
    "Reload the tunnel configuration without dropping active VPC service bindings.",
    "Start the HTTP file server on WSL2 and confirm health check responses.",
    "Bind the local service strictly to loopback and verify external reachability."
  ],
  "Codebase & Tooling Refactoring": [
    "Refactor the standalone worker to expose a single consolidated bash execution tool.",
    "Set up facial embedding matching in GitHub Actions using onnxruntime and numpy.",
    "Build a DOM MutationObserver bridge with prime-framed envelopes for the web interface.",
    "Generate raw RGB and PPM image byte streams in Python using Pillow.",
    "Write a Bash command chain rooted in the repository directory using logical AND operators.",
    "Write a PowerShell command chain using semicolons to check service paths and status.",
    "Update the issue-comment validation script to enforce JSON payload checks.",
    "Modify the workflow YAML to map secrets into step environment variables.",
    "Extract command receipt parsing into a standalone helper module.",
    "Add deterministic schema validation to the state transition handler."
  ],
  "Workspace & Governance Artifact Authoring": [
    "Create a new workspace in local-machine for the Windows-native server with context artifacts enabled.",
    "Assemble ENGINEERING_STANDARDS.md from the Python style guide, code review guide, and error codes.",
    "Create a timestamped scratchpad under scratchpads using the JSON header template.",
    "Update HANDOFF.md and the decision log with recent architecture choices and revisit triggers.",
    "Author a new skill directory with valid frontmatter and trigger rules.",
    "Define issue-stack bot projection rules for semantic tag presentations.",
    "Refine AGENTS.md with deterministic command and receipt handling rules.",
    "Draft a scoped specification document with explicit verification tasks.",
    "Record a rejected architecture option and its revisit trigger in the decision log.",
    "Update the repository README with current setup and execution rules."
  ],
  "Data, Spreadsheet & External App Automation": [
    "Build a daily Google Drive inventory dashboard script with Google Apps Script.",
    "Set up a cell-pointer state machine in Google Sheets using JSON return schemas.",
    "Run lightweight quantized models on the Windows host and route heavy coding to external APIs.",
    "Make a 40-song playlist mixing R&B, pop, and country tracks and export it to CSV.",
    "Schedule an automated script to log API call metrics into a local database.",
    "Configure model routing to send fast tasks to external inference endpoints.",
    "Sync exported track metadata into a structured spreadsheet tab.",
    "Automate daily summary exports from Drive folders into a tracking sheet.",
    "Route high-context reasoning requests to external APIs while keeping small models local.",
    "Normalize exported playlist rows and output a clean CSV file."
  ],
  "Simulation, Rendering & Literature Retrieval": [
    "Design a 3D container-and-port geometry specification in JSON and render it with numpy and matplotlib.",
    "Generate conceptual illustrations of historical battles and risk arguments.",
    "Find fluid dynamics research papers on Academia.edu and save a reading list.",
    "Plot container clearance and port alignment across parameter variations.",
    "Build a 2D physics simulation to test collision and damping parameters.",
    "Compile reference notes on boundary-layer flow from saved papers.",
    "Render cross-sectional views of a multi-port enclosure from coordinate arrays.",
    "Create visual diagrams comparing tail-risk distributions and payoff curves.",
    "Gather benchmark papers on quantized model inference and summarize key findings.",
    "Generate a phase-space plot from state machine transition logs."
  ]
}
```

## Utterance Mapping Table

| Utterance | Category | CLI / Shell / Terminal Mapping Reasoning |
|---|---|---|
| Check available memory and free RAM inside the WSL2 container. | Environment & Runtime Inspection | Queries container memory metrics via shell commands (`free -h` or `/proc/meminfo`) to read current runtime state. |
| Verify the installed Node and npm versions on the Windows path. | Environment & Runtime Inspection | Invokes `node -v`, `npm -v`, and `where` / `Get-Command` in a shell to inspect executable paths and versions. |
| Inspect git status and recent commits over an SSH session. | Environment & Runtime Inspection | Runs `git status` and `git log` over SSH in a terminal session to read repository working state and history. |
| Query the SQLite activity log for recent request and response rows. | Environment & Runtime Inspection | Executes a read-only SQL query against the SQLite database file via a CLI client or Python script. |
| Check the active shell path and current working directory. | Environment & Runtime Inspection | Reads `$SHELL` and runs `pwd` in a shell session to inspect execution context and path state. |
| List open pull requests and recent commit history on the service repo. | Environment & Runtime Inspection | Uses `gh pr list` and `git log` from the CLI to inspect pull request and commit state without mutating files. |
| Check recent email threads for retirement plan or HR documents. | Environment & Runtime Inspection | Runs a scripted lookup or query tool from the command line to filter and inspect matching message records. |
| Verify which Python runtime and package versions are active in the environment. | Environment & Runtime Inspection | Executes `python --version` and package inspection commands in the active environment shell. |
| Inspect active background listeners and bound ports on the local host. | Environment & Runtime Inspection | Queries socket and process listeners (`ss`, `netstat`, or `Get-NetTCPConnection`) via shell commands. |
| Check disk space usage and remaining capacity on the primary drive. | Environment & Runtime Inspection | Runs `df -h` or `Get-PSDrive` from a shell to check filesystem capacity and free space. |
| Deploy the RustDesk signal, relay, and HTTP server stack on Ubuntu WSL2. | Service & Network Lifecycle Control | Starts and configures `hbbs`, `hbbr`, and `gohttpserver` processes in a WSL2 shell and verifies service health. |
| Route tunnel traffic through vpc-tunnel.internal on port 8765 instead of the public subdomain. | Service & Network Lifecycle Control | Updates tunnel ingress configuration and restarts or reloads the tunnel daemon from the command line. |
| Restart the local FastMCP server process after a configuration change. | Service & Network Lifecycle Control | Stops and relaunches the local server process via shell/process commands to apply updated settings. |
| Bring up the cloudflared tunnel using the updated private VPC ingress rule. | Service & Network Lifecycle Control | Runs `cloudflared` with the updated configuration file and monitors startup logs in a terminal. |
| Stop the stale background worker daemon and verify the port is released. | Service & Network Lifecycle Control | Terminates the stale process and re-checks port bindings via shell commands to confirm clean shutdown. |
| Configure runtime environment variables for OAuth credentials before starting the service. | Service & Network Lifecycle Control | Sets environment variables in the runtime environment prior to launching the service process via CLI. |
| Switch the reverse proxy target to point at the local host port. | Service & Network Lifecycle Control | Edits proxy configuration files and reloads the proxy service through CLI commands. |
| Reload the tunnel configuration without dropping active VPC service bindings. | Service & Network Lifecycle Control | Triggers a configuration reload or controlled restart of the tunnel process from the shell. |
| Start the HTTP file server on WSL2 and confirm health check responses. | Service & Network Lifecycle Control | Launches the HTTP server in WSL2 and probes its endpoint via CLI tools such as `curl`. |
| Bind the local service strictly to loopback and verify external reachability. | Service & Network Lifecycle Control | Sets the listen address to `127.0.0.1` and tests local vs. external reachability from the shell. |
| Refactor the standalone worker to expose a single consolidated bash execution tool. | Codebase & Tooling Refactoring | Edits worker source files in the repository workspace and runs tests or linters via CLI commands. |
| Set up facial embedding matching in GitHub Actions using onnxruntime and numpy. | Codebase & Tooling Refactoring | Writes workflow YAML and Python matching scripts in the repo and commits changes via `git` CLI. |
| Build a DOM MutationObserver bridge with prime-framed envelopes for the web interface. | Codebase & Tooling Refactoring | Creates and updates client bridge scripts and test harnesses in the codebase from a shell environment. |
| Generate raw RGB and PPM image byte streams in Python using Pillow. | Codebase & Tooling Refactoring | Writes and runs a Python script using `PIL` (`Pillow`) from the terminal to emit raw RGB and PPM byte streams. |
| Write a Bash command chain rooted in the repository directory using logical AND operators. | Codebase & Tooling Refactoring | Constructs and runs a `cd <repo> && ...` command chain in Bash so each step executes only on success. |
| Write a PowerShell command chain using semicolons to check service paths and status. | Codebase & Tooling Refactoring | Builds and executes a semicolon-chained PowerShell command sequence to inspect paths and service states. |
| Update the issue-comment validation script to enforce JSON payload checks. | Codebase & Tooling Refactoring | Modifies the validation script in the repository and runs unit or integration checks via CLI. |
| Modify the workflow YAML to map secrets into step environment variables. | Codebase & Tooling Refactoring | Updates `.github/workflows` YAML files and validates syntax/structure from the command line. |
| Extract command receipt parsing into a standalone helper module. | Codebase & Tooling Refactoring | Refactors receipt parsing logic into a dedicated module and runs test suites through CLI commands. |
| Add deterministic schema validation to the state transition handler. | Codebase & Tooling Refactoring | Updates state transition code to validate input/output schemas and runs verification commands in the shell. |
| Create a new workspace in local-machine for the Windows-native server with context artifacts enabled. | Workspace & Governance Artifact Authoring | Creates workspace directories and initial context artifact files in the `local-machine` repo via shell commands. |
| Assemble ENGINEERING_STANDARDS.md from the Python style guide, code review guide, and error codes. | Workspace & Governance Artifact Authoring | Combines source standard texts into `ENGINEERING_STANDARDS.md` using scripted file assembly and `git` commands. |
| Create a timestamped scratchpad under scratchpads using the JSON header template. | Workspace & Governance Artifact Authoring | Generates a date-time stamped scratchpad file with the standardized JSON header under `scratchpads/` via shell. |
| Update HANDOFF.md and the decision log with recent architecture choices and revisit triggers. | Workspace & Governance Artifact Authoring | Edits `HANDOFF.md` and the decision log files in the repository workspace via CLI/script tools. |
| Author a new skill directory with valid frontmatter and trigger rules. | Workspace & Governance Artifact Authoring | Creates the skill folder and `SKILL.md` file with required YAML frontmatter and structure using shell commands. |
| Define issue-stack bot projection rules for semantic tag presentations. | Workspace & Governance Artifact Authoring | Writes projection rule documentation and configuration files in the target repository via CLI. |
| Refine AGENTS.md with deterministic command and receipt handling rules. | Workspace & Governance Artifact Authoring | Updates `AGENTS.md` in the repository with deterministic command/receipt specifications via shell/git tools. |
| Draft a scoped specification document with explicit verification tasks. | Workspace & Governance Artifact Authoring | Creates and formats the specification markdown artifact in the workspace using command-line file tools. |
| Record a rejected architecture option and its revisit trigger in the decision log. | Workspace & Governance Artifact Authoring | Appends the rejected option entry and revisit condition to the decision log file via shell/git tools. |
| Update the repository README with current setup and execution rules. | Workspace & Governance Artifact Authoring | Updates `README.md` in the repository to reflect current setup and execution rules via CLI/git commands. |
| Build a daily Google Drive inventory dashboard script with Google Apps Script. | Data, Spreadsheet & External App Automation | Authors and pushes/manages the Apps Script source files and automation config from a local workspace via CLI. |
| Set up a cell-pointer state machine in Google Sheets using JSON return schemas. | Data, Spreadsheet & External App Automation | Writes and deploys the spreadsheet script logic and JSON schema handlers using workspace scripts and CLI tools. |
| Run lightweight quantized models on the Windows host and route heavy coding to external APIs. | Data, Spreadsheet & External App Automation | Configures runtime routing scripts and environment settings from CLI/PowerShell to split local vs. API inference. |
| Make a 40-song playlist mixing R&B, pop, and country tracks and export it to CSV. | Data, Spreadsheet & External App Automation | Runs a script or CLI pipeline to assemble the 40-track list and write the resulting CSV file to disk. |
| Schedule an automated script to log API call metrics into a local database. | Data, Spreadsheet & External App Automation | Creates the metric-logging script and schedules recurring execution via OS/shell task tooling. |
| Configure model routing to send fast tasks to external inference endpoints. | Data, Spreadsheet & External App Automation | Updates routing configuration and test scripts from the shell to direct fast workloads to external APIs. |
| Sync exported track metadata into a structured spreadsheet tab. | Data, Spreadsheet & External App Automation | Runs a script or CLI pipeline that transforms exported track data into structured tab rows. |
| Automate daily summary exports from Drive folders into a tracking sheet. | Data, Spreadsheet & External App Automation | Configures automated summary export scripts and scheduled triggers from the command line. |
| Route high-context reasoning requests to external APIs while keeping small models local. | Data, Spreadsheet & External App Automation | Updates router configuration and verifies endpoint dispatch behavior using CLI commands/scripts. |
| Normalize exported playlist rows and output a clean CSV file. | Data, Spreadsheet & External App Automation | Runs a text/data-processing script in the shell to clean fields and emit a normalized CSV output. |
| Design a 3D container-and-port geometry specification in JSON and render it with numpy and matplotlib. | Simulation, Rendering & Literature Retrieval | Writes the geometry JSON and runs a Python `numpy`/`matplotlib` script from the shell to generate renders. |
| Generate conceptual illustrations of historical battles and risk arguments. | Simulation, Rendering & Literature Retrieval | Invokes generation scripts or CLI workflows to produce and save conceptual visual assets to disk. |
| Find fluid dynamics research papers on Academia.edu and save a reading list. | Simulation, Rendering & Literature Retrieval | Runs search/retrieval commands or scripts from the shell to collect paper metadata and save a reading list. |
| Plot container clearance and port alignment across parameter variations. | Simulation, Rendering & Literature Retrieval | Executes a Python plotting script via CLI to sweep parameters and write clearance/alignment figures. |
| Build a 2D physics simulation to test collision and damping parameters. | Simulation, Rendering & Literature Retrieval | Runs a simulation script from the terminal to compute trajectories/collisions and output results. |
| Compile reference notes on boundary-layer flow from saved papers. | Simulation, Rendering & Literature Retrieval | Processes saved paper text/notes via CLI/script tools to compile structured boundary-layer reference notes. |
| Render cross-sectional views of a multi-port enclosure from coordinate arrays. | Simulation, Rendering & Literature Retrieval | Runs a numerical rendering script from the shell to produce cross-section plots from coordinate arrays. |
| Create visual diagrams comparing tail-risk distributions and payoff curves. | Simulation, Rendering & Literature Retrieval | Generates distribution and payoff curve diagrams via a scripted plotting pipeline from the command line. |
| Gather benchmark papers on quantized model inference and summarize key findings. | Simulation, Rendering & Literature Retrieval | Runs retrieval and text-processing scripts from the CLI to gather citations and compile findings. |
| Generate a phase-space plot from state machine transition logs. | Simulation, Rendering & Literature Retrieval | Parses transition log files and runs a plotting script from the shell to render phase-space trajectories. |
