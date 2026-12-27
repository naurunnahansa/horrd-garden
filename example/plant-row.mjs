import { Group, InstancedMesh, Matrix4 } from 'three'

// For a static GLTFLoader scene with no parent. Each pose places the whole plant.
export function instancePlant(root, poses) {
  if (root.parent || !poses.length) throw new Error('Use a detached plant and at least one pose.')
  const group = new Group()
  root.updateMatrixWorld(true)
  const matrix = new Matrix4()
  root.traverseVisible(part => {
    if (!part.isMesh) return
    if (part.isSkinnedMesh || part.isInstancedMesh || part.morphTargetInfluences?.length)
      throw new Error('Expected ordinary static meshes.')
    const batch = new InstancedMesh(part.geometry, part.material, poses.length)
    batch.name = part.name
    for (let i = 0; i < poses.length; i++) {
      matrix.multiplyMatrices(poses[i], part.matrixWorld)
      if (!(matrix.determinant() > 0)) throw new Error('Use positive, non-mirrored scales.')
      batch.setMatrixAt(i, matrix)
    }
    batch.instanceMatrix.needsUpdate = true
    batch.computeBoundingSphere()
    group.add(batch)
  })
  if (!group.children.length) throw new Error('No visible meshes.')
  return group
}
