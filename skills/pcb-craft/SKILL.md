---
name: pcb-craft
description: Guides PCB design and review from schematic through fabrication handoff, including four-candidate layout, trial routing, unified evaluation, and user selection. Use for PCB layout, routing, stackup, impedance, SI/PI, EMC, silkscreen, panelization, DFM/DFA, DRC, BOM, Gerber, 嘉立创 EDA, or EasyEDA projects.
disable-model-invocation: true
---

# PCB Craft

## Operating rule

Treat the PCB as an electrical, mechanical, manufacturing, and maintenance artifact. Work in this order:

1. Read the project brief, source files, board constraints, component data, and manufacturing capability.
2. List assumptions, unknowns, fixed constraints, and any question that blocks safe progress.
3. Protect the existing design. Create a version or backup before edits.
4. Validate symbols, footprints, pin numbers, supplier part numbers, ratings, polarity, and connector orientation.
5. Draw or review the schematic by functional blocks. Confirm the netlist before placement.
6. Lock the board outline, slots, mounting holes, connector faces, height limits, and keepouts.
7. Place connectors and controls first, then the MCU and critical circuits, then power, decoupling, crystal, and general passives. For a new whole-board layout or a major rearrangement, run the four-candidate workflow in [multi-candidate-layout.md](references/multi-candidate-layout.md) and let the user choose before formal routing.
8. Route critical paths first. Preserve return paths and use deliberate trace widths, vias, and layer changes.
9. Add copper pours, stitching vias, silkscreen, polarity marks, pin labels, test points, and assembly notes.
10. Run schematic checks, PCB DRC, unrouted-net checks, manufacturing checks, and export checks.
11. Re-open or re-read the saved result. Report evidence, unresolved risks, and artifacts.

Review the design brief before schematic work, and review placement before production routing. At each checkpoint report the decision, evidence, open risks and the next step. Pause for unresolved electrical, mechanical or manufacturing constraints that affect the decision. For review-only work, record findings without changing the source. When an EDA integration is unavailable, provide the design or review in text and mark the operations that still require the editor.

Do not claim that software checks prove hardware behavior. Separate rule-template limits, design targets, calculated values, and measured results.

When two goals conflict, resolve them in this order: **electrical correctness > circuit performance > placement rationality > routing efficiency > neatness**. A gain at a lower level never excuses a defect at a higher level.

## Inputs to request or extract

Use the project files first. Ask only for missing information that affects safety, compatibility, geometry, or production.

- Board function and interfaces
- Supply inputs, rails, maximum continuous and peak current, and simultaneous loads
- MCU, clock, critical ICs, connector part numbers, and preferred supplier constraints
- Board outline, thickness, layers, copper weight, mounting holes, height limits, and connector direction
- Target manufacturer capability and assembly method
- Product environment, applicable standards, panelization and depaneling method, prototype quantity and cost constraints
- Differential interfaces, impedance requirements, sensitive analog paths, high-current paths, and thermal limits
- Existing schematic, netlist, footprint library, mechanical drawing, firmware pin map, and reference design

For an EasyEDA or JLCEDA project, inspect the installed client and current session before writing. Use the local client's help and API documentation as the authority. Confirm the target project and board identifiers before every write batch. Preserve user-owned sessions and unrelated boards.

## Component and schematic checks

- Prefer parts that can be searched by an official LCSC/JLCPCB number and linked to the official library.
- Read the datasheet symbol pinout, package drawing, recommended land pattern, polarity, thermal pad, exposed pad, and mechanical keepout.
- Prefer 0805 for ordinary resistors, capacitors, LEDs, and small fuses when their ratings and assembly method allow it. Keep ICs, crystals, switches, connectors, headers, and power packages in their real packages.
- Check resistor power, capacitor voltage and bias derating, LED current, fuse hold and trip current, regulator dropout, reverse current, startup behavior, and connector contact ratings.
- Build a power tree and a worst-case load table. Check protection, backfeed, sequencing, reset, boot straps, clock, logic levels, pull-ups, addresses, alternate functions, and unused pins.
- Group the schematic by function. Keep input on the left, processing in the center, output on the right, power above, and ground below.
- Use real net labels for cross-page signals. Wire endpoints must land exactly on pins. Crossings must not create unintended junctions.
- Check unique designators, hidden pins, no-connect markers, connector order, active-low labels, and repeated net names.
- Record critical net names, power-domain boundaries and any intentional connection between distinct circuit grounds, chassis ground and protective earth. Add accessible test points or current-measurement links where required.

## Stackup and critical nets

- For each signal layer, record the reference plane and applicable stackup dimensions, copper and dielectric properties from the fabricator. Confirm impedance, tolerance, topology, skew budget and via limitations before routing controlled links.
- Reserve routing and copper for the power distribution network (PDN) during placement. Review worst-case voltage drop and thermal bottlenecks, switching current loops and decoupling. Use Kelvin sensing where the selected circuit calls for it.
- For fast interfaces, RF, isolation, fine pitch or assembled panels, use the [advanced design guide](references/advanced-design.md) before fixing layout rules.

