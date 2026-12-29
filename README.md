# spotify-ad-terminator

Press Insert during a Spotify advert, and it restarts Spotify and carries on playing.

**Status:** finished with. I wrote it around 2021 and didn't rerun it when I tidied this up in December 2026.

## What it does

When you press Insert, it:

1. closes Spotify
2. opens it again
3. presses space to start playing
4. presses Alt+Tab to go back to what you were doing

## How it's built

Python, for Windows only. `pynput` listens for the key and presses the others.

| File | Difference |
|---|---|
| `SpotifyAdTerminator.py` | Runs with a terminal window |
| `SpotifyAdTerminator.pyw` | Runs hidden, and waits a bit longer for Spotify to open |

## How to run it

```
pip install pynput
python SpotifyAdTerminator.py
```

Or double-click the `.pyw` file. To stop that one, end Python in Task Manager.

## Notes to self

- If Spotify opens too slowly, space gets pressed in the wrong place. Make `time.sleep(0.4)` longer.
- Skipping adverts probably goes against Spotify's rules.
