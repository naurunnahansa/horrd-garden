"""Build a centered row using only local, checksum-verified compact plants."""
import argparse, hashlib, json, sys
from pathlib import Path
import bpy

if not bpy.app.background or bpy.context.preferences.filepaths.use_scripts_auto_execute:
    raise RuntimeError('Use background mode and --disable-autoexec')
root = Path(__file__).resolve().parents[1]
models = {m['slug']: m['compact'] for m in json.loads((root/'garden.json').read_text())['models']}
parser = argparse.ArgumentParser()
parser.add_argument('plants', nargs='+', choices=sorted(models))
parser.add_argument('--gap-mm', type=int, default=100)
parser.add_argument('--out', type=Path, required=True)
args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
out = args.out.absolute()
if out.suffix != '.blend' or out.exists() or out.is_symlink() or not out.parent.is_dir():
    parser.error('Specify a new .blend file in an existing folder')
if not 0 <= args.gap_mm <= 100000 or len(set(args.plants)) != len(args.plants):
    parser.error('Use unique plants and a gap of 0 to 100000 mm')
entries = [models[s] for s in args.plants]
width = sum(e['maxMm'][0]-e['minMm'][0] for e in entries)+args.gap_mm*(len(entries)-1)
cursor = -width/2
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
for slug, entry in zip(args.plants, entries):
    file = (root/'models'/entry['file']).resolve()
    if file.parent != root/'models' or hashlib.sha256(file.read_bytes()).hexdigest() != entry['sha256']:
        raise ValueError(slug)
    before = set(scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(file))
    added = set(scene.objects)-before
    if not added:
        raise RuntimeError(slug)
    parent = bpy.data.objects.new(slug, None)
    scene.collection.objects.link(parent)
    for obj in added:
        if obj.parent is None:
            obj.parent = parent
    parent.location.x = (cursor-entry['minMm'][0])/1000
    cursor += entry['maxMm'][0]-entry['minMm'][0]+args.gap_mm
bpy.context.view_layer.update()
bpy.ops.file.pack_all()
if 'FINISHED' not in bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True):
    raise RuntimeError('Save failed')
print('Row width in mm', round(width, 3))
