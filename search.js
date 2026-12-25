// The search: finds events even when a word is misspelt or a related word is used.
// It all runs on the page itself. index.html calls makeSearch() once and draws the results.
"use strict";

// Words that mean (nearly) the same. A search for one also finds the others, further down the list.
// One line for each group, commas between the words. Add a line here to teach the search something new.
const RELATED_WORDS = `
invent, invention, inventor, create, creation, devise, build, make, develop
discover, discovery, find, identify, detect, detection, observe
begin, start, origin, birth, dawn, first, earliest, emerge
found, founding, establish, establishment, set up
end, fall, collapse, decline
old, ancient, early
war, battle, conflict, invasion, conquest, siege
army, military, soldier, troop
peace, treaty, truce, armistice
revolution, uprising, revolt, rebellion, mutiny
independence, independent, freedom, liberation
slavery, slave, enslaved, abolition
king, queen, emperor, monarch, ruler, sultan, pharaoh, dynasty
empire, kingdom, realm
government, state, parliament, congress
president, prime minister, leader
vote, voting, voter, election, suffrage, ballot
law, legal, legislation, constitution, statute
human rights, civil rights, equality
ww1, wwi, first world war, world war 1, world war i, world war one, great war
ww2, wwii, second world war, world war 2, world war ii, world war two
nuke, atom bomb, atomic bomb, nuclear bomb, nuclear weapon, hiroshima
usa, us, america, american, united states
uk, britain, british, england, english, united kingdom
india, indian, bharat, hindustan
ussr, soviet, soviet union, russia, russian
un, united nations
eu, european union
ai, artificial intelligence, machine learning, neural network, chatbot, deep learning
ml, machine learning
llm, language model, chatgpt, chatbot
computer, pc, laptop, computing, calculator
internet, web, world wide web, online, www, arpanet
website, web page, web
phone, telephone, mobile, smartphone, cellphone, iphone
chip, microchip, integrated circuit, transistor, microprocessor, semiconductor
code, coding, programming, program, software
app, application, software
hack, hacking, cyberattack, worm
encryption, cryptography, cipher, code breaking
email, e mail, message
social media, facebook, twitter, instagram, social network
robot, robotics, automation
film, movie, cinema, motion picture
tv, television, broadcast
photo, photograph, photography, picture, camera
newspaper, press, journalism, news
book, novel, printing, literature
write, writing, script, alphabet
poem, poetry, verse, epic
story, tale, myth, legend
play, drama, theatre
song, music, melody, tune
singing, vocal, choir, opera
paint, painting, picture, mural, fresco
sculpture, statue, carving
building, architecture, tower, skyscraper
pyramid, tomb, burial, grave
church, cathedral, basilica
temple, shrine, mosque
bridge, viaduct
house, home, settlement, village
city, town, urban
car, automobile, motor car, vehicle
plane, airplane, aeroplane, aircraft, flight, flying, wright
train, railway, railroad, locomotive
ship, boat, canoe, sailing, voyage
bike, bicycle, cycle
road, highway, street
rocket, spaceship, spacecraft, space flight, missile
satellite, sputnik, orbit
moon landing, apollo, moon
space, outer space, cosmos, universe, astronomy
star, stellar, sun
galaxy, milky way, andromeda
planet, solar system
black hole, event horizon, singularity
big bang, origin of the universe, cosmic background
alien, extraterrestrial, exoplanet, life beyond earth
telescope, observatory
gravity, gravitation, gravitational
relativity, spacetime, einstein
quantum, quanta
atom, atomic, nucleus
particle, electron, proton, neutron, quark, boson
light, optics, laser
bulb, light bulb, lamp, lighting
electricity, electric, electrical, current, battery
magnet, magnetic, magnetism, compass
heat, thermodynamics, temperature
energy, power
motion, movement, mechanics
force, newton
speed, velocity
sound, acoustics
radiation, radioactivity, radioactive, x ray
engine, motor, steam engine
electric motor, generator, dynamo
chemical, chemistry, compound
element, periodic table
metal, iron, steel, copper, bronze
plastic, polymer
explosive, dynamite, gunpowder
fertiliser, fertilizer, ammonia
acid, base, ph
maths, math, mathematics, mathematical
number, numeral, digit
zero, nought, nothing
count, counting, tally
add, addition, sum, plus, arithmetic
subtract, subtraction, minus, arithmetic
multiply, multiplication, times table, arithmetic
divide, division, arithmetic
geometry, shape, triangle
pythagoras, right triangle, pythagorean
calculus, derivative, integral, differentiation, integration
algebra, equation
probability, chance, statistics, odds
prime, prime number
proof, theorem, prove
graph, network
infinity, infinite, set theory
pi, circle
biology, living thing
evolution, natural selection, darwin, origin of species
gene, genetic, genetics, heredity, inheritance
dna, double helix, genome, genetic code
gene editing, crispr, genetic engineering
cell, cellular
microbe, germ, bacteria, bacterium, microorganism
virus, viral
animal, creature, species
plant, botany, photosynthesis
dinosaur, fossil, extinction
human, humans, homo sapiens, people, mankind
ancestor, hominin, fossil
farming, agriculture, crop, domestication, farm
food, cooking, eating, diet, nutrition
fire, hearth
tool, stone tool, axe
wheel, cart, chariot
clothes, clothing, textile, weaving, cloth
pottery, ceramic, clay
doctor, physician, medicine, medical
nurse, nursing
hospital, clinic
disease, illness, sickness, epidemic, infection
plague, black death
pandemic, epidemic, covid, coronavirus, influenza
covid, coronavirus, sars cov 2, mrna
flu, influenza
vaccine, vaccination, inoculation, immunisation, jab
antibiotic, penicillin
drug, medicine, medication, pharmaceutical
surgery, surgical, operation, transplant
anaesthetic, anesthesia, anaesthesia, ether, painkiller
cancer, tumour, tumor
heart, cardiac
brain, neuroscience, neuron, nerve, nervous
aids, hiv
diabetes, insulin
birth control, contraceptive, pill
mind, psychology, mental, consciousness, behaviour
therapy, psychotherapy, psychoanalysis
memory, remembering, forgetting
learning, conditioning
intelligence, iq
dream, sleep, freud
emotion, feeling
philosophy, philosopher, thinking, thought
ethics, moral, morality
logic, reasoning, syllogism
knowledge, epistemology
existence, being, metaphysics, existentialism
god, deity, religion
religion, faith, belief
christianity, christian, jesus, church, bible
islam, muslim, quran, koran, muhammad
hinduism, hindu, veda, vedic
buddhism, buddhist, buddha
judaism, jewish, torah
sikhism, sikh, guru nanak
bible, gospel, scripture
money, currency, coin, coinage, cash, banknote
bank, banking, finance
stock market, stock exchange, shares, stocks
crash, financial crisis, depression, recession
crypto, bitcoin, blockchain, cryptocurrency
economy, economic, economics
business, company, corporation
trade, commerce, merchant
tax, taxation
price, inflation, cost
work, labour, worker, job
trade union, strike, labour movement
shop, store, supermarket, retail
advert, advertising, advertisement
factory, industry, industrial revolution, manufacturing
earth, world, globe
geology, rock, plate tectonics
continent, continental drift, plate tectonics
earthquake, seismic, tremor
volcano, eruption, volcanic
weather, meteorology, forecast
climate change, global warming, greenhouse, carbon dioxide, climate
ozone, ozone hole
ice age, glacier, glaciation
ocean, sea, marine
river, water
map, mapping, cartography, atlas
explorer, exploration, expedition, voyage
everest, mountain
columbus, new world, americas
navigation, gps, longitude
school, education, teaching, university
teacher, teaching
student, pupil
university, college, academy
exam, test, examination
library, books
literacy, reading
children, child, kid
woman, women, female, girl
gender, sex, women
black people, segregation, apartheid, racism
sport, sports, athletics
football, soccer, fifa, world cup
cricket, test match, ipl
olympics, olympic games, olympic
running, marathon, race
chess, board game
game, games, video game
clock, watch, timekeeping, time
calendar, date, year
measure, measurement, unit, metre
language, tongue, speech, linguistics
word, dictionary, vocabulary
translate, translation, rosetta
sign language, deaf
greek, greece, athens
roman, rome
egypt, egyptian, pharaoh, nile
china, chinese
japan, japanese
iraq, mesopotamia, babylon, babylonian, sumer, sumerian
persia, persian, iran
indus valley, harappa, harappan, mohenjo daro
maya, mayan, aztec, inca
viking, norse
gandhi, satyagraha, salt march
raman, raman effect, scattering
kill, assassination, murder, death
holocaust, genocide, auschwitz
nazi, hitler, third reich
communism, communist, marx, marxism, socialism
capitalism, adam smith, free market
democracy, democratic, republic
terrorism, terrorist, 9 11
spy, espionage, surveillance
environment, conservation, nature, pollution
solar power, solar cell, solar panel, renewable energy
wind power, wind turbine
nuclear power, reactor, nuclear energy
oil, petroleum, petrol
gold, silver
glass, lens
paper, papyrus, parchment
3d printing, additive manufacturing
virtual reality, vr
streaming, netflix, spotify, youtube
google, search engine
`.trim().split("\n").map((line) => line.split(",").map((words) => words.trim()));

