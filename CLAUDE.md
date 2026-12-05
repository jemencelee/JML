# 龄姐姐 videos: standing instructions

The student asked for this once and does not want to repeat it: **every video follows these rules** unless they say
otherwise for that video. Talk to them in simple Chinese; they work from a phone.

## Every video is a branded product ad
- Look of `reels/6a-ad/ad.py` (and `reels/6b-full/ad.py`): ivory/rose page (INK #2B1E1A, ROSE #D2457A, GOLD #B8894D),
  the speaker in a rounded card with a gold rim, smooth and professional like a skincare brand ad.
- **Each main point gets a relevant line illustration** (gold/rose, in a soft pink disc) **and a big serif headline**
  with the key word highlighted in rose. Point timing follows the spoken words; illustrations move on the key word.
- Speech slowed to about **0.9x** (pitch kept, `atempo`), never slower than 0.85x.
- **Bilingual captions**: Chinese line plus a smaller English line under it, never over the face or the products.
- **Music**: soft and quiet, well under the voice (about 20 dB below), a little louder on the end card, fade out.
  No licensed tracks; the original piano bed in `reels/jimeng/music.py` is fine.
- **End card**: the products, one line of the main message, and a call to **留言 + 关注** (comment a keyword + follow),
  in Chinese and English.
- Vertical 1080x1920, -14 LUFS. Also write the Facebook post text (Chinese + English) into `文案/`.

## Always look for something better
The style above is the baseline, not the ceiling. On every video, if a stronger idea fits that clip (a sharper hook,
a before/after split, a product close-up, a split-screen demo, a better cover, a trending format), **tell the student
in one or two plain lines and offer to build it**; when they agree, build it. Don't silently swap the baseline.

## Before building
- Transcribe with whisper medium; fast speech is often misheard, so show the student the lines and get 「对」 first.
- Product names: 6A (防晒), 4号, 5号, 6B (厚敷).

## Files
- Clips come as Google Drive links: `gdown <id> -O reels/<name>/clips/...`. Never commit video or audio files.
- Send finished videos with SendUserFile.
