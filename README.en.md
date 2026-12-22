# PCB Craft

[简体中文](README.md)

![PCB Craft — From schematic to fabrication files](assets/pcb-craft-banner.svg)

PCB Craft is an Agent Skill for PCB design and review. It guides an assistant through component selection, schematic checks, placement, routing, silkscreen, DRC, and fabrication handoff. For a new whole-board layout it can generate four independent candidates, trial-route them under identical conditions, evaluate them together, and wait for your selection before formal routing.

## Install and use

Clone or download this repository. Copy the entire `skills/pcb-craft` folder to `.agents/skills/` in a Codex project or `.cursor/skills/` in a Cursor project. Invoke `$pcb-craft` in Codex or ask for the skill by name.

> Use pcb-craft to review my two-layer MCU board. Keep the connector pinout and mounting holes. Check the decoupling loops, reference designators, and measured clearance to solder mask openings. Report each finding with evidence.

You can also paste the [complete Chinese design prompt](skills/pcb-craft/references/full-pcb-prompt.md) into a text-only assistant.

## Included resources

- [Skill instructions](skills/pcb-craft/SKILL.md) for schematic, layout and fabrication review
- [Design rules](skills/pcb-craft/references/design-rules.md) with reference dimensions and process limits to verify
- [Rule figures](skills/pcb-craft/references/design-rule-figures.md) with watermark-free illustrations of the rule set
- [Advanced design guide](skills/pcb-craft/references/advanced-design.md) covering stackup, impedance, SI/PI, EMC and panelization
- [Task-specific prompts](skills/pcb-craft/references/task-prompts.md) and a [worked sensor-board example](skills/pcb-craft/examples/sensor-board.md)
- [Four-candidate workflow](skills/pcb-craft/references/multi-candidate-layout.md) with optional local evaluation and a [selection report example](skills/pcb-craft/examples/layout-candidates.md)
- [Project brief](skills/pcb-craft/examples/project-brief.md) and [release report](skills/pcb-craft/examples/release-report.md) templates

The baseline dimensions suit a starting review of a low-voltage two-layer MCU board. Confirm the applicable rule set against the actual stackup, electrical requirements, and manufacturer process. Record software checks, calculations, and measurements separately.

Run `python scripts/validate_skill.py` with Python 3.9 or newer to check skill metadata, local links, and SVG syntax.

[MIT License](LICENSE)
