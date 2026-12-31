# Posecheck

Dependency-free Python diagnostics for sampled animation tracks. Analyze peak speed,
acceleration, minimum height and estimated horizontal drift during ground contact.

## Run

    python posecheck.py stride.json --fps 30
    python -m unittest discover

Input is a JSON array of uniformly sampled XYZ positions in Z-up coordinates.
Use --ground and --tolerance to configure the contact plane. Contact is inferred
from adjacent samples near the ground. Intentional sliding also contributes.
World-space positions are needed to measure actual foot sliding.

## Blender

Open blender_export.py in Blender's Text Editor. Select an object or armature
and optionally set BONE to a pose bone name. Run the script in a saved blend file
to export evaluated world-space positions next to the file. It restores the
original frame afterward. Use the printed FPS with Posecheck.

Contributions with tests and reproducible examples are welcome. MIT licensed.
