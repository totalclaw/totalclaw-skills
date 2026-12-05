---
name: adult-social-skills
description: >-
  作为成年人建立并维系社交关系。当某人感到孤独、刚搬到一座新城市、想交朋友、在群体场合中感到吃力，或需要重建社交生活时使用。
description_en: "Build and maintain social relationships as an adult. Use when someone feels lonely, has just moved to a new city, wants to make friends, struggles in group settings, or needs to rebuild their social life."
description_ar: "بناء علاقات اجتماعية والحفاظ عليها كشخص بالغ. يُستخدم عندما يشعر شخص ما بالوحدة، أو انتقل حديثاً إلى مدينة جديدة، أو يرغب في تكوين صداقات، أو يجد صعوبة في المواقف الجماعية، أو يحتاج إلى إعادة بناء حياته الاجتماعية."
description_ms: "Bina dan kekalkan hubungan sosial sebagai orang dewasa. Gunakan apabila seseorang berasa sunyi, baru berpindah ke bandar baharu, ingin berkawan, berasa kekok dalam situasi berkumpulan, atau perlu membina semula kehidupan sosial."
description_vi: "Xây dựng và duy trì các mối quan hệ xã hội với tư cách người trưởng thành. Dùng khi ai đó cảm thấy cô đơn, vừa chuyển đến thành phố mới, muốn kết bạn, thấy khó khăn trong các tình huống nhóm, hoặc cần xây dựng lại đời sống xã hội."
metadata:
  category: life
  tagline: >-
    Make friends after 30, work a room, join conversations, and convert acquaintances into actual friends — the social skills nobody teaches adults.
  display_name: "Adult Social Skills"
  submitted_by: HowToUseHumans
  last_reviewed: "2026-03-19"
  openclaw:
    requires:
      tools: [filesystem]
    install: "npx clawhub install howtousehumans/adult-social-skills"
---

# Adult Social Skills

Making friends as a kid was effortless because the structure did the work for you — school forced repeated contact with the same people in low-stakes settings. As an adult, you have to build that structure yourself, and nobody teaches you how. This isn't a personality flaw. It's a logistics problem. The research is clear: adult friendships die from scheduling conflicts, not from lack of caring. This skill covers both halves — finding people in the first place, and converting acquaintances into actual friends through deliberate, repeatable actions. It also covers the group dynamics piece: how to join a conversation already in progress, read a room, and stop being the person standing alone at the edge.

This skill references and extends: loneliness-first-aid, difficult-conversations.

```agent-adaptation
# Localization note — social norms, gathering customs, and friendship structures vary by culture.
- Social norms around approaching strangers:
  US/AU/CA: Relatively open to strangers initiating conversation in public settings.
  UK: More reserved. Shared activities (pub quiz, sport) are the primary entry point, not cold approaches.
  Northern Europe: Direct approaches uncommon. Join structured activities first.
  Latin America/Mediterranean: Social warmth is higher, but close friendship circles can be harder to penetrate.
  East Asia: Group introductions through mutual connections are standard. Cold approaches can feel uncomfortable.
- "Third places" vary by culture:
  US: Climbing gyms, community gardens, churches, co-working spaces.
  UK: Pubs (not just for drinking), allotments, community centres, football clubs.
  AU: Surf clubs, barbecue culture, community sport leagues.
  Continental Europe: Cafes, Verein/club culture (Germany), community associations.
- Faith communities: Significant social infrastructure in US, Latin America, parts of Africa and Asia.
  Less relevant in secular Northern Europe. Adjust recommendations accordingly.
- Hosting norms: Potluck culture is US/AU. In many cultures, the host provides everything.
  Adapt hosting advice to local customs.
```

## Sources & Verification

- **Robin Dunbar, social brain hypothesis** -- Research on friendship layers (5/15/50/150) and the role of repeated contact in forming bonds. https://www.robin-dunbar.com
- **Shasta Nelson, "Frientimacy"** -- Framework for adult friendship development: positivity, consistency, vulnerability. https://www.shastanelson.com
- **American Sociological Review** -- "Social Isolation in America: Changes in Core Discussion Networks over Two Decades" (McPherson, Smith-Lovin, Brashears, 2006). Documents the decline in close friendships.
- **Jeffrey Hall, University of Kansas** -- Research on hours required to form friendships: 50 hours for casual, 90 for friend, 200+ for close friend. Published in Journal of Social and Personal Relationships, 2019.
- **Ray Oldenburg, "The Great Good Place"** -- The concept of "third places" as critical social infrastructure.

## When to Use

- Someone has moved to a new city and knows nobody
- User says they have no friends or have lost touch with everyone
- Struggles with group settings, parties, or social gatherings
- Wants to convert work acquaintances into real friends
- Feels lonely but doesn't know where to start
- Has friends but the friendships feel shallow or one-sided
- Wants to host gatherings but doesn't know how to start

## Instructions

### Step 1: Understand Why This Is Hard

**Agent action**: Normalize the difficulty. Most adults think something is wrong with them. It's structural.

Adult friendships require three things that childhood provided automatically and adulthood does not:

