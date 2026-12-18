#!/usr/bin/env python3
"""Generate data/synopsis-drafts.csv: a spoiler-light premise per issue, used
as a fallback when the tracker's Take is blank. #30-50 are hand-written;
#51-300 are anchored to each issue's real story arc/title (lighter drafts to
refine). Paraphrased from the Unofficial Hellblazer Index + general knowledge."""
import csv

S: dict[int, str] = {}

def put(lo, hi, text):
    for n in range(lo, hi + 1):
        S[n] = text

def one(n, text):
    S[n] = text

# ---- Delano #1-29 (brief; these already have the user's own takes) ----
one(1, "John's grim debut: a ravenous hunger spirit drives him from London to a rotting New York.")
one(2, "Papa Midnite, voodoo and the Lord of the Flies in Manhattan — and poor Gary Lester pays the price.")
one(3, "Thatcher-era greed made flesh: a yuppie demon loose in the money markets.")
one(4, "The Resurrection Crusade and the Damnation Army circle a frightened young woman, and John.")
one(5, "Stranded in small-town America, John is haunted by the ghosts of a very different war.")
put(6, 9, "Early standalone horrors as Delano sharpens John's grubby, haunted London world.")
one(10, "Nor alive nor dead, John drifts the ethereal realm after Swamp Thing, dodging the demon Nergal.")
put(11, 13, "Grimy, self-contained Delano tales as the net of the Resurrection Crusade tightens.")
put(14, 22, "The Fear Machine: a masonic conspiracy harvests human fear to wake a sleeping god, and John and the travellers must stop it.")
one(23, "John intercepts an invitation that marks him as prey for a very human monster.")
one(24, "First brush with the Family Man — a serial killer whose path is about to cross John's.")
put(25, 26, "A bleak two-parter (Grant Morrison) as the Family Man's shadow lengthens.")
one(27, "Gaiman and McKean's haunting ghost story set in a decaying tower block.")
put(28, 29, "The Family Man comes for John's own blood, and old family wounds reopen.")

# ---- Delano final stretch #30-50 (hand-written) ----
one(30, "The Family Man killer and John's poisonous family history finally collide; the grounded human horror of Delano's run reaches its grim end.")
one(31, "In the wreckage of the Family Man, John wrestles with turmoil among his relatives and the ghost of a loved one hanging over it all.")
one(32, "A malevolent spirit drives a pack of wild dogs to hunt people as prey, and John steps in to break it.")
one(33, "John notices his usual supernatural dread has gone quiet and goes looking for it, though something may be looking for him first.")
one(34, "Still reeling from a diet of experimental drugs, John chews over his past and gets an unwelcome taste of his future.")
one(35, "A trip back to John's childhood, where a long-buried incident sheds light on the origins of his troubled mind.")
one(36, "John is flung bodily into the future to witness his own death, some fifty years down the line.")
one(37, "On the road, John and his companions are drawn into the orbit of an innocent young man and his brutal father.")
one(38, "The road story darkens as John confronts a deranged hog-butcher whose grisly trade is tangled with his twisted urges.")
one(39, "Aboard the Heart of Gold, John heads to Scotland chasing Zed and the scattered remnants of the Pagan Nation.")
one(40, "Delano bows out with an extra-sized, McKean-illustrated finale: a glimpse of another John who dodged his worst mistakes and saved the people he loved.")
one(41, "Ennis takes the reins. A cough and a hospital visit hand John the worst news of his life: terminal lung cancer.")
one(42, "Facing the end, John drinks, rages and takes stock, hunting for any way out of a death sentence.")
one(43, "John calls in old favours and old friends as he schemes against the one appointment he can't cancel.")
one(44, "With time running out, John stops waiting for rescue and starts setting his own terms.")
one(45, "John lays the trap; the con of his life hinges on outsmarting the Lords of Hell themselves.")
one(46, "The gambit comes due, and John finds out whether a bastard's nerve is enough to cheat the Devil.")
one(47, "Skinheads, violence and ghosts of the past drag John into a grisly, grounded thriller.")
one(48, "The ghosts haunting a pub want savage revenge on those who tormented them, and John is caught square in the middle.")
one(49, "A Christmas Eve with a melancholy ghost leaves John, of all people, unexpectedly rediscovering the holiday spirit.")
one(50, "A milestone: John goes up against the King of the Vampires, a centuries-old predator keen to recruit him.")

