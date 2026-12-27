# How to instance a GLB with multiple meshes in Three.js

A cypress tree in the [Horrd Garden collection](https://horrd.com/models/garden/) has two mesh parts. To place six copies, create one `InstancedMesh` for each part and give both batches the same six plant placements. Each part keeps its own material and transform.

[Open the live WebGL comparison](https://naurunnahansa.github.io/horrd-garden/). The table is visible without WebGL. Choose a plant to measure both methods on your device.

## Try the comparison locally

From a checkout of this repository, run these commands in the folder containing `garden.json`. You need Node.js with npm, Python 3 and a browser with WebGL 2.

```sh
npm install --prefix . --no-save --package-lock=false --ignore-scripts three@0.187.0
python3 -m http.server 8046 --bind 127.0.0.1
```

Open [the local comparison](http://127.0.0.1:8046/example/instancing.html). Pick a plant and switch between **Clones** and **Instanced**. The row should stay in place. The table shows one render of each method. Stop the server with Ctrl+C.

## Results for six plants in view

| Plant | Cloned draw calls | Instanced draw calls | Triangles in either frame |
| --- | ---: | ---: | ---: |
| [Cypress](https://horrd.com/asset/universal-home-943-collection38-cc0) | 12 | 2 | 467,718 |
| [Clipped hedge](https://horrd.com/asset/universal-home-947-collection38-cc0) | 12 | 2 | 480,726 |
| [Climbing ivy](https://horrd.com/asset/universal-home-953-collection38-cc0) | 414 | 69 | 202,794 |
| [Japanese maple](https://horrd.com/asset/universal-home-941-collection38-cc0) | 72 | 12 | 382,962 |

The model links open the individual listings. To reproduce these counts, use the **Compact** GLBs in [models](../models/). Their checksums and triangle counts are in [garden.json](../garden.json). Individual detail files can have different geometry.

[The comparison page](instancing.html) reads `renderer.info.render.calls` and `renderer.info.render.triangles` immediately after each render in Three.js r187. Both methods share one loaded GLB. The camera sees the whole row, with no shadow pass or postprocessing. These are submission counts. Frame time depends on your device, materials, screen coverage and other work.

## Keep the parts aligned

Use [plant-row.mjs](plant-row.mjs) alongside the import map in the example. This snippet assumes you are working in the example folder with a Three.js scene named `scene`.

```js
import { Matrix4 } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { instancePlant } from './plant-row.mjs'

const { scene: plant } = await new GLTFLoader().loadAsync('../models/cypress.glb')
const poses = Array.from({ length: 6 }, (_, i) =>
  new Matrix4().makeTranslation(i * 1.5, 0, 0)
)
scene.add(instancePlant(plant, poses))
```

The helper multiplies each placement by the mesh's world matrix inside the detached GLB scene. Using only the placement matrix would discard offsets and rotations from parent nodes. Use ordinary static meshes and positive scales. The helper shares geometry and materials, so keep them alive while the batches are in use.

For a long hedge, split the row into sections so the camera can cull entire batches. For a triangle limit, choose lighter geometry or reduce the number of visible plants. With this cypress, even two visible copies submit 155,906 triangles.
