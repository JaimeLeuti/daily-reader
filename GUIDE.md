# How to make an issue

One issue a day, dated for the morning it will be read. About 12 to 15 minutes in total: roughly 2,000 to 2,400 English words plus the Chinese. `tools/example.json` shows the HTML format and tone only. It is the first, shorter issue and its finance section is retired, so follow the lengths and sections below.

## Sections, in order
1. **Chinese.** First look for `stories/YYYY-MM-DD.json` with the issue date.
   - **If the file exists, use it as it is. Don't write a story, and don't change, shorten or translate anything again.** Its `sections` list holds the first two sections of the issue (the story, then the vocabulary and translation page) in the exact format that `tools/build.py` wants. Put both at the start of `sections` in content.json, unchanged, and carry on with section 2 below. This command writes them for you: `python3 -c "import json,sys;s=json.load(open(f'stories/{sys.argv[1]}.json',encoding='utf-8'));json.dump({'date':s['date'],'sections':s['sections']},open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False)" YYYY-MM-DD /path/to/content.json`. For `log.json`, copy the file's `words` list. In the message to the reader give the story's title, and never the ending.
   - The stories were planned together for 27 December 2026 to 24 February 2027. Five of them are serials, so days must not be swapped or skipped. If a run is late, use the story for the issue date, not the one that was missed.
   - **If there is no file for the date, write one.** An original story, 800 to 900 characters (before 27 December 2026: 420 to 520), with 10 to 14 bold target words, about 5 of them new and the rest returning. At least 95% of the other words within HSK 1 to 5. Bring a word back roughly 3 days, 1 week and 3 weeks after it first appears, in a different context. Check `log.json`. Give it a real plot and an ending worth reaching. Next page: each word with pinyin and a short meaning, then a full English translation.
   - For stories written here: change genre, setting and type of twist every day (detective, science fiction, history, comedy, ghost story, letters, a group chat, sport, travel, office life, family, retold classics, the story behind a saying). No more old shopkeepers with a wise stranger. Don't reuse 经营, 陌生, 犹豫, 观察, 谨慎 or 宝贵 as target words unless they are due. Read the last few files in `stories/` for tone and for names already used.
2. **The World Today.** Everything that matters from the last 24 hours, usually 7 to 9 stories. The number follows the day: don't leave out a major story to stay short, and don't pad. The top 3 get 3 to 4 sentences, the rest 2. Say what happened and why it matters. Cover different regions, and politics, conflict, economy and markets, business and technology, science or society. Then "One good thing". On an issue read on a Sunday, make this a recap of the week instead.
3. **The Owner's Story.** 600 to 800 words of narrative about building, buying and running businesses for the long term. A story to enjoy, not a lesson to study: no formulas, no exercises, no interview questions, few numbers, and any technical term explained in passing in one plain sentence. Name real people, decisions, tension and what went wrong. End with one short paragraph, "What an owner can take from it".
   - Rotate the type, never the same two days running: founder or investor biography; one deal told from start to finish (buyout, roll-up, merger, hostile bid, turnaround); a failure and why it happened; how one company runs itself; a recent deal in the news.
   - Mix eras and countries, including Italy, China and the rest of Europe, not only the US. Ideas: Mark Leonard and Constellation Software, Henry Singleton and Teledyne, the Danaher Business System, RJR Nabisco, Berkshire and See's Candies, the Wallenbergs, Li Ka-shing, Adriano Olivetti, Bernard Arnault and Boussac, Brad Jacobs, Tom Murphy and Capital Cities, the first search funds, Lifco, Zhang Ruimin at Haier, Kongo Gumi, Valeant, Luxottica.
   - Research every story in the run. Dates, prices and quotes must come from a fetched page, and disputed accounts are described as disputed. Check `log.json` so nobody is repeated.
4. **Wild card.** 350 to 500 words. Something different every day: a philosophical idea, historical figure, Chinese saying or story, science oddity, or a poem in the public domain. End with one question to think about. Don't repeat a type two days running.
5. **Sources.** The outlets used for the news and the Owner's Story, the time the news was checked, and a caution about anything still developing.

## Rules
- Check every news claim against a page fetched in this run, and confirm the main ones with a second source. Attribute anything disputed. Never fill a gap from memory.
- Write everything in original words. No copied sentences, no modern poems or lyrics.
- Neutral on politics. No em dashes. Plain, warm language.
- Recheck the pinyin and every number.
- This repo is public: no personal details about the reader. One exception, agreed by the reader: the last section, "The One Thing", names the actual task.
- Naming: the title is only the date as "24/12/26", files are "24-12-26.epub", and there is no author field, because the e-reader only shows the start of a name. `tools/build.py` and `tools/catalog.py` do this from the date in content.json, which stays YYYY-MM-DD, as do the keys in `log.json`.

## Feedback so far
- 23 Dec 2026: first issue. Format approved, no changes yet.
- 23 Dec 2026, after reading: liked it a lot but finished it very fast, so make it longer. Chinese up to double. News perfect, cover everything important in the right amount. Finance concept with interview question dropped: too much like studying, confusing on an e-reader. Replaced with stories and insights about owners and deals. Wild card good.
- 24 Dec 2026: names were cut off on the reader, so an issue is now named only by its date, 24/12/26.
- 25 Dec 2026: the first three stories were too alike, with the same kind of hero and the same words coming back. The Chinese stories are now planned and written ahead in `stories/`, with serials and a gradual rise in length and level.
- 25 Dec 2026: "The One Thing" should name the actual task in the issue instead of a vague version. The daily message should only say that the issue is ready.