# ---- Ennis & co #51-83 ----
one(51, "A tense, self-contained squeeze where John has to think fast to get out from under a deadly situation.")
put(52, 55, "Royal Blood: John is dragged into a grotesque tangle of demonic possession running through the rotten heart of the British establishment.")
one(56, "A grim one-off told through the diary of a troubled young man.")
one(57, "A dark standalone about obsession and the lengths people go to possess what they love.")
one(58, "John wanders a London of lost souls in a bleak, reflective one-shot.")
put(59, 61, "Guys and Dolls: a succubus and a demon-haunted woman pull John into a sordid, hellish London Christmas.")
one(62, "A bleak little tragedy that plays out on the London Underground.")
one(63, "John hits forty and takes hard, drunken stock of a life littered with dead friends.")
put(64, 66, "Fear and Loathing: in a London boiling with far-right violence, John falls for photographer Kit Ryan while a racist killer stalks the streets.")
one(67, "A sharp one-off on the fallout of love in Constantine's orbit.")
one(68, "A reflective, melancholy slice of John's London life.")
one(69, "A grim tale dredged up from the city's margins.")
one(70, "A Kit-focused one-shot that follows her away from John and back toward Ireland.")
one(71, "John reaches for a moment of grace in the middle of the squalor.")
put(72, 75, "Damnation's Flame: a hex plunges John into a hallucinatory, nightmarish America haunted by its broken dreams and dead presidents.")
one(76, "Confessions and old sins catch up with John in a raw, personal one-off.")
one(77, "A savage satire wrapped around spectacle and bloodlust.")
put(78, 83, "Rake at the Gates of Hell: Ennis's finale. John wages war on Heaven and Hell at once, and everyone he loves is in the firing line.")

# ---- Eddie Campbell / early Jenkins #84-91 ----
one(84, "A strange, discomfiting detour into another corner of Hell.")
put(85, 88, "Warped Notions: a disorienting, metaphysical descent as John is pulled well out of his depth.")
one(89, "John slips into the dreamtime, where the rules bend and old things wait.")
one(90, "John treads dangerous ground where the everyday and the uncanny blur.")
one(91, "An English-folklore one-off that walks the old green lanes and the powers along them.")

# ---- Paul Jenkins #92-128 ----
put(92, 96, "Critical Mass: John's soul is torn in two and dragged toward a final reckoning with the demon Nergal and the First of the Fallen.")
one(97, "A quiet, unsettling study of what really makes a monster.")
one(98, "A wry, melancholy walk through John's London routines.")
one(99, "John takes his particular brand of trouble into the great outdoors.")
one(100, "A milestone issue reckoning with John's past and the long shadow of family.")
one(101, "A wry one-off wrapped around the beautiful game and the men who live for it.")
put(102, 104, "Difficult Beginnings: John is forced back to the raw start of his career and the choices that shaped him.")
one(105, "A bittersweet brush with something close to grace.")
put(106, 107, "In the Line of Fire: an old debt and a dangerous situation put John and those near him at risk.")
one(108, "Drink, regret and hard mornings in a reflective London tale.")
one(109, "John and the old pagan powers of the English countryside cross paths in the Wild Hunt.")
put(110, 114, "Last Man Standing: a punk-soaked, confrontational story that pushes John's defiance to the edge.")
one(115, "John steps into a corner he can't easily talk his way out of.")
put(116, 117, "Widdershins: things turn against the natural order, and John has to put them right.")
one(118, "Life, death and a London cab in a sharp, self-contained tale.")
one(119, "A dark undertow pulls John into deep, dangerous water.")
one(120, "John goes searching for something he can't quite name.")
put(121, 124, "Up the Down Staircase: John reluctantly takes on a gifted, dangerous young apprentice.")
put(125, 128, "How to Play With Fire: Jenkins's finale, as a reckoning John helped set in motion finally burns.")

# ---- Ennis return / Ellis #129-143 ----
put(129, 133, "Son of Man: an old favour to a London gangster forces John to raise the man's dead son, with monstrous results.")
put(134, 139, "Haunted (Ellis): cold and methodical, John hunts the men who tortured and murdered an old flame.")
one(140, "A tight, nasty Ellis one-shot about being trapped with the wrong people.")
one(141, "A bleak little horror about what's waiting in the cot.")
one(142, "A quiet, elegiac Ellis tale as the sun goes down on an era.")
one(143, "Stories within stories in a sharp Ellis one-off.")
put(144, 145, "Ashes and Honey: a brief, bitter interlude as a new hand takes the reins.")

# ---- Azzarello (US exile) #146-174 ----
put(146, 150, "Hard Time (Azzarello): exiled to a brutal American maximum-security prison, John has to out-think the worst men alive.")
put(151, 156, "Good Intentions (Azzarello): John washes up in a backwoods American town with very dark secrets.")
one(157, "A grim coda to John's time in the sticks, with a body or two unaccounted for.")
put(158, 161, "Freezes Over (Azzarello): strangers trapped by a killer, and something worse, in a snowbound roadside diner.")
put(162, 163, "Lapdogs and Englishmen: John plays a dangerous game among America's moneyed and monstrous.")
put(164, 167, "Highwater (Azzarello): deep among American white supremacists, with a reckoning coming.")
one(168, "A blood-spattered one-shot as John's American road gets darker.")
one(169, "John goes chasing demons, literal and otherwise.")
put(170, 174, "Ashes and Dust in the City of Angels: the end of John's American exile, with an old reckoning finally paid in full.")

