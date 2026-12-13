# Consistency lock

A short block of text pasted unchanged into every segment prompt of the same video. It is the cheapest continuity tool we have: models drift when descriptions drift.

## Format

```text
CHARACTER: <species/type, colors, signature features>
WARDROBE: <clothing items and colors, worn in every shot where visible>
PROPS: <signature props and where they are worn/carried>
PALETTE: <dominant colors, saturation level>
STYLE: <render style, texture, lighting family>
NEVER: <things that must not appear or change>
```

## Example

```text
CHARACTER: yellow capybara, orange snout, small curved smile, slightly chubby body
WARDROBE: orange shorts whenever the lower body is visible
PROPS: small pumpkin on head, crossbody chick pouch
PALETTE: saturated yellow and orange, warm pink background
STYLE: 3D realistic render, soft studio light
NEVER: no extra characters, no text, no subtitles, no wardrobe color changes
```

## Notes

- The lock describes identity, not action — action belongs in the shot prompt.
- If a segment breaks the lock, fix the prompt, not the lock, unless the whole video is being redefined.
- A lock does not guarantee face identity across models; frame QA (see `stitch-workflow.md`) is the backstop.
