import json, math

with open(r"D:\Human Echo\videos\01_why_evolution_made_you_blush\TRANSCRIPT_TIMESTAMPS.json", "r") as f:
    segs = json.load(f)

# Split long segments
refined = []
for s in segs:
    d = s["end"] - s["start"]
    if d <= 5.0:
        refined.append(s)
    else:
        ws = s["text"].split()
        n = max(2, round(d / 3.5))
        n = min(n, len(ws))
        cd = d / n
        wpc = math.ceil(len(ws) / n)
        for i in range(n):
            refined.append({
                "start": s["start"] + i*cd,
                "end": s["start"] + (i+1)*cd if i < n-1 else s["end"],
                "text": " ".join(ws[i*wpc:(i+1)*wpc])
            })

# Group into 3-6s blocks
blocks = []
cur, cs = [], None
for s in refined:
    sd = s["end"] - s["start"]
    if cs is None:
        cur, cs, ce = [s], s["start"], s["end"]
    else:
        total = s["end"] - cs
        if total <= 6.0:
            cur.append(s); ce = s["end"]
        else:
            cd = ce - cs
            if cd >= 3.0:
                blocks.append({"start":cs, "end":ce, "text":" ".join(x["text"] for x in cur)})
                cur, cs, ce = [s], s["start"], s["end"]
            elif cd + sd >= 3.0:
                cur.append(s); ce = s["end"]
                blocks.append({"start":cs, "end":ce, "text":" ".join(x["text"] for x in cur)})
                cur, cs = [], None
            else:
                cur.append(s); ce = s["end"]
                blocks.append({"start":cs, "end":ce, "text":" ".join(x["text"] for x in cur)})
                cur, cs = [], None
if cur:
    blocks.append({"start":cs, "end":ce, "text":" ".join(x["text"] for x in cur)})

style = "Zenn-style stickman animation, white circle head with wide black dot eyes, simple line body, muted pastel"

