# MOSS catalog — verified character/style prompts at scale

Local copy: `~/wubu/data/moss-catalog/` (`catalog.json.gz`, 34,709 entries; full release ZIP `MOSS-Image-Character-Catalog-v0.1.2.zip` via the GitHub release, verify against its `SHA256SUMS.txt`). Source dataset: `hide1/MOSS-Image-Character-Catalog` on Hugging Face.

## What it is
Prompt→image pairs rendered with the MOSS-Image model. Each character entry carries:
- `copy_prompt`: `<name> from <copyright>. A <category> character. Appearance: <comma-separated tags>`
- `copy_tags`: Danbooru-style tags including gender and copyright
- `facets`: hairColor, hairLength, eyeColor, gender, outfit — the discriminating attributes are exactly these

Styles are separate assets (314 entries): character prompts stay fixed; the style prompt changes. That split validates the IDENT/LOOK separation in our vehicles.

## Family Guy coverage (checked against the local catalog)
Present: peter griffin, lois griffin, brian griffin, glenn quagmire, stewie griffin, and a **Family Guy Style** prompt ("rounded adult facial construction, large simple white eyes, compact facial details and steady thick black contours... clean flat colors and very limited cel shadows").

Absent: Cleveland Brown. The four "cleveland" hits are Azur Lane characters. Extracted prompts live in `musicvideo/MOSS_FAMILY_GUY_PROMPTS.md` in the wubutv-network repo.

## Tag vocabulary that works (measured over all 34,709 entries)

Counts over `copy_tags` in the full catalog — write identity in this grammar, not in prose:

| tag | entries | note |
|---|---|---|
| `bald` (facet) | 44 of 34,709 | haired is the default; bald is a deliberate, rare tag |
| `black hair` / `short hair` | 5,252 / 8,068 | state hair; never imply it |
| `curly hair` | 119 | texture only |
| `dark-skinned male` | (in prompts) | `brown skin` scores 0 — the tag does not exist |
| `mustache` | 146 | almost always co-occurs with `beard` (292); mustache-only needs `mustache` + `no beard` |
| `white shirt` / `collared shirt` | 2,024 / 1,013 | `button` scores 0 — the collar is the tell, there is no placket token |
| `green pants` | 11 | `green trousers` scores 0 |
| `fat man` / `plump` | 20 / — | the build tags that exist |

Derived Cleveland block (descriptive, no IP name in the prompt):
`A male human character. Appearance: dark-skinned male, mature male, fat man, black hair,
short hair, curly hair, mustache, thick eyebrows, black eyes, white shirt, collared shirt,
green pants.` Style: the catalog's Family Guy Style / Flat Illustration blocks verbatim.
Full analysis: `musicvideo/MOSS_LEARNING.md` in the wubutv-network repo.

## How to use it
- Mining our own characters' prompts: download `catalog.json.gz`, grep by name/copyright, compare its tag list against MODEL_SPEC before trusting it.
- Style work: borrow the style prompt's phrasing for LOOK blocks; keep character identity in the character prompt.
- Do not assume a named character exists or that its prompt is accurate — the catalog itself flags mislabels (it notes one entry whose image is a different character). Verify visually like any other reference.
- The collection is public and movable; treat local copies as the durable record and keep the repo copy to extracted text (prompts/notes), not the image set.