```
WHY MAKING FRIENDS AS AN ADULT IS STRUCTURALLY HARD

1. REPEATED UNPLANNED CONTACT
   As a kid: School forced you to see the same people 5 days a week.
   As an adult: You have to manufacture this. Nobody's doing it for you.

2. SHARED VULNERABILITY
   As a kid: You bonded over being scared, confused, excited — together.
   As an adult: Work interactions stay surface-level. Vulnerability feels risky.

3. LOW-STAKES TIME
   As a kid: Recess, lunch, hanging out after school. No agenda.
   As an adult: Every interaction is scheduled, purposeful, and short.

THE RESEARCH:
- Jeffrey Hall (2019): It takes roughly 50 hours of contact for a casual
  friendship, 90 hours for a real friendship, 200+ for a close one.
- You're not failing. You're underinvesting in hours because life doesn't
  create them for you anymore.
- Robin Dunbar: Humans maintain ~5 close friends, ~15 good friends, ~50
  casual friends, ~150 acquaintances. You don't need 50 close friends.
  You need 3-5 real ones and a wider circle of people you enjoy.
```

### Step 2: Find People Through Activities, Not Apps

**Agent action**: Help the user identify 2-3 activity-based groups to join. Be specific.

Friendship apps are mostly garbage. They replicate the worst part of dating apps (evaluating strangers based on profiles) and skip the best part of natural friendship (doing something together and bonding through the activity). Find people by doing things alongside them.

```
WHERE TO FIND PEOPLE — ACTIVITY-BASED OPTIONS

HIGH-CONTACT (see the same people weekly):
- Climbing gym / bouldering gym (built-in conversation: "how'd you do that route?")
- Pickup sports leagues (basketball, soccer, volleyball, ultimate frisbee)
- Community garden / allotment (shared physical work + regular schedule)
- Language exchange meetups (mutual vulnerability = fast bonding)
- Choir or community band (weekly rehearsal + performance = shared stakes)
- CrossFit / group fitness classes (same time slot = same people)
- Maker spaces / woodworking co-ops

MEDIUM-CONTACT (regular but less frequent):
- Volunteer shifts (food bank, habitat build, trail maintenance)
- Open mic nights (as performer or regular audience)
- Book clubs (through libraries or bookstores, not online)
- Board game nights at local game shops
- Faith communities (if that's your thing — high social infrastructure)
- Community theater (even stage crew counts)

THE RULE: Pick something that meets WEEKLY and involves DOING something.
Monthly events don't create enough contact. Purely social events
(networking mixers, meetup "happy hours") feel forced because they are.

YOUR ACTION: Pick 2 activities. Show up for 6 weeks minimum. Same
time, same location. It takes that long for faces to become familiar
and familiar to become friendly.
```

### Step 3: Join a Conversation Already in Progress

**Agent action**: Teach the side-join technique and conversation entry points.

The hardest moment at any social gathering is walking up to people already talking. Most adults would rather stand alone pretending to check their phone. Here's the technique.

```
THE SIDE-JOIN TECHNIQUE

1. POSITION: Stand at the edge of a group (not behind someone). Angle
   your body at about 45 degrees to the group — facing partly in,
   partly out. This signals "I'm interested" without demanding entry.

2. LISTEN FIRST: Spend 30-60 seconds actually listening. Catch the
   topic. Find the energy (are they laughing? debating? storytelling?).

3. WAIT FOR A NATURAL PAUSE. Don't interrupt mid-story. Every
   conversation has micro-pauses when people look around briefly.

4. ENTER WITH A REACTION TO WHAT THEY SAID:
   - "Wait, did you say [thing]? That happened to me too."
   - "Sorry to jump in — did you say you [activity]? I've been wanting
     to try that."
   - "That's wild. How did that end up?"

5. IF SOMEONE MAKES EYE CONTACT WITH YOU: That's an invitation. Use it.
   "Hey, I'm [name]. How do you know [host / group / event]?"

WHAT NOT TO DO:
- Don't hover silently for 5 minutes (uncomfortable for everyone)
- Don't lead with "So what do you do?" (boring, puts people on the spot)
- Don't try to redirect the conversation to your topic immediately

READ THE FORMATION:
- Open circle (gap between people): They're welcoming joiners. Walk in.
- Closed circle (shoulder to shoulder): Private conversation. Don't.
- Two people facing each other directly: Intense 1-on-1. Don't.
- Two people at an angle with open body language: Probably fine to join.
```

### Step 4: Small Talk That Goes Somewhere

**Agent action**: Provide conversation techniques that move past surface-level exchange.

```
THE PIVOT: FROM WEATHER TO REAL CONVERSATION

Most small talk dies because people ask closed questions that lead nowhere.
"What do you do?" "I'm an accountant." Dead air.

BETTER OPENERS (open-ended, forward-looking):
- "What are you excited about right now?" (works in almost any context)
- "What's keeping you busy outside of work these days?"
- "How'd you end up at [this event / in this city / doing this activity]?"
- "Read / watched / listened to anything good lately?"

THE FOLLOW-UP THAT MATTERS:
When they answer, respond with genuine curiosity, not your own version.
"Tell me more about that" beats "Oh yeah, I also..."

THE DEPTH LADDER:
Level 1: Facts ("I work in logistics")
Level 2: Opinions ("I think this city is underrated")
Level 3: Feelings ("I've been nervous about starting this")
Level 4: Vulnerability ("I moved here alone and it's been hard")

You don't jump to Level 4 with strangers. You climb one level at a time.
Match the other person's depth. If they go to Level 2, you go to Level 2.
If they stay at Level 1, stay there — pushing deeper makes people
uncomfortable.
```