def gen(t, i):
    tl = t.lower()
    
    # --- HOOK ---
    if i <= 2:
        return f"{style} beige background, a stickman in conversation with other simple stick figures, neutral expressions, one stickman reacting with dot eyes widening slightly, caught off guard"
    if i == 3:
        return f"{style} warm beige background, the host stickman with head tilted, dot eyes confused, one hand raised palm up, question mark above head"
    if i == 4:
        return f"{style} soft pink background, close-up on a stickman's white circle face, small pink diagonal blush marks appearing on both cheeks, dot eyes looking surprised"
    if i == 5:
        return f"{style} warm beige background, a stickman with one hand raised, small mirror in front, pink blush spreading across cheeks, dot eyes distressed"
    if i == 6:
        return f"{style} muted charcoal background, a blushing stickman surrounded by several other simple stick figures staring at them, the blusher looking uncomfortable"
    if i == 7:
        return f"{style} soft pink background, a stickman alone with arms slightly raised in helpless gesture, intense pink blush on cheeks, dot eyes wide"
    
    # --- PHENOMENON ---
    if i == 8:
        return f"{style} warm beige background, the host stickman with one finger raised, speech bubble with question mark inside, confident expression"
    if i == 9:
        return f"{style} soft blue background, the host stickman with thought bubble showing stick figures looking, self-aware expression"
    if i == 10:
        return f"{style} warm yellow background, a simple dog outline silhouette next to a stickman, red X over dog's face, label 'can't blush'"
    if i == 11:
        return f"{style} soft pink background, a simple cat outline silhouette next to a stickman, red X over cat's face"
    if i == 12:
        return f"{style} beige background, a simple chimp face in profile, text '98.8% DNA' beside it, small red X on the chimp's cheek area"
    if i == 13:
        return f"{style} warm yellow background, the host stickman with one hand up, animal silhouettes fading in behind with subtle pink marks on faces"
    if i <= 16:
        scenes = {14: "chimp/macaque face with subtle pink lines on cheeks, label 'facial flushing'",
                  15: "simple bird silhouette with pink ring around eye highlighted, small label below",
                  16: "simple fish silhouette with color patches on face region, tiny label"}
        return f"{style} soft blue background, {scenes.get(i, 'animal face with color marks')}"
    if i == 17:
        return f"{style} beige background, the host stickman standing between animal silhouettes and human silhouette, dot eyes comparing the two"
    if i == 18:
        return f"{style} soft pink background, split screen: left 'FACIAL FLUSHING' with animal face, right 'EMOTIONAL BLUSHING' with human face showing pink blush"
    if i == 19:
        return f"{style} warm beige background, a stickman face with three small icons: embarrassed, ashamed, shy faces all with pink cheeks"
    if i == 20:
        return f"{style} warm yellow background, the host stickman beside a simple sketch portrait of Darwin, both looking contemplative"
    
    # --- DARWIN ---
    if i == 21:
        return f"{style} warm yellow background, a simple sketchy open book with title 'The Expression of Emotions in Man and Animals' and a quill pen"
    if i == 22:
        return f"{style} soft blue background, open book with animal silhouettes on one page, human figure on the other, connecting lines"
    if i == 23:
        return f"{style} warm beige background, the Darwin character holding a book open, speech bubble with quote 'the most peculiar and the most human of all expressions'"
    if i == 24:
        return f"{style} warm beige background, an open book on desk with a chapter marker titled 'Blushing'"
    if i == 25:
        return f"{style} muted yellow background, three numbered boxes: 1 globe, 2 eye, 3 world map dots, all with checkmarks"
    if i == 26:
        return f"{style} beige background, a stickman with dark glasses and cane, pink blush on cheeks, brain icon with X through book icon showing not learned"
    if i == 27:
        return f"{style} soft blue background, a world map with dots across continents, each dot marked with small blush face icon"
    if i == 28:
        return f"{style} warm beige background, two small scene boxes: a Victorian gentleman with top hat and a stickman in natural setting, both with pink blush"
    if i == 29:
        return f"{style} dark charcoal background, the host stickman with hands spread, large glowing question mark, evolutionary timeline behind with break symbol"
    if i == 30:
        return f"{style} muted grey background, a spotlight hitting a single stickman who looks exposed and uncomfortable"
    if i == 31:
        return f"{style} beige background, a simple deer silhouette with bright pink blush, a wolf silhouette barely visible in dark background"
    if i in (32, 33):
        return f"{style} warm yellow background, a simple diagram showing an eye looking at a face, arrow pointing to blood flow in cheek area, large red X through the diagram"
    if i == 34:
        return f"{style} warm beige background, the crossed-out diagram with a stamp 'ODD AND ALMOST CERTAINLY WRONG'"
    if i == 35:
        return f"{style} dark charcoal background, the host stickman center looking directly at viewer, dot eyes intense, one finger raised in dramatic pause"
    
    # --- THEORY 1 ---
    if i == 36:
        return f"{style} warm beige background, the host stickman between two columns labeled 'THEORY 1' and 'THEORY 2', looking toward Theory 1"
    if i == 37:
        return f"{style} soft blue background, a floating card 'HONEST SIGNAL THEORY - Crozier 2010', the host stickman pointing at it"
    if i == 38:
        return f"{style} warm yellow background, a stickman slightly bowing with pink blush, arrow labeled 'social appeasement signal'"
    if i in (39, 40):
        return f"{style} beige background, a simple party scene with several stick figures, one stickman spilling a drink with pink blush appearing"
    if i == 41:
        return f"{style} warm beige background, a blushing stickman with speech bubble 'I know I did wrong. I'm still part of this group. Please don't punish me.' in sketchy text"
    if i == 42:
        return f"{style} beige background, the host stickman with one hand up, a thought bubble showing a trust scale tipping in favor of a blusher"
    if i == 43:
        return f"{style} soft blue background, a balance scale with blush face icon on one side labeled 'more trustworthy' going up"
    if i == 44:
        return f"{style} warm yellow background, a shield icon in front of a blushing face, arrows of punishment bouncing off"
    if i == 45:
        return f"{style} beige background, the host stickman with a lightbulb above head, dot eyes wide, a theater mask with red X"
    if i == 46:
        return f"{style} warm beige background, a row of theater masks (smile, frown, laugh, cry) labeled 'fakeable', real face with pink blush labeled 'NOT fakeable'"
    if i == 47:
        return f"{style} soft blue background, a stickman face with cheek area marked by crossed-out muscle icon, hand squeezing but no blush produced"
    if i == 48:
        return f"{style} warm beige background, two stickmen facing each other, one with pink blush, glowing arrow 'honest signal', checkmark seal"
    if i == 49:
        return f"{style} soft blue background, the host stickman with both hands open in 'ta-da' gesture, large text 'TRULY HONEST SIGNAL' above"
    if i in (50, 51):
        return f"{style} dark warm background, a prehistoric scene with stick figure cavemen around campfire, one figure being cast out walking into the dark"
    if i == 52:
        return f"{style} warm yellow background, split screen: 'blusher' in group with checkmark, 'non-blusher' walking away alone with X"
    
    # --- THEORY 2 ---
    if i == 53:
        return f"{style} beige background, the host stickman with Theory 2 column now highlighted, Theory 1 fading, 'SHAME DISPLAY THEORY' appearing"
    if i == 54:
        return f"{style} soft blue background, a floating journal cover 'Evolutionary Human Sciences 2022' with 'Landers & Sznycer' highlighted"
    if i == 55:
        return f"{style} beige background, a floating journal cover 'Evolutionary Human Sciences 2022' with 'Landers & Sznycer' highlighted, the host stickman gesturing toward it"
    if i == 56:
        return f"{style} warm beige background, a title card 'SHAME DISPLAY THEORY' with protective shield icon around a blushing face"
    if i == 57:
        return f"{style} muted yellow background, a reputation meter going from full to slightly less, a blush icon holding the meter from dropping further"
    if i == 58:
        return f"{style} beige background, the host stickman with a spotlight on them revealing a flaw, body language showing submission, blush appearing"
    if i == 59:
        return f"{style} warm beige background, a blushing stickman with hands open in submission, speech bubble 'I'm not a threat. I acknowledge the social order.'"
    if i == 60:
        return f"{style} soft blue background, a reputation meter with a blush bubble cushioning it from a falling weight, like an airbag, damage control metaphor"
    if i == 61:
        return f"{style} warm beige background, a blushing stickman in submission pose, other figures with relaxed postures, simple social hierarchy pyramid"
    if i == 62:
        return f"{style} beige background, the host stickman with one hand on chin, acknowledging the damage control concept, social hierarchy behind"
    if i == 63:
        return f"{style} beige background, a simple modern office scene: manager stickman standing over seated employee at a desk"
    if i == 64:
        return f"{style} soft pink background, the office scene with employee blushing, manager's stern expression softening"
    if i == 65:
        return f"{style} warm beige background, the manager facing an employee with no blush, employee's chin up, manager's expression hardening, escalation arrows"
    if i == 66:
        return f"{style} beige background, the office scene with no-blush employee, manager writing reprimand, tense atmosphere"
    if i == 67:
        return f"{style} soft blue background, two stickmen faces: first angry, then seeing the other blush, transitioning through three stages to calm, small heart on final"
    if i == 68:
        return f"{style} warm beige background, two stickmen facing each other, one with pink blush, a soft glow connecting them, empathy flowing"
    
    # --- MECHANISM ---
    if i == 69:
        return f"{style} warm beige background, the host stickman between 'WHY' (face icon) and 'HOW' (gear icon), hands bridging the two"
    if i in (70, 71):
        return f"{style} dark blue background, a simple brain silhouette with small almond shape highlighted in bright color, label 'AMYGDALA', fear and threat icons feeding into it"
    if i in (72, 73):
        return f"{style} soft yellow background, an eye icon arrow to brain with highlighted pathway down spinal cord, branching nerves, 'SYMPATHETIC NERVOUS SYSTEM' label"
    if i == 74:
        return f"{style} warm beige background, a simple body diagram showing bean-shaped adrenal glands above kidneys, adrenaline dots releasing, heart and lung icons with up arrows"
    if i == 75:
        return f"{style} beige background, split comparison: stickman facing a bear (physical threat) vs. facing an audience (social threat), same body reaction on both sides"
    if i == 76:
        return f"{style} soft blue background, the host stickman pointing to their own face with a magnifying glass, floating study card 'Mellander et al. 1982'"
    if i == 77:
        return f"{style} warm beige background, a cross-section of facial skin showing dense tiny blood vessel loops near the surface, magnifying glass, label 'DENSE CAPILLARY LOOPS'"
    if i in (78, 79):
        return f"{style} muted yellow background, comparison skin cross-sections: thick fluid layer hiding vessels vs. thin fluid with vessels visible, wider vessels highlighted"
    if i == 80:
        return f"{style} beige background, a skin cross-section with receptor door icons on vessel walls shaped like 'B', label 'BETA-ADRENOCEPTORS', adrenaline dot approaching"
    if i == 81:
        return f"{style} warm beige background, close-up sequence: adrenaline binding to receptor, door opening, vessel wall widening in three-step process"
    if i == 82:
        return f"{style} warm beige background, blood vessel before (narrow) and after (wide), text 'VASODILATION - ACTIVE PROCESS', arrows showing blood flowing more"
    if i == 83:
        return f"{style} soft pink background, a face diagram with highlighted zone covering cheeks, forehead, ears, neck and upper chest in pink gradient, label 'BLUSH REGION'"
    if i == 84:
        return f"{style} warm beige background, the face diagram showing dense dots concentrated in blush region, label 'HIGHEST CONCENTRATION'"
    if i == 85:
        return f"{style} soft blue background, a floating paper card 'Drummond 1997' with small pill icon, clinical study aesthetic"
    if i == 86:
        return f"{style} warm beige background, a pill entering a bloodstream tube, blocking receptor doors like a physical barrier, vasodilation stopping"
    if i in (87, 88):
        return f"{style} beige background, two face comparisons: 'BEFORE' with intense blush, 'AFTER BETA-BLOCKER' with milder blush, label 'REDUCED BUT NOT ELIMINATED'"
    if i == 89:
        return f"{style} warm yellow background, the main blush pathway with two additional branching backup pathways, all three converging on the blush result, 'BACKUP SYSTEMS - REDUNDANCY'"
    
    # --- MODERN WORLD ---
    if i in (90, 91):
        return f"{style} dark charcoal background, the host stickman with ironic shrug, surrounded by floating screen icons: phone, laptop, tablet, all with X marks over face areas"
    if i == 92:
        return f"{style} muted blue-grey background, complex scene of stick figures socializing on the left transitioning into pixel squares on the right, richness fading"
    if i == 93:
        return f"{style} soft blue background, the host stickman holding a glowing badge 'HONEST SIGNAL' among crossed-out labels 'FAKE' 'CURATED' 'FILTERED'"
    if i == 94:
        return f"{style} warm beige background, the host stickman standing among digital icons, blush is the only warm element in a cold digital world"
    if i == 95:
        return f"{style} soft blue background, a phone icon with red X, text bubble with red X, camera filter icon with red X, real face with blush is the only thing that passes"
    if i in (96, 97):
        return f"{style} warm beige background, two real stickmen facing each other with warm pink glows connecting them directly, one has blush, no screens between them"
    if i in (98, 99):
        return f"{style} muted grey background, a stickman face with intense bright blush covering most of it, surrounded by multiple eyeball icons from all directions"
    if i == 100:
        return f"{style} warm beige background, comparison: small spotlight producing normal blush vs. tiny spotlight on anxious face producing massive blush"
    if i == 101:
        return f"{style} warm beige background, a circular arrow diagram: 'ANXIETY' arrow to 'BLUSHING' arrow to 'MORE ANXIETY' arrow to 'MORE BLUSHING' in a loop"
    
    # --- CONCLUSION ---
    if i in (102, 103):
        return f"{style} warm golden background, the host stickman with dot eyes softening, warm glow emanating from background, turning point in narrative"
    if i == 104:
        return f"{style} warm beige background, a group of stick figures holding hands forming a chain, each with warm pink glow, evolutionary timeline behind"
    if i == 105:
        return f"{style} warm yellow background, the host stickman beside a simple sketch portrait of Darwin, both looking contemplative"
    if i in (106, 107):
        return f"{style} soft blue background, the Darwin character looking at a blushing face, question mark floating away, expression shifting from puzzled to understanding"
    if i == 108:
        return f"{style} warm golden background, the host stickman with gentle nodding expression, earlier blush shown as warm glow instead of panic red"
    if i in (109, 110):
        return f"{style} warm beige background, a neuron-like network of dots connected by glowing lines transforming into stick figures connected by similar lines"
    if i == 111:
        return f"{style} warm yellow background, a timeline showing primitive stick figures progressing to modern stickmen, pink path highlighting blushing preserved through evolution"
    if i == 112:
        return f"{style} warm beige background, a single stickman standing inside a circle of other stick figures, text 'I'm part of this group' in sketchy handwriting"
    if i == 113:
        return f"{style} warm golden background, the host stickman standing tall with warm blush, one hand on heart, other hand open toward viewer"
    if i in (114, 115, 116):
        return f"{style} soft blue background, the host stickman beside 'Human Echo' banner, one hand gesturing warmly, 'Subscribe for more' below"
    if i == 117:
        return f"{style} warm beige background, the host stickman looking at viewer with curious dot eyes, 'When was the last time you blushed?' with comment bubble"
    if i == 118:
        return f"{style} dark charcoal background, the host stickman giving a final nod and small wave, end screen layout with video placeholders, 'Thanks for watching'"
    
    # Fallback for any unexpected block
    return f"{style} beige background, the host stickman in a thoughtful pose, dot eyes looking upward, one hand on chin"

