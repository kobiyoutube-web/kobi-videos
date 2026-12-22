# Kobi studio
Tools that draw, voice and score the Kobi the Chameleon videos.

1. `bash studio/setup.sh` (once per machine)
2. In `studio/`, copy the closest `ep_*.py` and write a new `script()` (voice, sounds, marks) and `make()` (drawing).
3. `python3 ep_x.py audio`, then `python3 ep_x.py stills 1 mark+.5 ...` (pictures land in `build/<name>/`), look at them, then `python3 ep_x.py render` (saves to `videos/`).

- Shorts: 1080x1920, 25 to 50 seconds. Stories: 1920x1080, 90 seconds or longer.
- `kit.py` holds props, places, friends, sounds and music. `kobi.py` is Kobi. Ep 1 used the older `scene.py`.
- Keep words clear of Kobi's face and out of the bottom fifth and right edge of Shorts.

## The cast
- **Kobi**: chameleon, changes colour with what he eats or feels, always wears a kente scarf.
- **Esi**: small teal bird, kente headband, cheerful, sometimes cheeky.

## House rules
- Ages 2 to 5. Kind, calm, clear. Pause so children can answer. No fear, no ads, no brands, no asking children to subscribe.
- Every video has its own idea, place and ending. Never swap the props on an old video and call it new: YouTube can refuse to monetize repetitive channels.
- British spelling. Always marked "made for kids". Uploaded as private; only David makes them public.

## Posting
- Slots are Mon, Wed, Fri (Shorts) and Sat (story), 16:00 Accra. Windsor.ai's free plan allows 1 YouTube upload a day, so each video goes up on its own morning.
- `queue.json` holds every video still to post. `approved` becomes true only after David says yes to that video in chat. Never set it for any other reason, and never upload an entry where it is false.
- YouTube account in Windsor.ai: connector `youtube`, account `246450`. category_id 27, made_for_kids true.
