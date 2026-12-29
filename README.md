# Horrd Garden · 20 free 3D plants for Blender and glTF

Choose a potted maple for a balcony, line a path with lavender or use the bamboo screen to hide a wall. The [Horrd garden directory](https://horrd.com/models/garden/) has individual downloads and editable Blender source files.

![Twenty plants shown together at a common scale](example/garden-library.png)

## Choose a download

[Download the collection](https://github.com/naurunnahansa/horrd-garden/releases/tag/v1.0.0) in one of three editions.

- **Blender** includes 20 collection assets, four catalogs and packed textures. Extract the ZIP, then open the file or add the extracted folder in Preferences → File Paths → Asset Libraries. Tested in Blender 5.3.1.
- **Compact** includes the same 20 plants as self-contained GLBs. Each file is also available under [models](models/).
- **Detail** uses higher resolution meshes for close views. The two GLB editions have slightly different bounding boxes. Check the relevant measurements in [garden.json](garden.json).

## Which free CC0 broadleaf tree fits a patio scene?

Suppose you have 1,100 mm of width, 800 mm of depth and 1,250 mm of height, with a budget of 60,000 triangles per tree. **The lemon and fig fit.** The Japanese maple is smaller than both, yet its mesh exceeds the budget by 3,827 triangles. The birch needs room for a much wider crown.

| Tree and editable source | Compact width × depth × height (mm) | Compact triangles | Compact GLB |
| --- | ---: | ---: | ---: |
| [Japanese maple](https://horrd.com/asset/universal-home-941-collection38-cc0) | 768.3 × 361.5 × 673.2 | 63,827 | [12.69 MB](models/japanese-maple.glb) |
| [Lemon tree](https://horrd.com/asset/universal-home-942-collection38-cc0) | 993.8 × 702.6 × 1,150.7 | 39,901 | [8.78 MB](models/lemon-tree.glb) |
| [Fig tree](https://horrd.com/asset/universal-home-945-collection38-cc0) | 1,071.3 × 790.1 × 1,218.5 | 57,106 | [8.08 MB](models/fig-tree.glb) |
| [Birch](https://horrd.com/asset/universal-home-944-collection38-cc0) | 2,466.2 × 2,044.8 × 3,647.0 | 67,241 | [10.67 MB](models/birch.glb) |

Dimensions include foliage and any pot. The table rounds to 0.1 mm. Use the unrounded values in [garden.json](garden.json) near a limit. Follow the tree name for Horrd’s detailed GLB and editable Blender source, or the file size for the compact mesh measured here.

Run this from the repository root with jq. Change the four limits to match your scene.

```sh
jq -r '.models[]
  | select(.slug == "japanese-maple" or .slug == "lemon-tree"
        or .slug == "fig-tree" or .slug == "birch")
  | select(.compact.sizeMm.width <= 1100 and .compact.sizeMm.depth <= 800
        and .compact.sizeMm.height <= 1250 and .compact.triangles <= 60000)
  | [.name, .compact.file, .page] | @tsv' garden.json
```

## How to instance GLB plants in Three.js

Six compact cypress trees take **12 draw calls as clones and 2 with InstancedMesh**. Both methods submit 467,718 triangles. Six climbing ivy plants submit less than half that geometry, yet still need 69 calls with instancing because each plant has 69 mesh parts.

[Try the comparison in your browser](https://naurunnahansa.github.io/horrd-garden/). Choose a plant to load its compact GLB and switch rendering methods. [Read the code walkthrough](example/instancing.md) to reuse the placement code in your own scene.

## Find free 3D plants with Game Assets MCP

[Rare Works Game Assets 0.88.0](https://pypi.org/project/game-assets/0.88.0/) lists these 20 compact GLBs as AI-made and CC0. Use `asset_search` with `source` set to `github` and `kind` set to `model`. For a specific plant, search by name. All 20 names, including `bird nest fern` and `climbing ivy`, returned the corresponding plant on the first page in this version.

| Search phrase | Garden models on the first page | When to use it |
|---|---:|---|
| `garden` | 0 | Browse the wider catalog of garden props |
| `garden plants` | 19 | Compare plants across collections |
| `horrd` | 20 | Find the complete compact set |

For a scene with a **40,000 triangle limit per plant**, pass these arguments to `asset_search`. Five plants fit.

```json
{"query":"horrd","kind":"model","source":"github","max_triangles":40000}
```

| Plant | Triangles | Height in metres |
|---|---:|---:|
| [Climbing ivy](models/climbing-ivy.glb) | 33,799 | 1.898 |
| [Agave](models/agave.glb) | 35,118 | 0.620 |
| [Banana plant](models/banana-plant.glb) | 35,914 | 1.119 |
| [Flowering jasmine](models/flowering-jasmine.glb) | 39,386 | 0.564 |
| [Lemon tree](models/lemon-tree.glb) | 39,901 | 1.151 |

For a planting bed below a one-metre windowsill, agave and flowering jasmine both fit. Together they use 74,504 triangles. If your limit is 10,000 per plant, none of these models fit. The [Horrd garden directory](https://horrd.com/models/garden/) offers editable Blender files for making your own lower-detail versions.

To check the full pack from a terminal with [uv](https://docs.astral.sh/uv/), run the following command. The JSON includes each model’s triangle count, dimensions and source page.

```sh
uvx game-assets@0.88.0 search horrd --source github --kind model --json
```

## Four free GLB plants under 3 MB each

For a web scene, start with the compact files in the first column. The Horrd pages in the last column offer more detailed meshes and editable Blender sources. Sizes use decimal MB.

| Compact GLB | File size | Height | Triangles | Detail GLB and Blender source |
|---|---:|---:|---:|---|
| [Agave](models/agave.glb) | 2.04 MB | 62.0 cm | 35,118 | [Agave · 6.83 MB GLB](https://horrd.com/asset/universal-home-955-collection38-cc0) |
| [Hosta](models/hosta.glb) | 2.55 MB | 39.5 cm | 69,726 | [Hosta · 8.34 MB GLB](https://horrd.com/asset/universal-home-956-collection38-cc0) |
| [Bird nest fern](models/bird-nest-fern.glb) | 2.78 MB | 46.1 cm | 54,635 | [Bird nest fern · 6.94 MB GLB](https://horrd.com/asset/universal-home-957-collection38-cc0) |
| [Banana plant](models/banana-plant.glb) | 2.80 MB | 111.9 cm | 35,914 | [Banana plant · 8.18 MB GLB](https://horrd.com/asset/universal-home-959-collection38-cc0) |

For a 5 MB plant budget, pair the agave with the banana plant. Together the two compact GLBs use 4.84 MB and 71,032 triangles. Swapping the banana plant for the shorter hosta saves about 0.25 MB but adds 33,812 triangles. File size alone can be misleading when choosing plants for real-time rendering.

To find these files again with a different byte limit, run this from the repository root.

```sh
jq -r --argjson limit 3000000 '.models | sort_by(.compact.bytes)[] | select(.compact.bytes < $limit) | [.slug,.compact.bytes,.compact.triangles] | @tsv' garden.json
```

## Find a plant for a 60 cm cube in Game Assets MCP

For a shelf with 60 cm of space on each axis, try this `asset_search` call across all sources. In version 0.88.0, the first 24 results included three compact Horrd plants.

```json
{"query":"garden plants","kind":"model","max_size_m":0.6,"max_triangles":70000}
```

| Compact GLB | Width × depth × height in mm | Triangles |
|---|---:|---:|
| [Flowering jasmine](models/flowering-jasmine.glb) | 375.7 × 172.4 × 564.3 | 39,386 |
| [Bird nest fern](models/bird-nest-fern.glb) | 550.5 × 402.8 × 461.5 | 54,635 |
| [Hosta](models/hosta.glb) | 597.2 × 597.5 × 394.8 | 69,726 |

The size limit applies to the longest side. The hosta leaves just 2.5 mm of depth to spare. Pick the fern for more clearance, or lower `max_triangles` to 40000 to keep only the jasmine from this set. Use `"query":"garden plants by:horrd"` to restrict results to this collection in 0.88.0.

For editable projects, open the [Horrd garden directory](https://horrd.com/models/garden/) and choose **Source ZIP** on a plant page. Check the bounds again after editing or switching editions.

## Which 3D plants fit a narrow balcony?

Reserve a planting strip 1,800 mm wide and 600 mm deep. Leave 100 mm between plants, including the leaves. With a 200,000 triangle budget, 11 combinations of three different compact models fit at their original scale.

The lowest triangle count comes from [boxwood](https://horrd.com/asset/universal-home-946-collection38-cc0), [flowering jasmine](https://horrd.com/asset/universal-home-960-collection38-cc0) and [bird nest fern](https://horrd.com/asset/universal-home-957-collection38-cc0). Together they need **1,604 × 475 mm** rounded up, 147,832 triangles and 15,667,748 bytes of compact GLBs. The linked pages have editable sources and more detailed meshes. Use the compact files in this repository to reproduce the numbers.

Run the [offline planner](example/plan.py) with Python 3.8 or later. You only need that script and [garden.json](garden.json) in the same relative locations.

```sh
python3 example/plan.py --width-mm 1800 --depth-mm 600 --gap-mm 100 --count 3 --triangles 200000
```

It returns the total matches and the three lowest triangle counts as JSON. Pass the plant slugs to the Blender command below. The planner keeps the original orientation, lines up roots along one axis and includes any foliage extending behind them. It leaves edge clearances up to you.

At 140,000 triangles no trio fits this strip. Try `--count 2 --triangles 140000` for 18 pairs, starting with boxwood and jasmine at 93,197 triangles.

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
