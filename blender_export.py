"""Run inside Blender's Text Editor to export an object's world-space track."""
import bpy
import json
from pathlib import Path

# Select the object or armature before running. Set BONE to sample a pose bone.
BONE = ""
OUTPUT = Path(bpy.path.abspath("//posecheck-track.json"))
scene = bpy.context.scene
obj = bpy.context.active_object
if obj is None:
    raise ValueError("Select an object first")
if BONE and (obj.type != "ARMATURE" or BONE not in obj.pose.bones):
    raise ValueError("Select an armature containing BONE")
original = scene.frame_current
samples = []
try:
    for frame in range(scene.frame_start, scene.frame_end + 1):
        scene.frame_set(frame)
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        position = (evaluated.matrix_world @ evaluated.pose.bones[BONE].head
                    if BONE else evaluated.matrix_world.translation)
        samples.append(list(position))
    OUTPUT.write_text(json.dumps(samples), encoding="utf8")
finally:
    scene.frame_set(original)
print("Exported", len(samples), "samples to", OUTPUT)
print("FPS", scene.render.fps / scene.render.fps_base)
