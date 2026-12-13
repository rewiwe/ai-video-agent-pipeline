# Segment, stitch, and QA workflow

## 1. Segment

- Break the storyboard into shots of 3–4 seconds; group shots into generation segments of at most ~10 seconds.
- Each segment prompt carries the full consistency lock plus the previous segment's end state (pose, position, lighting).

## 2. Generate

- Generate segment by segment, continuing from the previous segment where the model supports it.
- Keep the seed/style references fixed within one video.

## 3. Stitch

```bash
# filelist.txt: one "file 'seg01.mp4'" line per segment, in order
ffmpeg -f concat -safe 0 -i filelist.txt \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 160k output.mp4
```

`yuv420p` + `faststart` is non-negotiable: without it, many phones refuse to play the file or stall before starting.

## 4. Frame QA

- Extract 1 frame per second (`ffmpeg -i output.mp4 -vf fps=1 frames/%03d.jpg`).
- Check: subject identity, wardrobe/props, hand/face artifacts, composition, color drift between segments.
- Regenerate only the failing segment, then re-stitch. Audio/lip-sync gets a final human listen before delivery.