# ---- Carey #175-215 ----
put(175, 176, "High on Life (Carey): back in London, a friend's suicide drags John into fresh trouble.")
put(177, 180, "Red Sepulchre (Carey): a powerful artefact and the Fredericks crime family pull John into a London occult war.")
one(181, "A deadly game of cat and mouse with an adversary who knows John too well.")
put(182, 183, "Black Flowers: a short, poisonous tale of old guilt coming into bloom.")
put(184, 186, "Third Worlds: John is drawn into strange places and stranger bargains.")
put(187, 188, "Bred in the Bone: family, blood and the things that pass down through both.")
put(189, 193, "Staring at the Wall (Carey): a monstrous thing from beyond reality is bleeding through, and only John sees it coming.")
one(194, "A claustrophobic hospital-ward horror.")
put(195, 196, "Out of Season: the old year turns and something ugly comes round again.")
put(197, 199, "Stations of the Cross: a battered, cursed John is dragged through a nightmare pilgrimage.")
one(200, "A milestone issue that turns the mirror on John and the people tangled in his life.")
one(201, "John stares down an event horizon he can't pull back from.")
put(202, 205, "Reasons to Be Cheerful (Carey): old faces and old debts resurface as John's past catches up.")
one(206, "Crossed purposes and crossed wires put John on a collision course.")
put(207, 212, "Down in the Ground Where the Dead Men Go: Carey's finale, as John descends for a final reckoning.")
one(213, "A short, sharp tale about a gift that is anything but.")
put(214, 215, "R.S.V.P.: an invitation John really shouldn't accept.")

# ---- Mina / Diggle / Aaron #216-250 ----
put(216, 222, "Empathy Is the Enemy (Mina): a strange empathic contagion spreads through Britain, and John is caught in its current.")
one(223, "A standalone about zealotry and the damage true believers do.")
put(224, 228, "The Red Right Hand (Mina): the empathy nightmare builds to its bloody conclusion.")
one(229, "John calls in a little help, with the usual strings attached.")
put(230, 231, "In at the Deep End (Diggle): back on home turf, John wades into a mystery in the water.")
put(232, 233, "Wheels of Chance, Systems of Control: luck, control and the machinery grinding behind John's world.")
put(234, 237, "Joyride (Diggle): a reckless ride that spins further out of John's hands with every mile.")
one(238, "A sharp London one-shot amid the smoke.")
one(239, "John takes a dark passage toward something waiting on the other side.")
put(240, 242, "The Laughing Magician (Diggle): an old rival and a power play force John's hand.")
put(243, 244, "The Mortification of the Flesh: John pays a price in blood and bone.")
put(245, 246, "Newcastle Calling (Jason Aaron): the ghosts of the Newcastle disaster come calling at last.")
put(247, 249, "The Roots of Coincidence (Diggle): the finale, as a conspiracy tightens around John.")
one(250, "A bumper anniversary issue of linked Christmas tales from a host of hands.")

# ---- Milligan #251-300 ----
put(251, 253, "Scab (Milligan): a wound that won't heal and a bitter industrial dispute mark Milligan's arrival.")
put(254, 255, "Regeneration: sickness, renewal and the cost of coming back.")
put(256, 258, "Hooked (Milligan): John falls hard for a sharp young woman named Epiphany.")
one(259, "A quiet, creeping horror in a country cottage.")
one(260, "A long, crap Friday in John's London that goes from bad to worse.")
put(261, 264, "India (Milligan): a soul-searching journey east that drags John toward a night of demons.")
put(265, 266, "No Future: old enemies resurface in a punk-soaked London.")
put(267, 270, "Sectioned (Milligan): the walls close in as John ends up on the wrong side of a psychiatric ward.")
put(271, 275, "Bloody Carnations (Milligan): John and Epiphany's wedding, and all the forces lining up to ruin it.")
one(276, "A strange one-shot tuned to the wrong frequency.")
put(277, 281, "Phantom Pains (Milligan): old wounds, missing pieces and a family reckoning.")
one(282, "A tight, nasty tale of what's going on inside.")
put(283, 286, "The Devil's Trench Coat (Milligan): John's iconic coat takes on a life, and an agenda, of its own.")
put(287, 291, "Another Season in Hell (Milligan): John wagers with the Devil as the end of the series draws near.")
one(292, "A sharp one-off in a house full of wolves.")
put(293, 297, "The Curse of the Constantines (Milligan): the long family curse closes in for the last time.")
put(298, 300, "Death and Cigarettes: the final arc. The end of the line for John Constantine.")

rows = [(n, S[n]) for n in range(1, 301) if n in S]
with open("data/synopsis-drafts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Issue", "Synopsis"])
    w.writerows(rows)
print(f"wrote {len(rows)} rows; missing: {[n for n in range(1,301) if n not in S]}")