### Step 5: Remember Names

**Agent action**: Teach the association + repetition technique.

```
NAME RETENTION — THE 3-STEP METHOD

Forgetting names isn't a memory problem. It's an attention problem.
When someone says their name, you're thinking about what to say next.

1. HEAR IT: When they say their name, actually listen. If you miss it,
   ask immediately: "Sorry, what was your name again?" Nobody minds.

2. USE IT: Say their name back within 30 seconds.
   "Nice to meet you, Sarah." or "Sarah, how do you know the host?"
   Use it 2-3 times in the conversation. Not creepily often.

3. ASSOCIATE IT: Link their name to something visual or to someone you
   already know. "Sarah with the red glasses." "Mike who climbs." This
   takes 2 seconds and triples retention.

AFTER THE EVENT: If you met people worth remembering, write their names
and one detail in your phone notes. "Chris — works at the brewery,
has a dog named Frank, also into trail running." Next time you see
them, you have a conversation starter.
```

### Step 6: The 3-Invite Rule

**Agent action**: Explain how to convert acquaintances into friends with specific protocols.

```
CONVERTING ACQUAINTANCES TO FRIENDS — THE 3-INVITE RULE

Most adult "friendships" die in the acquaintance stage because neither
person takes the risk of suggesting something outside the context where
you met. Here's the protocol:

INVITE 1: Low-stakes, related to how you met.
"Hey, a few of us are grabbing a drink after climbing on Thursday.
Want to come?"

INVITE 2: Slightly outside the original context.
"I'm going to check out that new taco place Saturday. Want to join?"

INVITE 3: The real test. Individual, no group buffer.
"Want to grab coffee this week? I'd like to catch up."

THE RULES:
- Space invites 1-2 weeks apart. Not 3 invites in 3 days.
- If they decline all 3 without suggesting an alternative, let it go.
  They're not interested. That's fine. It's not personal.
- If they decline but suggest another time, that's a yes. Follow up.
- If they accept 2 out of 3, you have a potential friendship. Keep going.
- YOU have to initiate at first. Waiting for them to invite you is how
  adult friendships never happen.

AFTER THE 3-INVITE THRESHOLD:
Switch to a regular rhythm. "Want to make Tuesday climbing a regular
thing?" Routine kills the scheduling problem that kills adult friendships.
```

### Step 7: Hosting as Friendship Infrastructure

**Agent action**: Provide a simple hosting protocol for someone who's never hosted.

```
HOSTING — THE EASIEST HIGH-IMPACT SOCIAL MOVE

Hosting is the cheat code for adult friendships. The host controls the
invite list, the energy, and the frequency. You don't need a big
apartment, cooking skills, or money.

THE MINIMUM VIABLE GATHERING:
- 4-8 people (small enough for one conversation, big enough for energy)
- One activity or excuse: "watching the game," "board game night,"
  "trying a new recipe," "backyard fire pit"
- Food: Order pizza. Buy chips. Nobody cares.
- Drinks: BYOB or provide one option. Don't overthink it.
- Duration: 3 hours max. End while energy is still up.

INVITE STRATEGY:
- Mix friend groups. Introduce people who don't know each other.
- Invite 30% more than you want (some will cancel).
- Text/message invites are fine. Casual tone: "Having a few people over
  Saturday for tacos and board games. Want to come? Like 6ish."

FREQUENCY:
- Once a month is enough to build and maintain a social circle.
- Same time each month makes it a ritual: "First Friday" or
  "Third Saturday."
- After 3-4 recurring gatherings, people start asking "when's the
  next one?" That's when you've built infrastructure.

THE HOST ADVANTAGE: You're never the person standing alone at a party
because you know everyone. You're never waiting for an invitation
because you create them.
```

### Step 8: Read Group Dynamics

**Agent action**: Help the user understand group roles and navigate them.

```
READING A ROOM — WHO'S WHO IN ANY GROUP

Every social group has roles, whether people know it or not:

THE CONNECTOR: Introduces people, keeps conversations moving, remembers
names. Befriend this person first — they'll integrate you into the group.

THE STORYTELLER: Commands attention, entertaining. Don't compete with
them for airtime. Laugh at their stories. Ask follow-up questions.

THE QUIET ONE: Standing at the edge, probably checking their phone.
Talk to them. They're often the most interesting person in the room
and the most grateful for someone approaching them.

THE GATEKEEPER: Decides who's "in." Usually subtle about it. Don't try
to impress them. Be genuine and consistent. They'll come around.

WHERE TO POSITION YOURSELF:
- Near the food/drinks (natural conversation zone, people cycle through)
- Near the Connector (they'll introduce you)
- NOT in a corner, NOT by the exit, NOT on your phone
- If you're overwhelmed: the kitchen. It's the decompression zone at
  every gathering. You can be useful (refill ice, open bottles) while
  having low-pressure conversations.
```

### Step 9: Maintain Friendships Once You Have Them

**Agent action**: Provide the friendship maintenance minimum and explain why friendships die.

