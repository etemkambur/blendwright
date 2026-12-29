# Blendwright — Blender and drawing skills for AI agents

**English** · [Türkçe](README.tr.md)

Twelve skills that teach an AI agent (Claude Code or any other that reads `SKILL.md`) to make game art **by writing code**: sculpting, retopology, rigging, animation, materials, lighting, plants, animals, geometry nodes, 2D concept drawing and 128 visual styles. The skill names start with *kodla*, Turkish for "with code".

![Results of the example scripts](docs/ornekler.jpg)
*Every picture was made by an example script in this repository. No hand modelling, no image generator.*

Each skill is a set of working notes: the order of steps, numbers that worked, typical failures and how to repair them, plus Python libraries and complete examples the agent copies and changes.

| Skill | What it is for |
|---|---|
| `kodla-sculpt` | Organic form: faces, eyes, hands, hair, bodies, expressions, fish, helmets |
| `kodla-sert-yuzey` | Hard surface: weapons, tools, machines, from reference photos |
| `kodla-retopoloji` | Clean game mesh from a sculpt, UVs, LODs, normal and AO bake |
| `kodla-malzeme` | Materials and textures: PBR, wear, hand-painted, atlas, Unity URP maps |
| `kodla-rig` | Skeleton, weights, corrective shapes, Unity Humanoid, four-legged rigs |
| `kodla-animasyon` | Idle, walk, run, jump, attacks, hits, reload; several clips in one FBX |
| `kodla-hayvan` | Stylised animals: body, fur, gait, face bones, bird flight |
| `kodla-agac-bitki` | Trees, bushes, grass; leaf cards, wind colours, LODs, scattering |
| `kodla-geometry-nodes` | Procedural tools: fences, pipes, scatter, snow, SDF, destruction, VFX meshes |
| `kodla-isik-render` | Studio light, EEVEE, Cycles, sky, fog, camera, turntable |
| `kodla-cizim` | 2D drawing by code: concepts, turnarounds, props, environments |
| `kodla-tarz` | 128 visual styles with proportions, colours, must-haves and typical mistakes |

The skills lean on each other, so install all twelve together.

## Install
**What you need**
- [Blender](https://www.blender.org/download/) (tested with 5.3.1). Not needed for the two drawing skills.
- [Python](https://www.python.org/downloads/) 3.10 or newer
- [Claude Code](https://code.claude.com/docs/en/setup), or another agent that reads `SKILL.md` files

**Steps for Claude Code**
1. Open a terminal and install the plugin:
   ```text
   claude plugin marketplace add etemkambur/blendwright
   claude plugin install blendwright@blendwright
   ```
   Inside a running Claude Code session the same commands start with `/plugin` instead of `claude plugin`.
2. Install the Python packages for the drawing and style skills:
   ```text
   pip install numpy Pillow scipy numba contourpy matplotlib
   ```
3. Go to an empty folder for your work and start a **new** session with `claude`.
4. Check: type `/kodla`. The twelve skills should appear in the list.

**Other agents:** download this repository (green **Code** button → Download ZIP) and copy the folders in `skills/` side by side into the skills folder of your agent.

## First try
Write this in the new session:
```text
Sculpt a stylised sea turtle and show me three views.
```
The agent writes a Python script, runs it in a Blender you do not see, looks at the pictures and corrects the script. You get PNG pictures and a `.blend` file in your folder. Bigger jobs such as a body or an animal take many rounds.

## If something goes wrong
| What you see | What to do |
|---|---|
| `Blender not found` | Set the environment variable `BLENDER_EXE` to the full path of `blender.exe` and open a new terminal |
| `No module named ...` | Run the `pip install` line above with the same Python that `python` starts |
| `python` is not found on Windows | Reinstall Python and tick "Add python.exe to PATH" |
| The skills do not appear | Start a new session, or type `/reload-plugins` |
| The result looks wrong | Say what is wrong in plain words ("the legs are too thin"); the first version is a draft |

## Use
Just ask, in English or Turkish. The agent picks the skill.
- `Make a worn green flashlight, ready for a game.`
- `Draw a lighthouse poster in WPA style.`
- `Rig character.blend in this folder, give it a walk cycle and export an FBX for Unity.`
- `Which style fits a small cosy fishing game? Show me three candidates.`
- `Bu varile eskimiş boya dokusu yap.`

To call one skill yourself, type its name: `/blendwright:kodla-sculpt`, `/blendwright:kodla-rig`, `/blendwright:kodla-tarz`… The twelve names are in the table above.

Jobs run in a **background** Blender (`scripts/blender_sira.py`, a small queue that limits how many run at once on Windows). A Blender window you have open is not touched.

To run an example by hand, without an agent, download the repository and run this in its folder:
```text
python skills/kodla-rig/scripts/blender_sira.py --sure 500 -- --factory-startup -P skills/kodla-rig/scripts/ornek_govde.py -- examples/govde.blend out
```

## Good to know
- Function names, arguments and script messages are Turkish, and so are most code comments. The English notes explain them and every `SKILL.md` has a small message glossary.
- The style archive ships the measurements and source links, **not** the reference pictures, because those belong to their owners. The links do not cover every picture that was measured. The 128 full style cards are in Turkish; English has a short card for each style, and `tarz.py ozet 14 --2b --en` prints the colour, form and build sections of the full card for the agent to translate.
- **Not ready yet:** sculpted rock and sculpted wood. Both were tried and postponed: the rock shape holds, but cracks and worn edges do not look natural. Cloth sculpting is not covered. Painted wood on a model (`kodla-malzeme`, the chest in the picture above) is a different thing and works.
- An agent still has to look at its renders and correct them. These notes shorten that road, they do not remove it.

## What was tested in v1.0
**Example scripts.** The example scripts were run on Windows with Blender 5.3 from a plain copy of this repository in another folder, and they finish without an error.

**New jobs.** Agents that had never seen these skills got a job none of the examples covers. All of these are first-time results by an AI, not hand-finished work:

![Results of the new jobs](docs/denemeler.jpg)

| Job | Language | Result |
|---|---|---|
| Lighthouse poster in the WPA style | English | good |
| Lake hut in the mist, with an old fisherman | Turkish | scene good, figure weak: stiff and doll-like |
| Waving animation clip | English | technically clean, movement a bit mechanical |
| Weeping willow, grass and flowers | Turkish | clearly a willow, strands too regular, over its triangle budget |
| Rope bridge with adjustable settings | English | works, 36.8k triangles |
| Worn green flashlight, game ready | Turkish | decent prop, 11.8k triangles, 2 LODs |
| Sea turtle, sculpt to game mesh | English | sculpt good; the game mesh still has small faults at the flipper roots, listed in the script |

The mistakes these jobs exposed in the skills were fixed afterwards.

**Not tested:** nothing from these new jobs was opened in Unity. Six of the nine Unity C# files were compiled against Unity 6000.6 but not run in this version. macOS and Linux were not tried.

## Update
`claude plugin marketplace update blendwright`, then `claude plugin update blendwright@blendwright`. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License
[MIT](LICENSE)
