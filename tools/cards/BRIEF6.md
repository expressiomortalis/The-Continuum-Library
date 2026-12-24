# Links, third round: The Continuum Library

First read /home/claude/data/r2/cards/BRIEF3.md: what counts as a link, the sources rules, the output format and the limits all apply. What is different:
- NO WEB AT ALL this time: no WebSearch, no WebFetch, no browser. Work only from the source pages already saved here (the leads and page.py). This keeps the cost low.
- Your events have no link or only one so far. The leads are new: none of them was judged before, and pairs already linked are left out. Most leads are only
  mentions (a list, a menu, a reading tip): skip those quickly.
- For each event also spend a moment thinking: what did it use, need or answer, and what later used, needed or answered it? If something clear comes to mind, find that
  event with  grep -iE "word|word" /home/claude/data/r2/cards/all_events.txt  (never print the whole file: it is very long) and look for a supporting passage with
  python3 /home/claude/data/r2/page.py EVENT-ID word word   (either of the two events). No passage, no link.
  Do several searches in one command, for several events at once. About 3 commands per 10 events is plenty: do not dig long for one event.
- python3 /home/claude/data/r2/cards/have.py ID ID ...  shows the links events already have, so that you do not repeat one.
- Broad but true links are welcome when the passage supports them: a tool or material it really needed, the state, war, law or book it came out of or answered.
  Still not links: same topic, same person, same place, similar idea, "also important". At most 3 per event. No link is a good answer: expect one for a third of the events or so.
- "why": at most 15 words, one plain sentence in simple English that says how the later one used, needed or answered the earlier one, and only what the passage supports.
Write links_L_NN.json for each set as soon as it is done, before you open the next set. Work through your sets in order.