// Little words that say nothing about what is being looked for ("who invented the telephone")
const SMALL_WORDS = new Set(("a an the of in on at to for by from and or with is are was were be did do does has have had " +
  "who what when where why how which that this it its as about into").split(" "));

// Words that help when they fit, but that an event need not have when the other words fit ("invention of the telephone")
const HELPING_WORDS = new Set(("invent invented inventor inventors invention inventing discover discovered discovery discoverer " +
  "find found create created creator make made maker first famous history story date year happened happen happens event").split(" "));

function makeSearch(events, simplify) {
  // One spelling for words that Britain and America spell differently
  const oneSpelling = (text) => simplify(text)
    .replace(/[’']/g, "").replace(/[^\p{L}\p{N}]+/gu, " ")
    .replace(/(col|behavi|lab|hon|neighb|hum|tum|fav|arm|harb)our/g, "$1or")
    .replace(/\b(cent|theat|fib|lit|met)re/g, "$1er").replace(/([a-z]{3})is(e|ed|es|ing|er|ers|ation|ations)\b/g, "$1iz$2")
    .replace(/([a-z]{3})yse/g, "$1yze").replace(/(an|h|pal|enc?ycl|c)ae/g, "$1e").replace(/aluminium/g, "aluminum")
    .replace(/programme\b/g, "program").replace(/sulph/g, "sulf").trim();
  const wordsOf = (text) => { const t = oneSpelling(text); return t ? t.split(" ") : []; };

  // A word without its ending, so that "theories" finds "theory" and "painted" finds "painting"
  const roots = new Map();
  function root(word) {
    let r = roots.get(word);
    if (r !== undefined) return r;
    r = word;
    if (r.length > 4 && r.endsWith("ies")) r = r.slice(0, -3) + "y";
    else if (r.length > 4 && /(ch|sh|ss|x|zz)es$/.test(r)) r = r.slice(0, -2);
    else if (r.length > 3 && /[^sui]s$/.test(r)) r = r.slice(0, -1);
    if (r.length > 5 && r.endsWith("ing")) r = r.slice(0, -3);
    else if (r.length > 4 && r.endsWith("ied")) r = r.slice(0, -3) + "y";
    else if (r.length > 4 && r.endsWith("ed")) r = r.slice(0, -2);
    if (r !== word && r.length > 3 && /([bdgmnprt])\1$/.test(r)) r = r.slice(0, -1);
    if (r.length > 5 && r.endsWith("e")) r = r.slice(0, -1);
    roots.set(word, r);
    return r;
  }

  // Everything an event can be found by, prepared once
  let entries = null, known = null, related = null, longest = 1;
  function prepare() {
    known = new Map();                              // every word of the library: how useful it is as a correction
    const learn = (words, worth) => { for (const w of words) if (w.length > 3 && !/\d/.test(w)) known.set(w, (known.get(w) || 0) + worth); };
    entries = events.map((e) => {
      const part = (text) => {
        const words = wordsOf(text);
        return { text: " " + words.join(" ") + " ", roots: new Set(words.map(root)), words };
      };
      const it = { e, title: part(e.title), names: part(e.figures), place: part(e.year + " " + e.branch), note: part(e.note) };
      learn(it.title.words, 3); learn(it.names.words, 3); learn(it.place.words, 1); learn(it.note.words, 1);
      return it;
    });
    related = new Map();                            // "ww2" -> the other phrases of its groups
    for (const group of RELATED_WORDS) {
      const phrases = group.map((p) => wordsOf(p));
      for (const phrase of phrases) {
        const key = phrase.map(root).join(" ");
        if (!related.has(key)) related.set(key, []);
        for (const other of phrases) if (other !== phrase) related.get(key).push(other);
        longest = Math.max(longest, phrase.length);
      }
    }
  }

  // ---- How well one word fits one event (0 is best, -1 is not at all) ----
  // as typed: a title word, a name, inside a title word, year or branch, the note
  function fits(word, it) {
    const r = root(word), whole = " " + word + " ", start = " " + word;
    if (it.title.text.includes(whole) || it.title.roots.has(r)) return 0;
    if (it.title.text.includes(start)) return 0.5;
    if (it.names.text.includes(start)) return 1;
    if (word.length > 2 && (it.title.text.includes(word) || it.names.text.includes(word))) return 2;
    if (it.place.text.includes(start)) return 3;
    if (it.note.text.includes(whole) || it.note.roots.has(r)) return 6;
    return it.note.text.includes(start) ? 6.5 : -1;
  }
  // a related phrase: all of its words, as whole words
  function phraseFits(phrase, it, notesToo) {
    let sum = 0;
    const inNote = notesToo && (phrase.length > 1 ? it.note.text.includes(" " + phrase.join(" ") + " ") : it.note.roots.has(root(phrase[0])));
    for (const word of phrase) {
      const r = root(word);
      const s = it.title.roots.has(r) ? 0 : it.names.roots.has(r) ? 1 : it.place.roots.has(r) ? 3 : inNote ? 6 : -1;
      if (s < 0) return -1;
      sum += s;
    }
    return sum / phrase.length;
  }

  // ---- Misspelt words ----
  // How a word sounds, roughly: "fisiks" and "physics" come out nearly the same
  const sound = (w) => w.replace(/^ps/, "s").replace(/^kn/, "n").replace(/^wr/, "r").replace(/^x/, "s").replace(/ph/g, "f").replace(/ck|q|c(?![eiyh])/g, "k")
    .replace(/c(?=[eiy])/g, "s").replace(/z/g, "s").replace(/y/g, "i").replace(/ght/g, "t").replace(/(.)\1/g, "$1");
  // The number of wrong, missing, extra or swapped letters between two words (gives up above "most")
  function mistakes(a, b, most) {
    if (Math.abs(a.length - b.length) > most) return most + 1;
    let before = [], last = Array.from({ length: b.length + 1 }, (_, j) => j);
    for (let i = 1; i <= a.length; i++) {
      const row = [i];
      let least = i;
      for (let j = 1; j <= b.length; j++) {
        row[j] = Math.min(last[j] + 1, row[j - 1] + 1, last[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) row[j] = Math.min(row[j], before[j - 2] + 1);
        if (row[j] < least) least = row[j];
      }
      if (least > most) return most + 1;
      before = last; last = row;
    }
    return last[b.length];
  }
  const corrections = new Map();
  function correct(word) {
    if (corrections.has(word)) return corrections.get(word);
    const most = word.length < 4 ? 0 : word.length < 7 ? 1 : word.length < 11 ? 2 : 3;
    let best = null, bestCost = Infinity;
    if (most && !/\d/.test(word)) {
      const wordSound = sound(word);
      const consider = (other, worth) => {
        const wrong = Math.min(mistakes(word, other, most), mistakes(wordSound, sound(other), most) + 0.3);
        if (wrong > most) return;
        const cost = wrong + (word[0] === other[0] ? 0 : 0.5) - Math.min(0.6, Math.log10(worth + 1) / 4);
        if (cost < bestCost) { best = other; bestCost = cost; }
      };
      for (const [other, worth] of known) consider(other, worth);
      for (const phrase of related.keys()) if (!phrase.includes(" ") && phrase.length > 3) consider(phrase, 2);
    }
    corrections.set(word, best);
    return best;
  }

  // ---- The search itself ----
  // Gives { found: events, best first; direct: how many of them have the words themselves (they come first,
  // the others only have related words); fixed: the corrected text, if a word was misspelt; close: true if only part of the words fit }
  return function search(text) {
    if (!entries) prepare();
    let words = wordsOf(text);
    const telling = words.filter((w) => !SMALL_WORDS.has(w));
    if (telling.length) words = telling;
    if (!words.length) return { found: [], direct: 0, fixed: "", close: false };

    let fixed = false;
    words = words.map((word) => {
      if (entries.some((it) => fits(word, it) >= 0) || related.has(root(word))) return word;
      const better = correct(word);
      if (!better) return word;
      fixed = true;
      return better;
    });

    // Cut the text into pieces: a known phrase ("second world war") or a single word
    const pieces = [];
    for (let i = 0; i < words.length;) {
      let size = Math.min(longest, words.length - i);
      while (size > 1 && !related.has(words.slice(i, i + size).map(root).join(" "))) size--;
      const own = words.slice(i, i + size);
      pieces.push({ own, others: related.get(own.map(root).join(" ")) || [], helps: own.length === 1 && HELPING_WORDS.has(own[0]) });
      i += size;
    }
    if (pieces.every((p) => p.helps)) for (const p of pieces) p.helps = false;
    const needy = pieces.filter((p) => !p.helps).length;

    function look(notesToo, needed) {
      const scored = [];
      for (const it of entries) {
        let score = 0, fitting = 0, direct = true;      // direct: found by the words themselves, not by related ones
        for (const { own, others, helps } of pieces) {
          let best = Infinity, sum = 0;
          for (const word of own) { const s = fits(word, it); if (s < 0) { sum = -1; break; } sum += s; }
          if (sum >= 0) best = sum / own.length;
          else if (!helps) direct = false;
          for (const phrase of others) {
            if (best <= 4) break;
            const s = phraseFits(phrase, it, notesToo);
            if (s >= 0) best = Math.min(best, s + 4);
          }
          if (helps) score += best < Infinity ? best / 10 : 0.7;
          else if (best < Infinity) { score += best; fitting++; }
        }
        if (fitting >= needed) scored.push({ e: it.e, direct, score: score / fitting + (needy - fitting) * 20 });
      }
      return scored;
    }
    let scored = look(false, needy), close = false;
    if (scored.length < 8) scored = look(true, needy);
    if (!scored.length && needy > 1) {           // no event has it all: show what fits most of it
      scored = look(false, Math.ceil(needy / 2));
      close = scored.length > 0;
    }
    scored.sort((a, b) => b.direct - a.direct || a.score - b.score);   // equal scores stay in time order
    return { found: scored.map((s) => s.e), direct: scored.filter((s) => s.direct).length, fixed: fixed ? words.join(" ") : "", close };
  };
}
