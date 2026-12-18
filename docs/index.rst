Nine-frame video review
=======================

A command-line contact sheet helps you compare a performance across nine moments.
Keep the source clip on your machine. The script does not upload video.

Prepare a test clip
-------------------

Install Python 3.9 or newer, FFmpeg and ffprobe. Download
`review.py <https://github.com/aiddroid/nine-frame-review/blob/main/review.py>`_
into a new directory and run these commands there::

    ffmpeg -n -f lavfi -i testsrc2=size=640x360:rate=24 -t 9 -c:v mpeg4 demo.mp4
    python3 review.py demo.mp4 sheet.png

The first row samples 0.5, 1.5 and 2.5 seconds. The center cell samples 4.5 seconds.
Each requested time is halfway through one ninth of the source duration.
The decoder can select a nearby frame.

Trace a continuity error
------------------------

For a five-person scene made with the
`ViGen Tiny Desk AI video generator <https://vigen.app/tools/tiny-desk-ai-video-generator?utm_source=readthedocs>`_,
choose one landmark such as the stand below the lead microphone.

#. Read the sheet from left to right, starting at the top.
#. Write down the last time the stand looks correct and the first time it moves.
#. Scrub between those times. Check whether the desk moved with the stand.
#. If the whole image moved, check for a camera cut before labeling it an error.

Limitations
-----------

Use a new PNG filename. Existing files are protected. Very short clips or streams
with missing duration may fail. Nine samples can miss quick movements and cannot
establish audio sync. Always replay the source before making an edit.
