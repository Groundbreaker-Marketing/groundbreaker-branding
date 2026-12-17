# Two lessons for "Lessons from review" in the podcast-episode SKILL.md (content-machine/.claude/skills/podcast-episode/SKILL.md)

The Mini could not edit that file (sensitive path, edit refused on 2026-12-17). Paste these in: the first right after the
"Where the spoken-word captions sit" paragraph (after "...clear of her eyes and mouth."), the second as its own paragraph below it.

Measure the mouth on EVERY guest episode, not only when she complains: "I'd like the captions lower so they're
not covering Tom's mouth on all these" (Dec 17, Tom Ferrero, a webcam guest framed large; the default
`caption_y` 1400 put the words on his mouth in all 13 Shorts, his mouth corners sitting at 1330 to 1415 at the
99th percentile). So step 5 always includes the YuNet measure (`caption_y` per clip), the full-size frames at
each clip's lowest mouth moment, and the cover's headline block checked against the mouth too. A co-host's clip
(Jon's) gets the same measure; his face sat higher, so his `caption_y` came out lower than the default.
A cover's line under the headline names the person on that cover: "with Jon Jouvenaux of VibraWaste" on Jon's
clip, not the guest ("it says with Tom Ferrero of NAWT over Jon's face", Dec 17). A clip's own `cover_with`
overrides the recipe's (video-machine shorts.covers).

**Disposal context on a Septage Disposal Crisis episode** (Dec 17, Tom Ferrero: "I'd like the captions to
mention disposal since a lot of these don't have that context so you're not sure what they mean"). A Short
that says "A fee up 33% overnight", "$0.05 to $0.10 in 23 years", "Hitting it was $1" or "I love the
centrifuge" means nothing to someone scrolling past. On every Short of a series episode, the on-screen
headline, the YouTube Short title and the first line of each network's caption must carry the disposal
context: name septage disposal, the dump, the dump fee or the septage plant, with facts only from the
transcript. Do this when the clips are first written, not after review. Examples that passed: "Dump fees can
jump 33% overnight", "My plant's dump fee: 5 cents to 10 cents", "Plant won't take septage? Pretreat it".
