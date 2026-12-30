# Pilet 7 — Independent Reconstruction

<p align="center">
  <strong>An independent engineering reconstruction of the Pilet 7 modular portable computer.</strong><br>
  Research · Mechanical design · Hardware integration · Documentation
</p>

<p align="center">
  <a href="https://github.com/MrNullbyte01/Pilet-7">Repository</a>
  ·
  <a href="https://www.kickstarter.com/projects/soulscircuit/pilet-opensource-modular-portable-mini-computer">Original Pilet 7 campaign</a>
  ·
  <a href="https://soulscircuit.com/pilet">Pilet project page</a>
</p>

---

## Overview

This repository documents an independent reconstruction effort based on the **Pilet 7**, a modular, Raspberry Pi-based portable computer originally presented by Soulscircuit.

The goal is to study the published design, understand its mechanical and functional architecture, and develop a practical, independently documented implementation. The project uses public references and available hardware documentation to guide the reconstruction.

> **Important:** This is an independent, community-style reconstruction. It is not the official Pilet 7 design, is not affiliated with or endorsed by Soulscircuit, and does not claim access to unreleased or proprietary design files.

## Project goals

- Reconstruct the visible form and modular design language using available references.
- Research the enclosure, display, keyboard, ports, mounting points, and internal component layout.
- Develop a mechanical design around the selected Raspberry Pi platform.
- Document design assumptions, measurements, unresolved questions, and engineering trade-offs.
- Review fit, clearances, assembly access, and serviceability before fabrication.
- Keep the project files and documentation organized so the work can be reviewed and reproduced.

## Design approach

The reconstruction is guided by a reference-first workflow:

1. **Reference research** — collect official product information, campaign images, published updates, and component documentation.
2. **Dimensional analysis** — identify known dimensions and clearly label estimated or unverified measurements.
3. **Mechanical development** — design the enclosure and component interfaces around the available hardware.
4. **Integration review** — check component envelopes, connector access, mounting, cable routing, and assembly sequence.
5. **Validation** — distinguish digital CAD checks from physical fit tests and powered hardware tests.
6. **Documentation** — record decisions, limitations, and changes as the design evolves.

## Hardware platform

The reconstruction is being developed around a **Raspberry Pi 5** target. Mechanical and electrical decisions must be verified against the exact revisions and dimensions of the selected components before fabrication.

The final component list, electrical architecture, and mechanical interfaces should be treated as provisional until they are confirmed in the project documentation and validated against real hardware.

## Project status

This repository represents an ongoing reconstruction project.

| Area | Status |
|---|---|
| Reference research | In progress |
| Mechanical reconstruction | In progress |
| Component and interface verification | Requires validation |
| Physical fit testing | Not claimed |
| Electronics integration | Not claimed as complete |
| Final fabrication | Not claimed |

A successful CAD export or digital geometry check does **not** prove that a part fits, prints correctly, or works in a completed device. Physical testing and hardware validation must be recorded separately.

## Repository contents

Project files and supporting documentation are organized here as they are added. Refer to the folders in the repository for the latest available research, design files, validation notes, and build documentation.

## Engineering principles

- **Traceability:** distinguish source-backed dimensions from estimates.
- **Honesty:** do not present unverified geometry or assumptions as confirmed facts.
- **Reproducibility:** keep source files and design decisions documented.
- **Serviceability:** consider access to ports, fasteners, batteries, and replaceable modules.
- **Safety:** verify power requirements, battery protection, wiring, and thermal behavior before powering hardware.

## References

- [Official Pilet 7 Kickstarter campaign](https://www.kickstarter.com/projects/soulscircuit/pilet-opensource-modular-portable-mini-computer)
- [Soulscircuit — Pilet project](https://soulscircuit.com/pilet)
- [Soulscircuit GitHub](https://github.com/soulscircuit/pilet)
- [Raspberry Pi 5 documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)

Reference material remains the property of its respective owners. Any third-party product names and trademarks belong to their owners.

---

<p align="center">
  <sub>Independent reconstruction project · Built through research, measurement, and iterative engineering.</sub>
</p>