## Multi-candidate layout with trial routing

Use this flow for a new whole-board placement or a major rearrangement. A confirmed placement goes directly to formal routing; a local repair touches only the authorized region and checks its neighbors; a read-only review does not edit the project.

1. **Freeze the baseline.** Back up the project and record file fingerprints, PCB ID, components, pin nets, outline, stackup, rules, keepouts and fixed parts. Fixed parts keep position, rotation, side and lock state. Verify the schematic-to-PCB netlist and record pre-existing conflicts before changing anything.
2. **Build four independent candidates A/B/C/D** from the same baseline. Keep fixed copper and protected routes; clear other old routing and temporary copper in each copy. A: critical-link first. B: channel and fanout first. C: power and return first. D: space and assembly first. All must satisfy electrical and mechanical constraints. Deduplicate by functional-block arrangement, key-part orientation or side, and main channel topology. Moving a few passives, changing route order, or random scattering is not a new layout. If fewer than four valid candidates exist, report the count, blockers and what could be relaxed; do not unlock constraints yourself.
3. **Place and trial-route block by block.** Check the real top and bottom views and local crops after each change: bodies, pads, silkscreen, mating and board edge. In a copy, trial-route a module's internal nets and cross-block entrances, starting with bare pads, then adding vias and neighbors. Move or rotate the blocking part, or remove and reorder earlier nets; clear trial copper and retry.
4. **Trial-route whole boards.** Start each candidate from its clean unrouted copy with the same rules, router, resource budget and second-pass opportunity. By default run three start orders per candidate, each with one additional pass; include any comparable baseline. Record every round, keep the best real copy and the per-round average. Never splice the best metrics from different rounds into one result.
5. **Evaluate under identical conditions.** Fix tool version, backend and rules. Use a local evaluator when available, or native DRC and measured data. Read electrical admission and actual copper first, then placement order, routing quality and per-net diagnostics. Missing evidence is unknown, not a pass. Compare line length, detours and vias only on nets that are routed in both candidates; report signal, power, ground and microvia counts separately and keep required return and thermal vias. Check gate or rejection fields; do not use rejected routes. See [multi-candidate-layout.md](references/multi-candidate-layout.md) for commands and output fields.
6. **Stop for selection.** Provide same-scale top, mirrored bottom, key local and layer views plus the unrouted projects. A comparison table lists structural differences, best and average completion, missing branches, critical links, vias, scores and risks, with a recommendation. The user picks A/B/C/D or requests a combination or change. A recommendation is not approval. Re-run trial routing after changing a candidate. Keep trial copper separate from the formal project and do not overwrite the formal project before selection.

The scoring engine, model weights and test boards are not bundled here. Without a local evaluator, use the same four-candidate protocol with native DRC, ratline counts and measured routing data, and mark predictive scores as unavailable.

## Layout and routing

### Placement

- Lock the outline, holes, slots, connector envelopes, cable bend space, screws, standoffs, and component height zones before routing.
- Place connectors and user controls at the edge. Keep the pin order readable from the actual top view.
- Place the MCU so its dense fanout and critical buses have a short, ordered escape region.
- Place USB protection next to the connector. Place crystal and load capacitors close to the MCU clock pins. Place every decoupling capacitor next to its assigned power pin.
- Keep analog inputs, references, and feedback away from amplifier outputs, switch nodes, inductors, and fast buses.
- Group similar passives with consistent orientation and spacing. Reserve tool access, rework space, and probe space.

### Routing

- Reserve power paths and reference planes first. Route short, constrained paths (switching loops, clocks, USB or other differential pairs, sensitive analog) before ordinary GPIO.
- Use horizontal, vertical, and 45-degree segments. Avoid acute corners, tiny zigzags, loops, arbitrary detours, duplicated segments, and dangling tracks.
- Keep bus order, spacing, and breakout direction consistent. Avoid long parallel runs between unrelated noisy nets.
- Preserve a continuous reference plane. Check return current whenever a signal changes layer or crosses a split, slot, keepout, or copper void.
- Use as few signal vias as practical. Add nearby ground-return vias where a layer transition needs them. Keep vias away from pads, holes, mask openings, board edges, and mechanical envelopes.
- Route differential pairs as a pair with consistent geometry, reference layer, width, spacing, and layer changes. Calculate impedance from the actual stackup when impedance matters.
- Keep the crystal loop short and free of unrelated signals on both layers unless the reference design says otherwise.
- Rebuild copper after route changes. Remove islands and inspect narrow necks, isolated vias, thermal connections, and broken return paths.

### Formal routing and specialist passes

