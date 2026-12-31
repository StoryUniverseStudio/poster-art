# Poster art

Abstract printed pictures for Blender and Cycles, as posters and as square covers, drawn from sums with no image files.

This repository has materials only, with no models.

![Four posters: a sunset, rings, hills and blocks](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Poster art.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Sunset poster** | A striped sun over water |
| **Rings poster** | Circles in two colours |
| **Hills poster** | Layers of misty hills |
| **Blocks poster** | Quarter circles on a grid |
| **Sunset**, **Rings**, **Hills** and **Blocks cover** | The same pictures made square, in richer colours, for discs, booklets and books |

2. Your model needs a UV map called `UVMap`, where 1 unit is 1 metre. These pictures are the exception, as explained below.

**These use the map differently:** it runs from 0 to 1 across the sheet, as on [Poster](https://github.com/StoryUniverseStudio/poster). Set **Shape** to the width divided by the height, or circles look squashed.

![Four CD cases that use the square covers](images/covers.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them.

| Attribute | Shows |
|---|---|
| `wear` | Rubbed or scuffed edges |

**To change it,** append the material and change the settings on its **Poster art** node: three colours, which picture, the shape of the sheet, border, gloss and fading.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Where the look comes from

The pictures were made up for this. They aren't copies of any artwork.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

The picture uses [Poster](https://github.com/StoryUniverseStudio/poster), [Modern paper](https://github.com/StoryUniverseStudio/modern-paper) and [Sticky tape](https://github.com/StoryUniverseStudio/sticky-tape).

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.1.0:** added four square covers. The posters are the same
- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
