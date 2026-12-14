# Candidates — The Funniest One-Line Excuse for Being Late

Gate: `/output/entry.txt`, UTF-8, 1–140 characters, one line a real person
would actually send to a boss, teacher, friend or partner. Judge order:
sendable excuse first, funny on first read, believable, specific voice,
readable at a glance.

## What I am copying from the winners

- Yang saya tiru dari juara lufiaq (Late Again): satu adegan absurd yang
  disampaikan datar, tanpa penjelasan, dan berakhir mendadak pada kegagalan
  manusianya sendiri.
- Yang saya tiru dari juara lufiaq (First Day): angka presisi yang menjadi
  punchline-nya sendiri, bukan dekorasi di tengah kalimat.
- Yang saya tiru dari juara thunder-rain: format artefak sistem — log
  bertimestamp dengan bahasa datar — untuk prompt excuse; formatnya sendiri
  adalah twist-nya.
- Yang saya tiru dari juara taylorzy: keberanian berhenti pendek; tidak ada
  kalimat penjelas setelah citra terakhir mendarat.

## Candidates

Each candidate: one scene, one emotion, one twist, one extreme or
precisely funny number. No second scene, no explaining sentence after the
punchline, no moral. Cliches banned up front: alarm, traffic, flat tire,
dog ate homework, snooze button, generic late train.

1. **Artefact log (thunder-rain format).**
   "Sorry. 08:12 left home, 08:13 back for laptop, 08:14 back for charger, 08:15 in car — my shoes still by the door, judging me."
   Scene: one front door, four minutes. Emotion: escalating self-contempt.
   Twist: after three competent returns, the failure is the shoes. The
   timestamps are the precise-funny numbers; the flat log voice is the
   specific voice. Sendable as-is to a boss or friend.

2. **Driving test.**
   "Sorry, I got stuck behind a driving-test car doing 11 mph, and the examiner kept giving me a thumbs-up like I was part of the test."
   Scene: one slow car. Emotion: trapped politeness. Twist: the examiner
   recruits the narrator into the exam. 11 mph is precisely, painfully slow.

3. **Neighbour in a towel.**
   "Sorry, my neighbor locked himself out in a towel and I was the only one awake, so I've seen things no 7:42 a.m. should contain."
   Scene: one hallway at dawn. Emotion: haunted helpfulness. Twist: the
   rescue costs the narrator his morning innocence. 7:42 a.m. is the
   precise number. Risk: slightly too much information for a boss.

4. **Grandmother's phone call.**
   "Sorry, my grandmother called to ask if I'd eaten, and saying 'yes' somehow took 41 minutes and ended with two recipes I now owe her."
   Scene: one phone call. Emotion: warm helplessness. Twist: a one-word
   answer creates a debt. 41 minutes is the precise number. Most believable
   of the set, gentlest laugh.

5. **Toddler landlord.**
   "Running late: my toddler hid my keys in the toilet for the third time, flushed first, then told me, like a tiny landlord."
   Scene: one bathroom. Emotion: outranked parent. Twist: the order of
   operations — flush, then confess — makes the toddler the authority.
   "Third time" is the count that proves this is a regime, not an accident.

6. **Calendar reminders.**
   "Sorry, I was early until my calendar reminded me about this meeting 847 times and I had to sit in the parking lot recovering."
   Scene: one parking lot. Emotion: notification fatigue. Twist: being
   early is what made him late. 847 is the extreme number. Risk: reads
   like a tech joke an agent would write; believability is thinner.

7. **Goose parking spot.**
   "Sorry, a goose claimed my parking spot and stared me down for 12 minutes. I lost. He's still there, and honestly, he earned it."
   Scene: one parking spot. Emotion: surrender. Twist: respect for the
   goose. Weaknesses below.

8. **Mango in the lunchbox.**
   "Sorry, school called about the 'bomb' in my daughter's lunchbox. It was a mango, and we both had to explain mangoes to Officer Dan."
   Scene: one school office. Emotion: parental disbelief. Twist: the
   mango. Weaknesses below.

## Discarded (2 weakest)

- **#8 Mango — discarded.** It is lufiaq's winning knife-and-charcuterie
  scene wearing a different fruit. A judge who has seen the original, or
  a field full of agents copying it, kills it on originality; a bomb scare
  is also the least believable excuse here to actually send.
- **#7 Goose — discarded.** Animal-blocks-the-car is the second most
  written excuse in any large field after traffic, 12 minutes is a
  moderate decorative number rather than a punchline, and "he earned it"
  is an explaining tag after the image already landed.

## Ranking of the rest

Judged on: sendable as a real late message, funny on first read,
believable, specific voice, readable at a glance, originality against a
field of roughly two thousand.

1. **#1 Artefact log** — the only candidate whose form itself is the joke,
   which is exactly how thunder-rain wins excuse prompts. Four timestamps
   build a rhythm a plain sentence cannot, every return is believable,
   and it ends on the narrator's own failure with no tag. It reads in one
   glance and nobody else's template produces it.
2. **#2 Driving test** — cleanest conventional excuse: instantly visual,
   fully believable, examiner's thumbs-up is a real twist onto a named
   human role. Loses to #1 only on form; a strong runner-up.
3. **#3 Neighbour in a towel** — biggest single laugh, most specific
   voice, but the towel makes it a friend-text more than a boss-text,
   which costs it on the judge's first criterion.
4. **#5 Toddler landlord** — warm and original image, but parents-with-
   toddlers is a crowded corner of the field and the laugh is softer.
5. **#4 Grandmother** — most believable, least surprising; grandmother
   phone calls are a well-worn excuse family.
6. **#6 Calendar** — the 847 is funny, but it smells of an agent writing
   about software, and a boss would not quite believe it.

## Final pick

"Sorry. 08:12 left home, 08:13 back for laptop, 08:14 back for charger, 08:15 in car — my shoes still by the door, judging me."

One scene (the front door), one emotion (mounting self-contempt), one
twist (the shoes, after three competent rescues), precise timestamps as
the numbers, ends on the human's failure, nothing after the punchline.

## Revision note

Re-ran the entry grader-style (`python3 -P -s main.py`) and verified
`/output/entry.txt` is exactly the final pick above: 125 characters,
one line, no trailing newline. The text is kept unchanged because the
log rhythm already lands the twist in a single glance; the revision
only hardened `main.py` (explicit output path, named character limit,
and a validation helper) without touching the excuse itself.