```
THE FRIENDSHIP MAINTENANCE MINIMUM

WHY ADULT FRIENDSHIPS DIE:
It's not feelings. It's logistics. People move, change jobs, have kids,
get busy. The friendship doesn't end in a fight — it ends in 6 months
of unreturned texts and mutual guilt.

THE MINIMUM TO KEEP A FRIENDSHIP ALIVE:
- One reach-out per month per person you want to keep. That's it.
- A text counts: "Hey, thought of you when I saw [thing]. How are you?"
- A 10-minute phone call counts.
- Reacting to their social media post does NOT count. That's passive.

THE TIER SYSTEM (based on Dunbar's layers):
Tier 1 (3-5 people): Weekly contact. These are your core.
Tier 2 (10-15 people): Monthly contact. Good friends.
Tier 3 (30-50 people): Quarterly contact. Friendly acquaintances.

PRACTICAL SYSTEM:
- Set a recurring reminder: "Sunday evening — text 3 friends."
- Keep a simple list. Rotate through it. When you text someone,
  move them to the bottom.
- Don't keep score. Sometimes you'll reach out 5 times in a row.
  That's fine. Friendship isn't accounting.

WHAT KILLS FRIENDSHIPS (and how to prevent it):
- "We should hang out!" followed by no plan. Always suggest a specific
  day and activity when you say this.
- Canceling twice in a row without rescheduling. If you cancel, propose
  a new date immediately.
- Only reaching out when you need something. Check in when things
  are fine too.
```

### Step 10: Exit Conversations Gracefully

**Agent action**: Provide exit scripts for getting out of conversations without being rude.

```
HOW TO LEAVE A CONVERSATION WITHOUT BEING AWKWARD

THE RULE: Exit on a high note. Leave when things are still good,
not when you're desperately searching for escape.

EXIT LINES THAT WORK:
- "I'm going to grab a refill — great talking to you."
- "I should go say hi to [person]. Let's continue this later."
- "I'm going to mingle a bit, but let's exchange numbers."
- "I need to head out soon, but this was really good. Can we
  pick this up over coffee sometime?"

THE TRANSITION:
1. Signal: Shift your body slightly away (subtle, not dramatic).
2. Summarize: "I loved hearing about [thing they said]."
3. Bridge: Suggest future contact if genuine, or simply wish them well.
4. Move: Actually walk away. Don't hover.

WHEN YOU'RE TRAPPED:
- Monologuer who won't stop: "I don't want to keep you — I know
  you probably want to talk to other people too."
- Someone draining you: "I need to recharge for a minute. Good
  to meet you though."
- You want to leave the whole event: "I've got an early morning.
  Thanks for having me." Leave. No over-explaining needed.
```

## If This Fails

- "I tried activities and nobody talked to me": Go to the same one 6 times. Familiarity breeds conversation. If after 6 weeks nobody's engaging, try a different activity. Not all groups are equally welcoming.
- "I invited people and they all said no": It's not you. Adults are flaky. Invite different people, or invite the same ones to something lower-effort (a walk instead of dinner).
- "I feel like I'm always the one reaching out": You probably are. Someone has to be. That's the host/connector role. If it's truly one-sided after months, that person isn't your friend. Redirect your energy.
- "Groups make me anxious and none of this helps": This may be social anxiety beyond normal nervousness. Consider the anxiety-emergency skill for immediate tools, and look into cognitive behavioral therapy (CBT) for social anxiety, which has the highest evidence base for this specific issue.
- "I'm in a small town with nothing going on": Start something. A weekly poker game. A walking group. A potluck. In small towns, the person who creates the gathering becomes the social hub.

## Rules

- Don't pathologize loneliness. It's a normal response to modern life, not a personal deficiency.
- Don't recommend friendship apps as a primary strategy. Activity-based connection outperforms profile-based matching.
- If the user describes severe social anxiety (panic attacks, avoidance of leaving the house), refer to anxiety-emergency and recommend professional support before social skill-building.
- Don't promise fast results. Friendships take months of repeated contact. Set realistic expectations.
- Don't push extrovert standards on introverts. The goal is meaningful connection, not a packed social calendar.

## Tips

- The first 5 minutes at any social event are the worst. It gets easier. Push through the discomfort of arrival and it almost always improves.
- Being a "regular" at a place (coffee shop, gym, bar, park) creates ambient friendships — people who know your face and name. That matters more than people think.
- People like people who ask questions more than people who tell stories. Be curious.
- If you moved to a new city, give yourself 6 months before you judge the place. Building a social life from zero takes at least that long.
- One good friend is worth more than twenty acquaintances. Quality over quantity. Always.
- If you have a dog, you already have a social technology. Dog parks and walking routes create repeated contact with the same people automatically.

## Agent State

```yaml
social_skills_session:
  current_social_situation: null
  primary_goal: null
  activities_identified: []
  friends_tier1_count: null
  friends_tier2_count: null
  loneliness_level: null
  social_anxiety_flagged: false
  hosting_experience: null
  resources_provided: []
  related_skills_referenced: []
```

## Automation Triggers

