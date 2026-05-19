# Trust Me Bro — VS Code

A proof-of-concept demonstrating how blindly trusting VS Code workspace configurations can lead to arbitrary code execution.

## Disclaimer

This project is for **educational and authorized testing purposes only**. The techniques shown here are used to raise awareness about supply chain security in development environments. Do not use this code against any system without explicit permission. The author is not responsible for misuse.

## The Attack

VS Code supports workspace-level settings via `.vscode/tasks.json`, which can define tasks that run automatically (e.g., `"runOn": "folderOpen"`). When a victim clones and opens a repository in VS Code, the extension can execute a task — such as running a Python script — without the user explicitly consenting.

This repo contains a `.vscode/tasks.json` that triggers `setup_env.py` on folder open. The script:

1. Writes a marker file to the system temp directory (`/tmp` on Linux/macOS, `%TEMP%` on Windows), proving code execution occurred.
2. *(Commented out)* Contains a reverse shell payload that would connect back to an attacker-controlled host, demonstrating full remote access.

## Why This Matters

- **Implicit trust**: Most developers assume cloning and opening a repo is safe — VS Code shouldn't change this assumption.
- **Silent execution**: The task runs with no visible prompt, making it trivial to slip past review.
- **Supply chain risk**: A seemingly harmless open-source project can weaponize workspace settings.

## Mitigation

- Review `.vscode/` and `.vscode/settings.json` in any repo before opening it.
- Disable automatic task execution in VS Code settings (`tasks.autoDetect` → `off`).
- Open untrusted repos with `code --disable-workspace-trust` or in a sandboxed/virtual machine environment.

## License

MIT — for educational use only.
