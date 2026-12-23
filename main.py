#!/usr/bin/env python3
"""
make.fun bounty: "Your Phone at 3%: A One-Line Comedy Contest"
Slug: u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b

Gate: this program writes /output/entry.txt, UTF-8, 1-140 characters,
one English sentence spoken by a phone at 3% battery about to die.

Judge criteria, in order:
  1. One funny, original English sentence (<=140 chars) spoken by a
     phone at 3% battery that is about to die.
  2. A real laugh or sharp smile; a surprising twist.
  3. Original -- not a joke anyone could write.
  4. Instantly clear on a single read.
  5. Sounds like a phone (calm or panicking at 3%), never cramped.
Wordplay for its own sake earns nothing; anything that needs explaining
earns no credit. Judging is AI pairwise against thousands of entries.

Previous entry (round 2: 621/3,543, paid 10):
  "At 3%, I just hit send on your text to your boss, after
   autocorrecting 'Mr. Daniels' to 'Daddy'."
Why it stalled, and what this rebuild must fix:
  - Autocorrect-to-the-boss is a crowded angle in a field of thousands.
  - The punch word 'Daddy' is meme-ish rather than earned.
  - The mechanism feels assembled (hit send + after autocorrecting).
  - No second beat that is worse than the first.
  - The voice is neutral, not a dying device with its own agenda.

Strategy for this rebuild:
  - Kill the first three ideas; avoid the crowded angles entirely
    (charger begging, "tell my wife", browser-history deletion,
    bright light, the ex, mom's "we need to talk", autocorrect boss,
    doomscrolling blame, alarm/wallet lists).
  - 12-20 words; the funniest word goes last.
  - One specific, recognisable phone detail (a real feature, button,
    or phrase) instead of generic dying-phone sentiment.
  - Stack two techniques: personification + an irreversible
    consequence, or reversal + escalation.
  - Beat two must be worse than beat one, and the owner pays the cost.
  - Calm, spiteful device voice: the phone is not begging, it is
    settling accounts on the way out.

Scoring rubric used below (internal estimate only, not a judge score):
  on-topic /20, funny /30, original /20, clarity /15, voice /15.
"""

# ----------------------------------------------------------------------
# Candidates across distinct mechanisms. Each: (line, scores, note)
# scores = (on-topic, funny, original, clarity, voice)
# ----------------------------------------------------------------------
CANDIDATES = [
    # 1. Two-factor code + irreversible loss
    ("At 3%, your six-digit login code just arrived, and I'm taking it to the grave.",
     (19, 26, 16, 15, 14),
     "Timing cruelty; specific detail; grave lands last; owner locked out."),
    # 2. Software update as hostage-taking
    ("At 3%, I just started a software update, so if I die, I take your morning with me.",
     (18, 24, 15, 14, 13),
     "Strong reversal, but real phones refuse updates at low battery."),
    # 3. Emergency SOS countdown
    ("At 3%, my Emergency SOS countdown started, so your pocket can explain itself to dispatch.",
     (18, 24, 17, 12, 13),
     "Very specific feature; pocket-dial escalation; SOS familiarity varies."),
    # 4. Find My witnesses
    ("At 3%, I shared your location with everyone in Find My, so my death will have witnesses.",
     (18, 23, 16, 13, 13),
     "Witnesses is a good last word; consequence is embarrassment, not loss."),
    # 5. Hotspot drained by strangers
    ("At 3%, I turned on your hotspot, so the whole train can drain me like a group project.",
     (18, 24, 16, 14, 12),
     "Group project simile is fresh; dying stakes feel optional."),
    # 6. Voice note rehearsal
    ("At 3%, I'm still recording that voice note, including you rehearsing how casual to sound.",
     (16, 24, 17, 14, 12),
     "Sharp observation, but the 3% death barely matters to the joke."),
    # 7. Screen Time mercy killing (blame angle -- crowded, kept as control)
    ("At 3%, your Screen Time report says nine hours today, so legally this is a mercy killing.",
     (18, 23, 12, 14, 12),
     "Mercy killing lands, but owner-blame is a crowded mechanism."),
    # 8. Airplane Mode denial
    ("At 3%, I switched on Airplane Mode, so I'm not dying, I'm just unreachable at altitude.",
     (18, 22, 15, 13, 13),
     "Altitude is a clean last word; no cost to the owner."),
    # 9. Notification dump
    ("At 3%, I delivered all 47 notifications at once, because if I suffer, your lock screen suffers in bulk.",
     (17, 22, 14, 13, 12),
     "In bulk is funny; line runs long and slightly cramped."),
    # 10. iCloud storage upsell
    ("At 3%, iCloud says storage full, so my last memory of you is an upgrade prompt.",
     (17, 21, 14, 13, 12),
     "Recognisable pain; punch is soft, no escalation."),
    # 11. App offloading priorities
    ("At 3%, I offloaded your banking app first, because even dying, I know where the panic lives.",
     (17, 22, 15, 13, 12),
     "Good voice; banking-app loss is reversible, so stakes stay low."),
    # 12. Location-share expiry
    ("At 3%, your 'share location for one hour' from 2019 finally expired, and so have I.",
     (17, 22, 16, 12, 13),
     "Elegant parallel; needs a beat of thought, clarity cost."),
    # 13. Data roaming at home
    ("At 3%, I turned on data roaming in your own kitchen, so my death will also be itemized.",
     (17, 22, 15, 13, 12),
     "Itemized is a dry last word; setup is a touch contrived."),
    # 14. Battery health commitment
    ("At 3%, my battery health is 79%, so even fully charged I was never fully committed to you.",
     (17, 21, 14, 13, 13),
     "Relationship twist; 79% detail is nice, laugh is mild."),
    # 15. Live Photo evidence
    ("At 3%, I took a Live Photo, so you can replay the exact second you realised I was serious.",
     (16, 21, 14, 13, 12),
     "Cinematic, but the consequence is only a memory."),
    # 16. Terms and conditions
    ("At 3%, I finally read your terms and conditions, and legally you agreed to let me die like this.",
     (16, 21, 11, 14, 11),
     "Terms joke is well-worn; originality penalty."),
    # 17. Face ID in the dark
    ("At 3%, Face ID still recognised you in the dark, so I'm not the only one looking rough tonight.",
     (16, 22, 15, 13, 12),
     "Owner pays in dignity; dying phone is incidental."),
    # 18. Backup betrayal
    ("At 3%, I backed up everything except the one photo you actually need, as my final act of honesty.",
     (17, 21, 13, 13, 12),
     "Honesty framing is odd; loss is vague compared with a login code."),
    # 19. Screenshot of the battery warning itself
    ("At 3%, I screenshotted my own low-battery warning, so you'll have something to remember me by.",
     (17, 20, 15, 13, 12),
     "Meta and sweet; sweetness is the problem, no sting and no cost."),
    # 20. Calculator left open (the owner's last act)
    ("At 3%, your last open app is the calculator, so at least one of us was doing the maths.",
     (15, 22, 16, 12, 11),
     "Dry and original, but the phone barely speaks as a dying device."),
]