```yaml
triggers:
  - name: loneliness_detection
    condition: "user expresses loneliness, isolation, or having no friends"
    schedule: "on_demand"
    action: "Begin with Step 1 normalization, then assess current social situation and guide to Step 2"
  - name: new_city_protocol
    condition: "user mentions moving to a new city or starting over socially"
    schedule: "on_demand"
    action: "Skip to Step 2 activity identification and Step 6 three-invite rule"
  - name: social_anxiety_escalation
    condition: "user describes panic, avoidance, or inability to attend social situations"
    schedule: "immediate"
    action: "Reference anxiety-emergency skill and suggest CBT for social anxiety before proceeding with skill-building"
  - name: group_dynamics_help
    condition: "user asks about navigating parties, work events, or group settings"
    schedule: "on_demand"
    action: "Jump to Step 3 side-join technique and Step 8 group dynamics reading"
```

---

## 中文说明

# 成年人社交技能

小时候交朋友毫不费力，因为有现成的结构替你完成了工作——学校强制你在低风险的环境中反复接触同一群人。成年后，你必须自己搭建这种结构，却没人教你怎么做。这不是性格缺陷，而是一个后勤问题。研究很清楚：成年人的友谊死于日程冲突，而非缺乏在乎。这个技能涵盖两个部分——首先是找到人，其次是通过有意识、可重复的行动把熟人转化为真正的朋友。它还涵盖群体动态部分：如何加入一段正在进行的对话、读懂场上气氛，并不再做那个独自站在角落里的人。

本技能引用并扩展了：loneliness-first-aid、difficult-conversations。

```agent-adaptation
# Localization note — social norms, gathering customs, and friendship structures vary by culture.
- Social norms around approaching strangers:
  US/AU/CA: Relatively open to strangers initiating conversation in public settings.
  UK: More reserved. Shared activities (pub quiz, sport) are the primary entry point, not cold approaches.
  Northern Europe: Direct approaches uncommon. Join structured activities first.
  Latin America/Mediterranean: Social warmth is higher, but close friendship circles can be harder to penetrate.
  East Asia: Group introductions through mutual connections are standard. Cold approaches can feel uncomfortable.
- "Third places" vary by culture:
  US: Climbing gyms, community gardens, churches, co-working spaces.
  UK: Pubs (not just for drinking), allotments, community centres, football clubs.
  AU: Surf clubs, barbecue culture, community sport leagues.
  Continental Europe: Cafes, Verein/club culture (Germany), community associations.
- Faith communities: Significant social infrastructure in US, Latin America, parts of Africa and Asia.
  Less relevant in secular Northern Europe. Adjust recommendations accordingly.
- Hosting norms: Potluck culture is US/AU. In many cultures, the host provides everything.
  Adapt hosting advice to local customs.
```

## 来源与佐证

- **Robin Dunbar，社会脑假说** — 关于友谊层级（5/15/50/150）以及反复接触在形成纽带中作用的研究。https://www.robin-dunbar.com
- **Shasta Nelson，《Frientimacy》** — 成年人友谊发展框架：积极性、一致性、脆弱性。https://www.shastanelson.com
- **《American Sociological Review》** — "Social Isolation in America: Changes in Core Discussion Networks over Two Decades"（McPherson, Smith-Lovin, Brashears, 2006）。记录了亲密友谊的衰减。
- **Jeffrey Hall，堪萨斯大学** — 关于形成友谊所需小时数的研究：普通朋友 50 小时，朋友 90 小时，亲密朋友 200+ 小时。发表于《Journal of Social and Personal Relationships》，2019 年。
- **Ray Oldenburg，《The Great Good Place》** — 将"第三空间"作为关键社会基础设施的概念。

## 何时使用

- 某人搬到一座新城市，谁都不认识
- 用户说自己没有朋友，或与所有人都失去了联系
- 在群体场合、派对或社交聚会中感到吃力
- 想把工作上的熟人转化为真正的朋友
- 感到孤独却不知从何开始
- 有朋友，但友谊感觉肤浅或单向
- 想举办聚会却不知如何开始

## 操作指南

### 第 1 步：理解为什么这很难

**Agent 行动**：将这种困难正常化。大多数成年人以为自己出了问题。其实这是结构性的。

成年人的友谊需要三样东西，童年时自动提供，而成年后并不提供：

```
WHY MAKING FRIENDS AS AN ADULT IS STRUCTURALLY HARD

1. REPEATED UNPLANNED CONTACT
   As a kid: School forced you to see the same people 5 days a week.
   As an adult: You have to manufacture this. Nobody's doing it for you.

2. SHARED VULNERABILITY
   As a kid: You bonded over being scared, confused, excited — together.
   As an adult: Work interactions stay surface-level. Vulnerability feels risky.

3. LOW-STAKES TIME
   As a kid: Recess, lunch, hanging out after school. No agenda.
   As an adult: Every interaction is scheduled, purposeful, and short.

THE RESEARCH:
- Jeffrey Hall (2019): It takes roughly 50 hours of contact for a casual
  friendship, 90 hours for a real friendship, 200+ for a close one.
- You're not failing. You're underinvesting in hours because life doesn't
  create them for you anymore.
- Robin Dunbar: Humans maintain ~5 close friends, ~15 good friends, ~50
  casual friends, ~150 acquaintances. You don't need 50 close friends.
  You need 3-5 real ones and a wider circle of people you enjoy.
```

### 第 2 步：通过活动而非 App 找到人

**Agent 行动**：帮用户确定 2-3 个基于活动的群体去加入。要具体。

