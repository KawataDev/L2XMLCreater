# L2 XML Creator

A desktop tool for creating XML data files for Lineage 2 game servers (datapack).

## Supported file types

| Type | Datapack folder | Description |
|---|---|---|
| weapon / armor / etcitem | `data/items/` | Items, weapons, armor, consumables |
| skill | `data/skills/` | Skills and abilities |
| npc | `data/npc/` | NPCs, monsters, bosses |
| spawn | `data/spawn/` | Monster spawn points |
| multisell | `data/multisell/` | NPC exchange shops |
| option_data | `data/option_data/` | Augmentation bonuses |

## Features

- Form-based editor with live XML preview
- XML syntax highlighting in the preview pane
- Tooltips on every field explaining what the parameter does
- Built-in FAQ tab with full parameter reference and search
- Supports multi-level skills (table-based values)
- Russian and English interface (switch via menu)

## Requirements

- Python 3.8+
- PyQt5

## Installation

```
pip install -r requirements.txt
```

## Run

```
python src/main.py
```

## Build executable (.exe)

```
build.bat
```

Output: `dist/L2XMLCreator.exe`

## Project structure

```
src/
    main.py              - Entry point
    i18n.py              - RU/EN translations
    styles.py            - Dark theme stylesheet
    ui/
        main_window.py   - Main window
        widgets.py       - Reusable widgets (stat table, XML highlighter)
        tab_items.py     - Items editor + XML generator
        tab_skills.py    - Skills editor + XML generator
        tab_npc.py       - NPC editor + XML generator
        tab_spawn.py     - Spawn editor + XML generator
        tab_multisell.py - Multisell editor + XML generator
        tab_option_data.py - Option data editor + XML generator
        tab_faq.py       - Parameter reference (FAQ)
```

## Notes

- Use IDs starting from 90000+ for custom content to avoid conflicts with base data
- Generated files must be placed manually into the corresponding datapack folders
- The FAQ tab contains descriptions of all XML parameters grouped by file type

