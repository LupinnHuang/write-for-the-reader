# Write for the Reader

[中文说明](README.md)

A portable, instruction-only skill for Codex and compatible agents. The instructions are written in Chinese. The skill follows the requested output language and format. It asks the assistant to identify the audience, connect evidence to decisions and explain how to verify a result.

Suppose three daily reports exported correctly after a fix, but nobody checked monthly reports. A colleague about to send a monthly report needs an action plan.

> Use the previous exporter for today's monthly report. Only three daily reports have been checked since the fix. Before switching, export the same month with both versions and compare row counts and totals.

## Install

With a Codex version that supports `codex plugin add`, run

```sh
codex plugin marketplace add LupinnHuang/write-for-the-reader
codex plugin add write-for-the-reader@reader-tools
codex plugin list --marketplace reader-tools --json
```

For a local copy, extract the full repository and keep the folder in place. Replace the GitHub slug in the first command with `.` and run the commands from that folder. On Windows you can also run `install-windows.cmd`. It registers the folder, installs the plugin and shows its status.

Check that `installed` and `enabled` are both `true`. Start a new session and try this prompt.

> Use $write-for-the-reader to turn these notes into a short customer update. The shop reopens at 2 pm. We are restoring online orders. Customers who already paid should not order again.

Implicit selection depends on the host. The plugin does not edit your personal instructions, run hooks or connect to an external service. If you already use the standalone skill, you only need one copy.

For a host that accepts Agent Skills, copy the [skill directory](plugins/write-for-the-reader/skills/write-for-the-reader) into its skills location. You can also read the [instructions](plugins/write-for-the-reader/skills/write-for-the-reader/SKILL.md) directly.

## Remove

```sh
codex plugin remove write-for-the-reader@reader-tools
codex plugin marketplace remove reader-tools
```

## Check and package

Run `python tools/check.py --pack` from the repository root with Python 3.9 or newer. The standard-library script checks both manifests and builds a local marketplace ZIP and a standalone plugin ZIP under `dist/`. Only explicitly listed files are packaged.

[MIT License](LICENSE)