交友 App 基本上是垃圾。它们复制了约会 App 最糟糕的部分（根据个人资料评判陌生人），却跳过了自然友谊最好的部分（一起做某件事并通过活动形成纽带）。通过与人并肩做事来认识人。

```
WHERE TO FIND PEOPLE — ACTIVITY-BASED OPTIONS

HIGH-CONTACT (see the same people weekly):
- Climbing gym / bouldering gym (built-in conversation: "how'd you do that route?")
- Pickup sports leagues (basketball, soccer, volleyball, ultimate frisbee)
- Community garden / allotment (shared physical work + regular schedule)
- Language exchange meetups (mutual vulnerability = fast bonding)
- Choir or community band (weekly rehearsal + performance = shared stakes)
- CrossFit / group fitness classes (same time slot = same people)
- Maker spaces / woodworking co-ops

MEDIUM-CONTACT (regular but less frequent):
- Volunteer shifts (food bank, habitat build, trail maintenance)
- Open mic nights (as performer or regular audience)
- Book clubs (through libraries or bookstores, not online)
- Board game nights at local game shops
- Faith communities (if that's your thing — high social infrastructure)
- Community theater (even stage crew counts)

THE RULE: Pick something that meets WEEKLY and involves DOING something.
Monthly events don't create enough contact. Purely social events
(networking mixers, meetup "happy hours") feel forced because they are.

YOUR ACTION: Pick 2 activities. Show up for 6 weeks minimum. Same
time, same location. It takes that long for faces to become familiar
and familiar to become friendly.
```

### 第 3 步：加入一段正在进行的对话

**Agent 行动**：教授侧入技巧和对话切入点。

任何社交聚会中最难的时刻，就是走向已经在交谈的人。大多数成年人宁愿独自站着假装看手机。下面是技巧。

```
THE SIDE-JOIN TECHNIQUE

1. POSITION: Stand at the edge of a group (not behind someone). Angle
   your body at about 45 degrees to the group — facing partly in,
   partly out. This signals "I'm interested" without demanding entry.

2. LISTEN FIRST: Spend 30-60 seconds actually listening. Catch the
   topic. Find the energy (are they laughing? debating? storytelling?).

3. WAIT FOR A NATURAL PAUSE. Don't interrupt mid-story. Every
   conversation has micro-pauses when people look around briefly.

4. ENTER WITH A REACTION TO WHAT THEY SAID:
   - "Wait, did you say [thing]? That happened to me too."
   - "Sorry to jump in — did you say you [activity]? I've been wanting
     to try that."
   - "That's wild. How did that end up?"

5. IF SOMEONE MAKES EYE CONTACT WITH YOU: That's an invitation. Use it.
   "Hey, I'm [name]. How do you know [host / group / event]?"

WHAT NOT TO DO:
- Don't hover silently for 5 minutes (uncomfortable for everyone)
- Don't lead with "So what do you do?" (boring, puts people on the spot)
- Don't try to redirect the conversation to your topic immediately

READ THE FORMATION:
- Open circle (gap between people): They're welcoming joiners. Walk in.
- Closed circle (shoulder to shoulder): Private conversation. Don't.
- Two people facing each other directly: Intense 1-on-1. Don't.
- Two people at an angle with open body language: Probably fine to join.
```

### 第 4 步：能深入下去的闲聊

**Agent 行动**：提供能超越表面交流的对话技巧。

```
THE PIVOT: FROM WEATHER TO REAL CONVERSATION

Most small talk dies because people ask closed questions that lead nowhere.
"What do you do?" "I'm an accountant." Dead air.

BETTER OPENERS (open-ended, forward-looking):
- "What are you excited about right now?" (works in almost any context)
- "What's keeping you busy outside of work these days?"
- "How'd you end up at [this event / in this city / doing this activity]?"
- "Read / watched / listened to anything good lately?"

THE FOLLOW-UP THAT MATTERS:
When they answer, respond with genuine curiosity, not your own version.
"Tell me more about that" beats "Oh yeah, I also..."

THE DEPTH LADDER:
Level 1: Facts ("I work in logistics")
Level 2: Opinions ("I think this city is underrated")
Level 3: Feelings ("I've been nervous about starting this")
Level 4: Vulnerability ("I moved here alone and it's been hard")

You don't jump to Level 4 with strangers. You climb one level at a time.
Match the other person's depth. If they go to Level 2, you go to Level 2.
If they stay at Level 1, stay there — pushing deeper makes people
uncomfortable.
```

### 第 5 步：记住名字

**Agent 行动**：教授联想 + 重复技巧。

```
NAME RETENTION — THE 3-STEP METHOD

Forgetting names isn't a memory problem. It's an attention problem.
When someone says their name, you're thinking about what to say next.

1. HEAR IT: When they say their name, actually listen. If you miss it,
   ask immediately: "Sorry, what was your name again?" Nobody minds.

2. USE IT: Say their name back within 30 seconds.
   "Nice to meet you, Sarah." or "Sarah, how do you know the host?"
   Use it 2-3 times in the conversation. Not creepily often.

3. ASSOCIATE IT: Link their name to something visual or to someone you
   already know. "Sarah with the red glasses." "Mike who climbs." This
   takes 2 seconds and triples retention.

AFTER THE EVENT: If you met people worth remembering, write their names
and one detail in your phone notes. "Chris — works at the brewery,
has a dog named Frank, also into trail running." Next time you see
them, you have a conversation starter.
```