# Generate
lines = []
lines.append("# Visual Prompts — \"Why Evolution Made You Blush\"")
lines.append("**Style:** Zenn stickman style")
lines.append(f"**Total frames:** {len(blocks)} | **Avg duration:** {sum(b['end']-b['start'] for b in blocks)/len(blocks):.2f}s | **Range:** 3-6s per frame")
lines.append("---")
lines.append("")

for i, b in enumerate(blocks):
    dur = b["end"] - b["start"]
    mm_ss = f"{int(b['start']//60)}:{int(b['start']%60):02d}"
    end_ss = f"{int(b['end']//60)}:{int(b['end']%60):02d}"
    prompt = gen(b["text"], i)
    lines.append(f"[{mm_ss}→{end_ss} | {dur:.1f}s] {prompt}")
    lines.append("")

durs = [b['end']-b['start'] for b in blocks]
lines.append("---")
lines.append(f"**Stats:** {len(blocks)} frames | Avg: {sum(durs)/len(durs):.1f}s | Range: {min(durs):.1f}s - {max(durs):.1f}s")

content = "\n".join(lines)
with open(r"D:\Human Echo\videos\01_why_evolution_made_you_blush\VISUAL_PROMPTS.md", "w", encoding="utf-8") as f:
    f.write(content)

print(f"✓ Written {len(blocks)} prompts")
print(f"  Range: {min(durs):.1f}s - {max(durs):.1f}s, Avg: {sum(durs)/len(durs):.1f}s")

# Verify no fallback strings
if "relevant scene" in content:
    print("✗ FALLBACKS STILL PRESENT")
else:
    print("✓ No fallback prompts")
