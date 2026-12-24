# Brief for new events: The Continuum Library

First read /home/claude/data/r2/cards/BRIEF2.md: its rules for notes, sources, titles, people, links and limits all apply. What is different here:
- These events are NEW. todo_N_NN.json gives for each one a temporary id (NEW-0001 ...), the branch, a suggested title, people, year, and a "hint". Nothing in it is
  checked: title, people, year and scale are suggestions from memory. Make them fit what your sources say.
- There is no saved text. Use WebSearch, then open 1 or 2 good pages (WebFetch, only addresses a search result or an opened page gave you).
- If all_events.txt already has the same event, verdict "problem" with the ID in "comment", and go on.
- If the date is approximate or debated, choose the best-supported year and end the note with "Approximate date." or say what is debated.
- Links: these events join a web, so look for 1 to 3 real links each to events in /home/claude/data/r2/cards/all_events.txt, or to another NEW event (use its NEW id):
  one event directly used, needed or responded to the other. The earlier event is "from". At most 15 words of reason, with the page that supports it. None is fine.
- Contested topics (religion, Indigenous rights, war, objects taken by colonial powers): neutral words, only what the source says.

Output: /home/claude/data/r2/cards/done_N_NN.json, one JSON array, same order, one object per event:
{"id":"NEW-0001","branch":"...","verdict":"ok|fixed|problem","title","figures","year","scale","note","sources":["https://..."],"links":[{"from","to","why","source"}],"comment"}
"year" is a number as a string; "scale" is one of: CE, BCE, Thousand years ago, Million years ago, Billion years ago. Save after every 5 events.
Final reply: under 120 words: how many ok / fixed / problem, what you changed, and doubts.

## To avoid getting stuck
Some WebFetch calls wait for the approval of the user, who is away, and then you are blocked. So: open only addresses copied exactly from a WebSearch result.
If WebFetch answers that the page redirects to another address, do NOT open that address: take another search result. Do not open PDFs. Save after every 3 events.
