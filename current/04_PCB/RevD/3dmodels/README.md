# RevD 3D models
635 physical parts (all); four plated/mechanical mounting hole footprints H1–H4 and J7 PCB edge gold fingers are PCB geometry, not separate installed parts.

- 584 standard package instances use official KiCad library STEP geometry, aligned by named-pad coordinates and physical package size; passive height adjusted to the source model nominal where necessary. Package models are not claims of exact manufacturer cosmetics.
- 50 instances use the exact original project device-library STEP model (31 model definitions) exported from an isolated EasyEDA PCB, extracted with XCAF at the native mounting origin while preserving colors; 100% named pad mapping and maximum coordinate mismatch 0.071 mm.
- U107 is CAD reconstruction of the **correct** NXP SOT782-1 3×3×0.85, pitch 0.65; source library model was incorrect 0.5 mm pitch. Reference https://www.nxp.com/docs/en/package-information/SOT782-1.pdf. Cosmetic surfaces approximate.

KiCad models: https://www.kicad.org/libraries/download/ and https://gitlab.com/kicad/libraries/kicad-packages3D ; KiCad library license CC-BY-SA 4.0 with library exception. Keep all native original models private to this project. For external distribution verify the original supplier model licenses. Paths are relative to project dir; no installation of a global library required. No copper, footprints, netlist or placement modified. This is a 3D assembly visualization and mechanically informative geometry; does not replace manufacturer drawing or fit validation.
