# Poster art: notes for AI agents

Four abstract printed pictures for Blender and Cycles, drawn from sums with no image files. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Poster art.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Sunset poster', 'Rings poster', 'Hills poster', 'Blocks poster', 'Sunset cover', 'Rings cover', 'Hills cover', 'Blocks cover']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Sunset poster**, **Rings poster**, **Hills poster**, **Blocks poster**, **Sunset cover**, **Rings cover**, **Hills cover**, **Blocks cover**.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Optional point attributes, 0 to 1:** `wear`.

## Change it

The script is `poster-art/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
