# Nine-frame video review

Turn a local MP4 into one PNG with nine evenly spaced views. Compare the first, middle and last rows to spot a change in framing or an instrument that switches hands. The script prints the seek times in the same order as the images. It makes no network requests.

## Quick start

Use Python 3.9+ and put ffmpeg and ffprobe on your PATH. Choose a square-pixel video with a known video stream duration and a new PNG filename.

```sh
python3 review.py concert.mp4 sheet.png
```

To try it with a nine-second synthetic test pattern:

```sh
ffmpeg -n -f lavfi -i testsrc2=size=640x360:rate=24 -t 9 -c:v mpeg4 demo.mp4
python3 review.py demo.mp4 demo.png
```

The first row should read 0.500s, 1.500s and 2.500s. Each sample is the midpoint of one ninth of the clip, which avoids seeking to the exact end. These are requested seek positions. The decoded frame time can differ by a fraction of a second.

## Example review task

For a five-person scene from [ViGen's Tiny Desk AI video generator](https://vigen.app/tools/tiny-desk-ai-video-generator?utm_source=github), follow the saxophone across the grid. Pick two cells where the player looks different. Scrub between those times in the source and check whether a cut or a foreground object explains the change. Record the interval and what you saw.

The grid preserves the full frame with black padding. Nine samples can miss brief glitches. Check timing and audio in the original clip. Very short clips, variable frame rates with long gaps, and streams with missing duration may fail. The script refuses to overwrite existing files.
