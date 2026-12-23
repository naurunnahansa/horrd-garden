# Horrd Garden · 20 free 3D plants for Blender and glTF

Choose a potted maple for a balcony, line a path with lavender or use the bamboo screen to hide a wall. The [Horrd garden directory](https://horrd.com/models/garden/) has individual downloads and editable Blender source files.

![Twenty plants shown together at a common scale](example/garden-library.png)

## Choose a download

[Download the collection](https://github.com/naurunnahansa/horrd-garden/releases/tag/v1.0.0) in one of three editions.

- **Blender** includes 20 collection assets, four catalogs and packed textures. Extract the ZIP, then open the file or add the extracted folder in Preferences → File Paths → Asset Libraries. Tested in Blender 5.3.1.
- **Compact** includes the same 20 plants as self-contained GLBs. Each file is also available under [models](models/).
- **Detail** uses higher resolution meshes for close views. The two GLB editions have slightly different bounding boxes. Check the relevant measurements in [garden.json](garden.json).

## Arrange plants from the command line

Run from a checkout of this repository with Blender on your PATH. Choose a new output filename.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P blender/row.py -- lavender japanese-maple lemon-tree --gap-mm 100 --out patio.blend
```

This places the three plants in a centered row 2,292 mm wide. The 100 mm gaps are between the outer edges of the bounding boxes, including leaves. The script checks each file against the manifest before importing. It runs offline.

## Find a plant by size

For example, an agent with a 900 mm height allowance and a 70,000 triangle budget can filter the compact meshes locally.

```sh
jq -r '.models[] | select(.compact.sizeMm.height <= 900 and .compact.triangles <= 70000) | [.slug,.compact.file,.page] | @tsv' garden.json
```

GLBs use metres and Y up. The manifest records Blender bounds in millimetres with Z up. For the wider catalog, see [Horrd’s API and MCP guide](https://horrd.com/developers/).

## Credits and reuse

Horrd’s Universal Home project used AI assistance for concepts, modeling and rendering in Blender. The models, images and manifest are [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Credit is optional. The script is [MIT licensed](LICENSE).
