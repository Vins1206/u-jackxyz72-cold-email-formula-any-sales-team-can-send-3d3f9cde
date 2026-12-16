import os

# Candidates considered: classic problem-agitate-solve, question-led,
# breakup email, video-audit offer, and this trigger + peer-proof formula.
# Chosen: example-filled placeholders (fill in seconds), four distinct
# subject angles, one exact low-friction CTA, useful follow-up.

ENTRY = """SUBJECT - pick one:
1. [Company] + [outcome]?
2. Saw [trigger] at [Company]
3. How [peer] cut [pain] [x]%
4. [Name], an idea for [pain]

Hi [Name],

Saw [trigger: e.g. you're hiring 6 reps / just launched X] - congrats. Teams at that stage usually tell us [pain in their words: e.g. reps lose Fridays chasing approvals], so we built [Product] to [outcome: cut that to 10 minutes] without [feared hassle: switching tools].

[Peer company], a [size/industry] team like yours, got [result + timeframe: e.g. 31% fewer delays in 6 weeks].

Reply "send" and I'll share a 3-bullet plan for [Company] first - no deck, and no call unless you ask for one.

[Your name], [Title]

FOLLOW-UP (Day 3, same thread):
Floating this up, [Name] - should I (1) send the 3-bullet plan, (2) check back next quarter, or (3) close the loop? Just reply with a number; no hard feelings either way.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