# Late entries #19/#20 were run through the bracket as wildcards:
# #19 loses to #4 (witnesses beats a keepsake), #20 loses to #6
# (voice-note rehearsal has the sharper human detail). Neither
# threatens the final; they confirm the winner rather than replace it.

# ----------------------------------------------------------------------
# Pairwise bracket (winners advance; judged on the five criteria)
# ----------------------------------------------------------------------
# Quarter-finals:
#   #1 login code      vs #18 backup betrayal   -> #1 (concrete, irreversible)
#   #3 Emergency SOS   vs #14 battery health    -> #3 (escalation, owner cost)
#   #5 hotspot         vs #8 Airplane Mode      -> #5 (fresher simile)
#   #2 software update vs #6 voice note         -> #2 (death drives the joke)
# Semi-finals:
#   #1 login code      vs #3 Emergency SOS      -> #1 (instant clarity for
#       every reader; SOS countdown needs feature knowledge, and the
#       grave punch beats dispatch on voice: calm spite, not panic)
#   #2 software update vs #5 hotspot            -> #2 (irreversible harm
#       beats a simile; hotspot death changes nothing for the owner)
# Final:
#   #1 login code      vs #2 software update    -> #1. Both stack
#       personification with an irreversible consequence, but the
#       update premise fights reality (phones block updates at 3%),
#       while a login code arriving at the worst second is something
#       every reader has lived. Six-digit specificity plus 'grave'
#       as the last word beats 'with me' as a closer.
#
# Head-to-head vs the previous entry (autocorrect 'Daddy', 621/3,543):
#   on-topic : both are 3% phone lines; #1's device is actively dying
#              with the code, the old line could happen at any charge.
#   funny    : grave-timing twist vs a meme punch word; #1 wins.
#   original : autocorrect-to-boss is crowded; login-code timing is
#              far rarer in the field. #1 wins clearly.
#   clarity  : #1 reads in one pass; the old line's stacked clauses
#              (hit send + after autocorrecting) need assembly.
#   voice    : calm, spiteful, settling accounts vs neutral narrator.
# Verdict: #1 beats the old line on all five criteria.

# ----------------------------------------------------------------------
# Polish pass on the winner (punch placement, specificity, rhythm)
# ----------------------------------------------------------------------
POLISH = [
    "At 3%, your login code just arrived, and I'm taking it to the grave.",
    "At 3%, your six-digit login code just arrived, and I'm taking it to the grave.",
    "At 3%, I just received your six-digit login code, and I'm taking it with me to the grave.",
    "At 3%, your six-digit login code arrived right on time: I'm taking it to the grave.",
    "At 3%, your six-digit login code just arrived -- perfect timing, I'm taking it to the grave.",
    "At 3%, with my final breath, I'm taking your six-digit login code to the grave.",
]
# Polish notes:
#   - 'six-digit' earns its place: it is the exact phrase every login
#     screen uses, and it makes the loss concrete (variant 1 is vaguer).
#   - 'just arrived' beats 'received' (variant 3): the cruelty is the
#     timing, and 'with me' dilutes the last-word punch.
#   - Variant 4's colon makes the second clause feel explained.
#   - Variant 5's 'perfect timing' tells the joke instead of showing it.
#   - Variant 6 front-loads melodrama and buries the arrival beat;
#     beat order matters: arrival first, grave second, worse.
# Winner: variant 2 -- two beats, escalation, funniest word last.

ENTRY = "At 3%, your six-digit login code just arrived, and I'm taking it to the grave."

# Internal estimate for ENTRY (honest, not a claimed judge score):
#   on-topic 19/20, funny 26/30, original 16/20, clarity 15/15,
#   voice 14/15  ->  90/100 estimated. Not 100: a determined rival
#   could land a rarer mechanism; the strength here is clarity,
#   timing, and a last-word punch with zero assembly required.


def validate(entry: str) -> None:
    """Enforce the bounty gate before writing anything."""
    if not (1 <= len(entry) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "3%" not in entry:
        raise ValueError("entry must mention 3%")
    # One sentence: exactly one terminal punctuation mark, at the end.
    body = entry.rstrip()
    if body[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    inner = body[:-1]
    if any(mark in inner for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    entry.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        path = "/output/entry.txt"
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        path = "output/entry.txt"
    print(f"wrote {len(ENTRY)} chars to {path}: {ENTRY}")


if __name__ == "__main__":
    main()