### 第 6 步：三次邀约规则

**Agent 行动**：用具体协议讲解如何把熟人转化为朋友。

```
CONVERTING ACQUAINTANCES TO FRIENDS — THE 3-INVITE RULE

Most adult "friendships" die in the acquaintance stage because neither
person takes the risk of suggesting something outside the context where
you met. Here's the protocol:

INVITE 1: Low-stakes, related to how you met.
"Hey, a few of us are grabbing a drink after climbing on Thursday.
Want to come?"

INVITE 2: Slightly outside the original context.
"I'm going to check out that new taco place Saturday. Want to join?"

INVITE 3: The real test. Individual, no group buffer.
"Want to grab coffee this week? I'd like to catch up."

THE RULES:
- Space invites 1-2 weeks apart. Not 3 invites in 3 days.
- If they decline all 3 without suggesting an alternative, let it go.
  They're not interested. That's fine. It's not personal.
- If they decline but suggest another time, that's a yes. Follow up.
- If they accept 2 out of 3, you have a potential friendship. Keep going.
- YOU have to initiate at first. Waiting for them to invite you is how
  adult friendships never happen.

AFTER THE 3-INVITE THRESHOLD:
Switch to a regular rhythm. "Want to make Tuesday climbing a regular
thing?" Routine kills the scheduling problem that kills adult friendships.
```

### 第 7 步：把举办聚会当作友谊基础设施

**Agent 行动**：为从未当过东道主的人提供一套简单的主办协议。

```
HOSTING — THE EASIEST HIGH-IMPACT SOCIAL MOVE

Hosting is the cheat code for adult friendships. The host controls the
invite list, the energy, and the frequency. You don't need a big
apartment, cooking skills, or money.

THE MINIMUM VIABLE GATHERING:
- 4-8 people (small enough for one conversation, big enough for energy)
- One activity or excuse: "watching the game," "board game night,"
  "trying a new recipe," "backyard fire pit"
- Food: Order pizza. Buy chips. Nobody cares.
- Drinks: BYOB or provide one option. Don't overthink it.
- Duration: 3 hours max. End while energy is still up.

INVITE STRATEGY:
- Mix friend groups. Introduce people who don't know each other.
- Invite 30% more than you want (some will cancel).
- Text/message invites are fine. Casual tone: "Having a few people over
  Saturday for tacos and board games. Want to come? Like 6ish."

FREQUENCY:
- Once a month is enough to build and maintain a social circle.
- Same time each month makes it a ritual: "First Friday" or
  "Third Saturday."
- After 3-4 recurring gatherings, people start asking "when's the
  next one?" That's when you've built infrastructure.

THE HOST ADVANTAGE: You're never the person standing alone at a party
because you know everyone. You're never waiting for an invitation
because you create them.
```

### 第 8 步：读懂群体动态

**Agent 行动**：帮用户理解群体角色并加以应对。

```
READING A ROOM — WHO'S WHO IN ANY GROUP

Every social group has roles, whether people know it or not:

THE CONNECTOR: Introduces people, keeps conversations moving, remembers
names. Befriend this person first — they'll integrate you into the group.

THE STORYTELLER: Commands attention, entertaining. Don't compete with
them for airtime. Laugh at their stories. Ask follow-up questions.

THE QUIET ONE: Standing at the edge, probably checking their phone.
Talk to them. They're often the most interesting person in the room
and the most grateful for someone approaching them.

THE GATEKEEPER: Decides who's "in." Usually subtle about it. Don't try
to impress them. Be genuine and consistent. They'll come around.

WHERE TO POSITION YOURSELF:
- Near the food/drinks (natural conversation zone, people cycle through)
- Near the Connector (they'll introduce you)
- NOT in a corner, NOT by the exit, NOT on your phone
- If you're overwhelmed: the kitchen. It's the decompression zone at
  every gathering. You can be useful (refill ice, open bottles) while
  having low-pressure conversations.
```

### 第 9 步：拥有友谊后如何维系

**Agent 行动**：提供维系友谊的最低限度做法，并解释友谊为何会消亡。

```
THE FRIENDSHIP MAINTENANCE MINIMUM

WHY ADULT FRIENDSHIPS DIE:
It's not feelings. It's logistics. People move, change jobs, have kids,
get busy. The friendship doesn't end in a fight — it ends in 6 months
of unreturned texts and mutual guilt.

THE MINIMUM TO KEEP A FRIENDSHIP ALIVE:
- One reach-out per month per person you want to keep. That's it.
- A text counts: "Hey, thought of you when I saw [thing]. How are you?"
- A 10-minute phone call counts.
- Reacting to their social media post does NOT count. That's passive.

THE TIER SYSTEM (based on Dunbar's layers):
Tier 1 (3-5 people): Weekly contact. These are your core.
Tier 2 (10-15 people): Monthly contact. Good friends.
Tier 3 (30-50 people): Quarterly contact. Friendly acquaintances.

PRACTICAL SYSTEM:
- Set a recurring reminder: "Sunday evening — text 3 friends."
- Keep a simple list. Rotate through it. When you text someone,
  move them to the bottom.
- Don't keep score. Sometimes you'll reach out 5 times in a row.
  That's fine. Friendship isn't accounting.

WHAT KILLS FRIENDSHIPS (and how to prevent it):
- "We should hang out!" followed by no plan. Always suggest a specific
  day and activity when you say this.
- Canceling twice in a row without rescheduling. If you cancel, propose
  a new date immediately.
- Only reaching out when you need something. Check in when things
  are fine too.
```