- Start formal routing from the selected clean placement, with the selected file fingerprint recorded and the formal project confirmed unmodified by other work.
- **DC/DC copper:** tighten the high-di/dt input-capacitor, switch and inductor loop per the actual topology and IC reference layout. Use a short, wide polygon from SW to the inductor while limiting the switch-node copper area. Check input bypass, bootstrap, output current path and feedback sensing away from switching noise.
- **MCU crystal:** verify oscillator pins, crystal orientation and load capacitors. Prefer same-layer short connections and nearby ground return. Check stubs, vias, adjacent-layer coupling and the reference ground.
- **High-speed, RF and remaining nets:** route to the actual impedance, timing and clearance constraints. For differential pairs, secure same-layer pairing and return path first, then tune length. Complete ordinary signals, power and ground.
- After each routing change, compare the target net, its neighbors and protected nets. If a connection is lost, a short or clearance violation appears, or key performance regresses, roll back and reroute. If a confirmed part must move, return to placement refinement and user review.

## Default two-layer baseline

Use these as starting targets for a low-voltage MCU board. Replace them when the manufacturer, stackup, datasheet, current, impedance, or safety requirement is stricter.

- Common signal width target 0.18–0.20 mm
- Reference template minimum width 0.127 mm (5 mil). Confirm the fabrication limit for the selected process
- Common unlike-net clearance target at least 0.20 mm
- Reference through via 0.3048 mm nominal hole and 0.508 mm outer pad diameter. Confirm the fabricator's drill and finished-hole conventions
- Size power trunks from current, voltage drop, copper weight and temperature rise. Include neck-downs, pads and vias
- Top and bottom GND pours with a deliberate board-edge inset. Refill and remove islands
- Silkscreen height at least 1.0 mm and stroke at least 0.15 mm. Prefer 1.2 mm height and 0.20 mm stroke when space allows
- Silkscreen to exposed solder-mask opening target at least 0.25 mm, preferably 0.30 mm
- Keep hand-solderable small components at least 0.6 mm body-edge spacing when possible. Use the actual courtyard and tool clearance for final checks

For a JLCPCB two-layer template, read the active rule matrix instead of flattening it into one clearance number. Template values may include a 5 mil default minimum track width, a 6 mil differential spacing, a 2 mil solder-mask expansion, and a 10 mil thermal spoke setting. These values are starting configuration fields and do not replace the current manufacturer capability or the project's calculated constraints.

## Silkscreen and interface labeling

- Use editable designator attributes. Keep each designator near its own component and visible after assembly.
- Check every resistor and capacitor designator individually, including multi-digit references. Do not hide a designator to solve overlap.
- Label connector pin functions from the real top-view order. Include ground, rails, signal names, polarity, pin 1, shunt position, and default power selection where relevant.
- Keep polarity, pin-one, reset, boot, mute, USB, power, and warning marks clear. Trim only nonessential outlines when a silkscreen conflict remains.
- Compare a copper-hidden view, copper-visible view, and silkscreen-over-solder-mask view. Report text-to-pad, text-to-graphic, graphic-to-pad, and board-edge conflicts with locations and measured gaps.

## Verification and delivery

A design is complete only when the evidence is available.

- Schematic ERC or equivalent passes with no unexplained errors or warnings
- PCB DRC passes with no unexplained violations
- Unrouted-net or ratsnest count is zero
- Board outline is closed and unique. Mounting holes and slots have the correct plated or non-plated type
- Component count, designators, supplier numbers, values, footprints, pin maps, and connected pads match between schematic and PCB
- Differential pairs and high-current paths meet their project-specific checks
- Silkscreen, solder mask, paste, copper, drill, courtyard, height, and assembly checks pass
- Where applicable, verify assembly variant and DNP handling, fiducials, tooling holes, panel rails, router tabs or V-scoring, component clearance and depaneling stress against the chosen process
- Rebuild pours and check connectivity through the actual filled copper, track width, pads and via layer spans in both directions. A pour outline does not prove electrical connection. After saving, re-parse the written file and verify key copper, vias and pin nets; if segments are missing, keep the failed version, list net, layer, coordinates and affected pads, fix and recheck
- Gerber and drill exports are complete and can be opened or parsed
- BOM is grouped by real supplier number and includes quantity, references, value, manufacturer part, package, and unknown-stock notes
- Final report separates software checks, calculations, visual review, and physical measurements
- First-board test plan starts with an unpowered short check, current-limited power-up, rail measurements, temperature, programming, reset, interfaces, and full-load testing

## References

- For the complete Chinese prompt, read [full-pcb-prompt.md](references/full-pcb-prompt.md).
- For rule definitions and exceptions, read [design-rules.md](references/design-rules.md).
- For illustrated rule figures, read [design-rule-figures.md](references/design-rule-figures.md).
- For stackup, impedance, SI/PI, EMC, protection, thermal and panelization checks, read [advanced-design.md](references/advanced-design.md).
- For the four-candidate layout, trial-routing, evaluation and selection protocol, read [multi-candidate-layout.md](references/multi-candidate-layout.md).
- For copy-ready prompts by task, use [task-prompts.md](references/task-prompts.md).
- For project input, use [project-brief.md](examples/project-brief.md).
- For final reporting, use [release-report.md](examples/release-report.md).
- For a worked example with staged decisions, see [sensor-board.md](examples/sensor-board.md).
- For candidate comparison and selection output, see [layout-candidates.md](examples/layout-candidates.md).
