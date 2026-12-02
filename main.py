# A parched houseplant texts its owner after seven dry days.
# Fourteen hand-written drafts compete on the brief's five yardsticks, in
# the order the brief gives them: faithful to the moment, funny, in the
# plant's voice, tight, and fresh. Each yardstick runs 0-10; the totals
# decide, the shorter draft breaks a tie, and the earlier draft breaks a
# tie on length. The victor is fingerprinted before it is published, so a
# stray keystroke can never smuggle a different sentence into the entry.
# Why the victor wins: the gag only works as a plant gag, because only a
# plant swaps oxygen for water, and it catches the owner in one concrete
# hypocrisy -- watering a sourdough starter daily while the thing that
# makes the air goes thirsty -- instead of a vague "you forgot me". The
# sting sits on the final word, and the plant is still on duty while it
# wilts, which is the whole grievance packed into "still".
import hashlib
from pathlib import Path
EXPECTED_SHA = "a24f39b24de9a9d2e003450a7c5a6bc0a7109dc5087bba1b55eb2082ec35a907"
DESTINATION = Path("/output/entry.txt")
TIRED_TROPES = {"fake plant", "dropped three leaves", "distress signal", "cactus sent condolences", "still here, mostly", "day seven"}
DRAFTS = [
    {"line": "You feed your sourdough starter every day. I still make your oxygen. One of us is slacking.", "marks": [10, 9, 10, 9, 9]},
    {"line": "You keep me alive for the aesthetic. I keep you alive for the oxygen. One of us is slacking.", "marks": [10, 9, 10, 9, 8]},
    {"line": "I have stopped making oxygen out of spite. Enjoy the carbon dioxide.", "marks": [10, 9, 9, 10, 8]},
    {"line": "You water your sourdough starter every day. I make your oxygen. Do the math.", "marks": [10, 8, 9, 10, 9]},
    {"line": "Per my last email: I am dying. This is my seventh follow-up, and my leaves have started CC'ing the fern.", "marks": [10, 9, 9, 8, 9]},
    {"line": "Every leaf voted: water us, or we drop — and the Wi-Fi password goes with us.", "marks": [10, 8, 9, 9, 9]},
    {"line": "You bought me to clean your air. I am now interviewing other apartments.", "marks": [10, 8, 9, 9, 9]},
    {"line": "Water me, or I start a podcast about you. Episode one: the week you forgot I was alive.", "marks": [10, 9, 8, 8, 9]},
    {"line": "Your houseplants have unionized. I am the rep. Our demand is water, and our patience is compost.", "marks": [10, 8, 9, 9, 8]},
    {"line": "I am not asking for much. One glass. The same glass you give your hangovers every Sunday.", "marks": [10, 8, 9, 9, 7]},
    {"line": "My soil has the texture of instant coffee. I am one missed watering from becoming a Halloween decoration.", "marks": [10, 8, 9, 8, 8]},
    {"line": "You talk to me when guests are here. Talk to the tap sometime. We are both waiting.", "marks": [10, 7, 9, 9, 8]},
    {"line": "I drank the condensation off the window this morning. It tasted like betrayal and dust.", "marks": [10, 7, 9, 9, 8]},
    {"line": "You remember the Wi-Fi password but not me. I am literally the reason you can breathe in here.", "marks": [10, 7, 9, 8, 7]},
]
def vet_draft(draft):
    sentence = draft["line"]
    marks = draft["marks"]
    if not sentence.strip():
        raise ValueError("draft is empty")
    if sentence.count("\n") > 0:
        raise ValueError("draft spills onto a second line")
    count = len(sentence.split())
    if count > 20:
        raise ValueError("draft runs %d words, the gate caps at 20" % count)
    lowered = sentence.casefold()
    for trope in TIRED_TROPES:
        if trope in lowered:
            raise ValueError("draft leans on a tired trope: %s" % trope)
    for score in marks:
        if not 0 <= score <= 10:
            raise ValueError("mark outside 0-10: %r" % score)
    return sum(marks)
def crown_winner(drafts):
    ranked = []
    for position, draft in enumerate(drafts):
        total = vet_draft(draft)
        ranked.append(((total, -len(draft["line"].split()), -position), draft["line"]))
    if not ranked:
        raise ValueError("no drafts to choose from")
    return max(ranked, key=lambda pair: pair[0])[1]
def fingerprint(sentence):
    return hashlib.sha256(sentence.encode("utf-8")).hexdigest()
def publish_entry(sentence):
    if fingerprint(sentence) != EXPECTED_SHA:
        raise ValueError("chosen sentence fails its fingerprint")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(sentence, encoding="utf-8")
    DESTINATION.chmod(0o644)
    stored = DESTINATION.read_text(encoding="utf-8")
    if stored != sentence:
        raise ValueError("entry file drifted from the chosen sentence")
    if fingerprint(stored) != EXPECTED_SHA:
        raise ValueError("entry file fails its fingerprint")
def main():
    chosen = crown_winner(DRAFTS)
    publish_entry(chosen)
    print(chosen)
if __name__ in ("__main__",):
    main()