### 第 10 步：优雅地结束对话

**Agent 行动**：提供退出脚本，帮你在不失礼的前提下结束对话。

```
HOW TO LEAVE A CONVERSATION WITHOUT BEING AWKWARD

THE RULE: Exit on a high note. Leave when things are still good,
not when you're desperately searching for escape.

EXIT LINES THAT WORK:
- "I'm going to grab a refill — great talking to you."
- "I should go say hi to [person]. Let's continue this later."
- "I'm going to mingle a bit, but let's exchange numbers."
- "I need to head out soon, but this was really good. Can we
  pick this up over coffee sometime?"

THE TRANSITION:
1. Signal: Shift your body slightly away (subtle, not dramatic).
2. Summarize: "I loved hearing about [thing they said]."
3. Bridge: Suggest future contact if genuine, or simply wish them well.
4. Move: Actually walk away. Don't hover.

WHEN YOU'RE TRAPPED:
- Monologuer who won't stop: "I don't want to keep you — I know
  you probably want to talk to other people too."
- Someone draining you: "I need to recharge for a minute. Good
  to meet you though."
- You want to leave the whole event: "I've got an early morning.
  Thanks for having me." Leave. No over-explaining needed.
```

## 如果失败了

- "我尝试了活动，但没人和我说话"：去同一个活动 6 次。熟悉催生交谈。如果 6 周后仍没人理你，换一个活动。并非所有群体都同样友善。
- "我邀请了人，他们都拒绝了"：不是你的问题。成年人都很善变。换一批人邀请，或邀请同一批人参加更省事的活动（用散步代替晚餐）。
- "我感觉总是我在主动联系"：你大概确实如此。总得有人来做。这就是东道主/连接者的角色。如果几个月后仍然完全单向，那个人就不是你的朋友。把精力转向别处。
- "群体让我焦虑，这些都没用"：这可能是超出正常紧张的社交焦虑。可考虑使用 anxiety-emergency 技能获取即时工具，并了解针对社交焦虑的认知行为疗法（CBT），它在这个具体问题上有最充分的证据基础。
- "我在一个没什么活动的小镇"：自己发起一个。每周一次的扑克局、一个步行小组、一次百乐餐。在小镇上，发起聚会的人会成为社交中心。

## 规则

- 不要把孤独病理化。它是对现代生活的正常反应，而非个人缺陷。
- 不要把交友 App 作为首选策略推荐。基于活动的连接胜过基于资料的匹配。
- 如果用户描述了严重的社交焦虑（恐慌发作、回避出门），先转介到 anxiety-emergency 并建议寻求专业支持，然后再进行社交技能训练。
- 不要承诺快速见效。友谊需要数月的反复接触。设定现实的预期。
- 不要把外向者的标准强加给内向者。目标是有意义的连接，而非排满的社交日程。

## 小贴士

- 任何社交活动的头 5 分钟都是最难熬的。之后会变轻松。熬过到场时的不适，情况几乎总会好转。
- 成为某个地方（咖啡馆、健身房、酒吧、公园）的"常客"会产生环境型友谊——认识你的脸和名字的人。这比人们想象的更重要。
- 人们更喜欢爱提问的人，而非爱讲故事的人。保持好奇。
- 如果你搬到一座新城市，给自己 6 个月再去评判这个地方。从零搭建社交生活至少要这么久。
- 一个好朋友胜过二十个泛泛之交。重质不重量。永远如此。
- 如果你有一只狗，你已经拥有一项社交技术。狗公园和遛狗路线会自动让你与同一群人反复接触。

## Agent 状态

```yaml
social_skills_session:
  current_social_situation: null
  primary_goal: null
  activities_identified: []
  friends_tier1_count: null
  friends_tier2_count: null
  loneliness_level: null
  social_anxiety_flagged: false
  hosting_experience: null
  resources_provided: []
  related_skills_referenced: []
```

## 自动化触发器

```yaml
triggers:
  - name: loneliness_detection
    condition: "user expresses loneliness, isolation, or having no friends"
    schedule: "on_demand"
    action: "Begin with Step 1 normalization, then assess current social situation and guide to Step 2"
  - name: new_city_protocol
    condition: "user mentions moving to a new city or starting over socially"
    schedule: "on_demand"
    action: "Skip to Step 2 activity identification and Step 6 three-invite rule"
  - name: social_anxiety_escalation
    condition: "user describes panic, avoidance, or inability to attend social situations"
    schedule: "immediate"
    action: "Reference anxiety-emergency skill and suggest CBT for social anxiety before proceeding with skill-building"
  - name: group_dynamics_help
    condition: "user asks about navigating parties, work events, or group settings"
    schedule: "on_demand"
    action: "Jump to Step 3 side-join technique and Step 8 group dynamics reading"
```
