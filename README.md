# ComfyUI DynamicPrompts Lite

Maintained fork of [adieyal/comfyui-dynamicprompts](https://github.com/adieyal/comfyui-dynamicprompts), focused on fast startup, current ComfyUI compatibility, and practical wildcard workflows.

## What changed

- `Magic Prompt` was removed. It depended on Transformers and a local Hugging Face model, but is not needed by this Lite fork.
- The remaining nodes no longer import Magic Prompt dependencies during ComfyUI startup.
- `Random Prompts` has a `刷新 Wildcards` button. Save wildcard-file changes, click the button, then run your workflow without restarting ComfyUI.
- Repeated refresh clicks without changed `.txt`, `.json`, or `.yaml` wildcard files retain the current cache.

## Included nodes

1. `Random Prompts` - random variants and wildcard sampling.
2. `Combinatorial Prompts` - cycles through combinations of variants and wildcards.
3. `I'm Feeling Lucky` - obtains a related prompt through Lexica when used.
4. `Jinja2 Templates` - prompt templates using Jinja2.
5. `OutputString` - displays a string in the ComfyUI output panel.

## Installation

Clone this fork into ComfyUI's `custom_nodes` directory:

```powershell
git clone https://github.com/ZiYao00/ComfyUI-DynamicPrompts-Lite.git custom_nodes/ComfyUI-DynamicPrompts-Lite
python -m pip install -r custom_nodes/ComfyUI-DynamicPrompts-Lite/requirements.txt
```

Restart ComfyUI once after installation. No separate `install.py` step is needed.

## Wildcards

The plugin includes a versioned wildcard collection in its own `wildcards` directory. It supports `.txt`, `.json`, and `.yaml` wildcard files. The collection is resolved relative to the installed plugin directory, so it works in clean local, test, and cloud installations without an external directory link.

The included collection version and its change history are recorded in `wildcards/VERSION` and `wildcards/CHANGELOG.md`. Only supported wildcard data is distributed; local editor metadata and preview assets are excluded.

After editing and saving any supported wildcard file:

1. Click `刷新 Wildcards` on a `Random Prompts` node.
2. Run the workflow normally.

The button checks file names, modification times, and sizes. It only invalidates Lite's cached wildcard data when a change is detected. It does not refresh other custom nodes' wildcard caches.

## Compatibility notes

- Existing workflows containing `DPMagicPrompt` will show a missing node because Magic Prompt was intentionally removed.
- This fork keeps the other original node identifiers for workflow compatibility.
- The bundled wildcard collection is separate from the private editable source. Changes reach users only when a new collection snapshot is intentionally released.

## Credits and license

This fork retains the original project's [MIT License](LICENSE) and attribution. Dynamic prompt syntax and wildcard behavior are provided by the [dynamicprompts](https://github.com/adieyal/dynamicprompts) Python library.

See [the changelog](docs/CHANGELOG.md) for release notes.
