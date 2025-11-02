# Prisoner's Dilemma Strategies Guide

This guide explains all 15 strategies used in the Iterated Prisoner's Dilemma simulation, with detailed examples of how each strategy behaves.

## Definition of "Nice" vs "Nasty"

We use the **broader definition**:
- **Nice (Green)**: Never defects before the opponent has defected
- **Nasty (Red)**: Can defect before the opponent has defected

Note: Some strategies (like Probers) cooperate on the first move but can defect later even if the opponent hasn't defected yet. These are classified as Nasty under the broader definition.

## Payoff Matrix Reminder

| My Action | Opponent Action | My Payoff | Opponent Payoff |
|-----------|----------------|-----------|-----------------|
| C         | C              | 3         | 3               |
| C         | D              | 0         | 5               |
| D         | C              | 5         | 0               |
| D         | D              | 1         | 1               |

**Key:** C = Cooperate, D = Defect

---

## 1. Always Cooperate (Green - Nice)

**Strategy:** Always cooperates, regardless of opponent's actions.

**Logic:**
- First move: Cooperate
- All subsequent moves: Cooperate

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    C    C    C    C    C    C
Opp:    C    D    D    C    D    C    D    D
Payoff: 3    0    0    3    0    3    0    0
Total: 9 points after 8 rounds
```

**Strengths:** Good against nice strategies, promotes cooperation
**Weaknesses:** Gets exploited by defectors

---

## 2. Always Defect (Red - Nasty)

**Strategy:** Always defects, regardless of opponent's actions.

**Logic:**
- First move: Defect
- All subsequent moves: Defect

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     D    D    D    D    D    D    D    D
Opp:    C    C    D    C    D    C    D    D
Payoff: 5    5    1    5    1    5    1    1
Total: 24 points after 8 rounds (against Always Cooperate)
```

**Strengths:** Exploits cooperators, does well against Always Cooperate
**Weaknesses:** Poor against other defectors (mutual defection = 1 point each)

---

## 3. Tit-for-Tat (Green - Nice)

**Strategy:** Start by cooperating, then copy opponent's last move.

**Logic:**
- First move: Cooperate
- Subsequent moves: Copy opponent's previous action

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    D    D    C    C    C
Opp:    C    D    D    D    C    C    C    C
Me sees: -    C    D    D    D    C    C    C  (opponent's last move)
Payoff: 3    0    1    1    1    3    3    3
Total: 15 points after 8 rounds
```

**Behavior:**
- Against Always Cooperate: Both cooperate every round
- Against Always Defect: Cooperates first, then defects forever
- Against another Tit-for-Tat: Both cooperate every round (mutual cooperation)

**Strengths:** 
- Never defects first (nice)
- Immediately retaliates (not exploitable)
- Quickly forgives (forgiving)

**Weaknesses:** Vulnerable to noise/errors in single-shot games

---

## 4. Suspicious Tit-for-Tat (Red - Nasty)

**Strategy:** Start by defecting, then copy opponent's last move.

**Logic:**
- First move: Defect
- Subsequent moves: Copy opponent's previous action

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     D    C    C    C    C    D    D    D
Opp:    C    C    C    C    D    D    D    D
Me sees: -    C    C    C    C    D    D    D  (opponent's last move)
Payoff: 5    3    3    3    0    1    1    1
Total: 17 points after 8 rounds
```

**Behavior:**
- Against Always Cooperate: Defects first (gets 5), then cooperates
- Against Always Defect: Defects every round (mutual defection)
- Against Tit-for-Tat: Defects first, then cooperates forever after

**Strengths:** Can exploit cooperators on first move
**Weaknesses:** Starts conflict even with cooperative strategies

---

## 5. Tit-for-Two-Tats (Green - Nice)

**Strategy:** Cooperate unless opponent defects twice in a row.

**Logic:**
- First two moves: Always cooperate
- Subsequent moves: Defect only if opponent defected in BOTH of the last two rounds

**Example:**
```
Round:  1    2    3    4    5    6    7    8    9
Me:     C    C    C    C    C    D    D    C    C
Opp:    C    C    D    D    C    D    D    C    D
Me sees: -   -    C    D    D    D    D    D    D  (last 2 opponent moves)
Decision: Always C for first 2, then check if last 2 = (D,D)
Payoff: 3    3    0    0    3    1    1    3    0
```

**Behavior:**
- Against Always Cooperate: Cooperates forever
- Against single defect: Continues cooperating (forgiving)
- Against double defects: Retaliates

**Strengths:** More forgiving than Tit-for-Tat (allows occasional mistakes)
**Weaknesses:** Can be exploited by alternating defect/cooperate

---

## 6. Generous Tit-for-Tat (Green - Nice)

**Strategy:** Like Tit-for-Tat but sometimes forgives defections.

**Logic:**
- First move: Cooperate
- If opponent cooperated: Cooperate
- If opponent defected: Forgive with probability p (default 0.1), otherwise defect

**Example (with 10% forgiveness):**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    D    C    C    D    C
Opp:    C    D    D    D    C    C    D    D
Forgive?: -   N    N    N    Y    -    N    Y  (random forgiveness)
Payoff: 3    0    1    1    3    3    1    0
```

**Behavior:**
- More forgiving than Tit-for-Tat
- Can break cycles of mutual defection with random forgiveness
- Probability of forgiveness can be adjusted

**Strengths:** Can recover from mutual defection cycles
**Weaknesses:** Still exploitable (forgiveness is probabilistic)

---

## 7. Grudger / Never Forgive (Green - Nice)

**Strategy:** Cooperate until opponent defects once, then always defect.

**Logic:**
- First move: Cooperate
- If opponent has EVER defected: Always defect
- If opponent has NEVER defected: Cooperate

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    D    D    D    D    D
Opp:    C    C    C    D    C    C    C    C
Defect seen?: -   -   -   Y   Y   Y   Y   Y
Payoff: 3    3    0    1    0    0    0    0
Total: 7 points (grudge starts after first opponent defect)
```

**Behavior:**
- Against Always Cooperate: Cooperates forever
- Against any defection: Never forgives, always defects after
- "Once bitten, twice shy" mentality

**Strengths:** Strong deterrent against defection
**Weaknesses:** Too unforgiving; can't recover from mutual defection cycles

---

## 8. Naive Prober (Red - Nasty)

**Strategy:** Like Tit-for-Tat but occasionally defects to test opponent.

**Logic:**
- First move: Cooperate
- With probability p (default 0.1): Defect (probe)
- Otherwise: Copy opponent's last move (like Tit-for-Tat)

**Example (with 10% probe probability):**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    D    D    C    C    C
Opp:    C    C    C    D    D    C    C    C
Probe?: -    N    Y    N    N    N    N    N  (random 10% chance)
Payoff: 3    3    5    1    1    3    3    3
```

**Behavior:**
- Acts like Tit-for-Tat most of the time
- Occasionally defects randomly to exploit Always Cooperate
- **Can defect before opponent defects** (on round 3, opponent was still cooperating)
- If opponent retaliates, returns to cooperation

**Strengths:** Can exploit Always Cooperate while maintaining cooperation
**Weaknesses:** Risks breaking cooperation if opponent is retaliatory
**Note:** Classified as **Nasty (Red)** because it can defect before the opponent has defected, violating the broader definition of "nice"

---

## 9. Remorseful Prober (Red - Nasty)

**Strategy:** Like Naive Prober but shows remorse if opponent retaliates after probing.

**Logic:**
- First move: Cooperate
- With probability p: Defect (probe)
- If probed last round and opponent retaliated (defected): Cooperate (remorse)
- Otherwise: Copy opponent's last move

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    C    C    C    D    C
Opp:    C    C    C    D    C    C    C    D
Probe?: -    N    Y    -    -    -    Y    -
Remorse?: -   -    N    Y    -    -    N    Y
Payoff: 3    3    5    0    3    3    5    0
```

**Behavior:**
- Probes like Naive Prober
- If probe leads to retaliation, shows remorse by cooperating
- **Can defect before opponent defects** (same as Naive Prober)
- More likely to maintain cooperation than Naive Prober

**Strengths:** Can exploit cooperators while maintaining cooperation better
**Weaknesses:** More complex logic, still risky
**Note:** Classified as **Nasty (Red)** because it can defect before the opponent has defected, violating the broader definition of "nice"

---

## 10. Pavlov / Win-Stay-Lose-Shift (Blue - Adaptive)

**Strategy:** Repeat last action if it was successful, otherwise switch.

**Logic:**
- First move: Cooperate
- Success means: (C,C) = 3 points OR (D,C) = 5 points
- If successful: Stay with same action
- If not successful: Switch action

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    D    D    D    C    C    C
Opp:    C    C    C    D    D    C    C    C
Outcome: 3    3    5    1    1    3    3    3  (my payoff)
Success?: Y   Y    Y    N    N    Y    Y    Y
Action:   C   C    D    D    D    C    C    C  (stay or switch)
```

**Behavior:**
- Against Always Cooperate: Cooperates forever (C,C is success)
- Against Always Defect: Alternates (C,D is failure, switches to D; D,D is failure, switches back to C)
- Against Tit-for-Tat: Can stabilize to mutual cooperation

**Strengths:** Learns what works, adapts quickly
**Weaknesses:** Can oscillate against defectors

---

## 11. Gradual (Blue - Adaptive)

**Strategy:** Cooperate until opponent defects, then defect a number of times equal to opponent's total defections, followed by two cooperations.

**Logic:**
- First move: Cooperate
- Track opponent's total defections
- When opponent defects: Defect N times (where N = opponent's total defections so far), then cooperate twice
- After retaliation period: Return to cooperation

**Example:**
```
Round:  1    2    3    4    5    6    7    8    9    10   11
Me:     C    C    D    D    D    C    C    C    D    D    C
Opp:    C    C    C    D    C    C    C    D    C    C    C
Opp defects total: 0   0   0   1   1   1   1   2   2   2   2
Retaliate count:  -   -   -   1   0   -   -   2   1   0   -
Payoff: 3    3    0    1    3    3    3    0    0    3    3
```

**Behavior:**
- Proportional retaliation: More defections = longer retaliation
- Reconciliation: Always cooperates twice after retaliation to signal willingness to cooperate
- Can escape mutual defection cycles through reconciliation

**Strengths:** Balanced retaliation with reconciliation
**Weaknesses:** Complex; retaliation period can be long

---

## 12. Adaptive (Blue - Adaptive)

**Strategy:** Adapts based on opponent's recent behavior (memory-based).

**Logic:**
- First move: Cooperate
- Look at last N rounds (default memory = 5)
- If opponent defected more than cooperated: Defect
- Otherwise: Cooperate

**Example (with memory = 5):**
```
Round:  1    2    3    4    5    6    7    8    9    10
Me:     C    C    C    C    C    C    C    D    D    D
Opp:    C    C    C    D    D    D    D    C    C    C
Last 5: -    -    -    -    -    DDDDC  DDDCC  DDCCC  DCCCC
D count: 0   0   0   0   0   4    3     2     2     1
Decision: C   C   C   C   C   C     C     D     D     D
Payoff: 3    3    3    0    0    0    0    3    3    3
```

**Behavior:**
- Short memory: Only considers recent rounds
- Adapts quickly to opponent changes
- Can switch between cooperation and defection based on trends

**Strengths:** Flexible, responds to recent patterns
**Weaknesses:** Short memory may miss long-term trends

---

## 13. Hard Majority (Green - Nice)

**Strategy:** Defect if opponent has defected more than cooperated overall.

**Logic:**
- First move: Cooperate
- Count total defects vs total cooperations in opponent's history
- If defects > cooperations: Defect
- Otherwise: Cooperate

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    C    C    D    D    D    D
Opp:    C    C    D    D    C    C    D    D
Opp C:  1    2    2    2    3    4    4    4
Opp D:  0    0    1    2    2    2    3    4
Decision: D when D > C: Round 5 onwards
Payoff: 3    3    0    0    0    0    1    1
```

**Behavior:**
- Statistical approach: Tracks overall opponent behavior
- Never defects first (nice)
- Once opponent has more defects, always defects

**Strengths:** Responds to overall opponent character
**Weaknesses:** Slow to respond, doesn't forgive

---

## 14. Soft Majority (Green - Nice)

**Strategy:** Like Hard Majority but more forgiving (needs significant majority of defects).

**Logic:**
- First move: Cooperate
- Needs at least 5 rounds of history
- Defect only if defects > cooperations × 1.2 (20% threshold)
- More forgiving than Hard Majority

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     C    C    C    C    C    C    D    D
Opp:    C    C    D    D    C    C    D    D
Opp C:  1    2    2    2    3    4    4    4
Opp D:  0    0    1    2    2    2    3    4
Ratio: -    -    -    -    -    -    0.75  1.0
Decision: Need D > C×1.2, so need D/C > 1.2
Payoff: 3    3    0    0    3    3    0    0
```

**Behavior:**
- More forgiving than Hard Majority
- Allows some imbalance before retaliating
- Gives opponent benefit of the doubt

**Strengths:** More forgiving, allows for occasional mistakes
**Weaknesses:** More exploitable than Hard Majority

---

## 15. Random (Red - Nasty)

**Strategy:** Randomly chooses cooperate or defect with 50/50 probability.

**Logic:**
- Each move: 50% chance to cooperate, 50% chance to defect
- No memory or learning
- Completely unpredictable

**Example:**
```
Round:  1    2    3    4    5    6    7    8
Me:     D    C    D    D    C    C    D    C
Opp:    C    C    C    D    D    C    C    D
(Random choices)
Payoff: 5    3    5    1    1    3    5    0
Total: 23 points (unpredictable)
```

**Behavior:**
- Unpredictable: No pattern
- Can defect first (50% chance)
- Doesn't adapt or learn

**Strengths:** Unpredictable, can't be exploited by pattern-matching strategies
**Weaknesses:** Poor long-term performance, no cooperation

---

## Strategy Performance Summary

| Strategy | Category | First Move | Forgiveness | Exploitability |
|----------|----------|------------|-------------|----------------|
| Always Cooperate | Nice | C | ∞ | High |
| Always Defect | Nasty | D | 0 | None |
| Tit-for-Tat | Nice | C | High | Low |
| Suspicious Tit-for-Tat | Nasty | D | High | Low |
| Tit-for-Two-Tats | Nice | C | Very High | Medium |
| Generous Tit-for-Tat | Nice | C | Very High | Medium |
| Grudger | Nice | C | None | Low |
| Naive Prober | Nasty | C | High | Medium |
| Remorseful Prober | Nasty | C | High | Medium |
| Pavlov | Adaptive | C | Medium | Low |
| Gradual | Adaptive | C | High | Low |
| Adaptive | Adaptive | C | Medium | Medium |
| Hard Majority | Nice | C | Low | Medium |
| Soft Majority | Nice | C | Medium | Medium |
| Random | Nasty | Random | N/A | N/A |

## Key Insights

1. **Nice strategies** (never defect before opponent defects) generally perform better in tournaments
2. **Tit-for-Tat** balances being nice, retaliatory, and forgiving
3. **Always Cooperate** gets exploited but promotes cooperation
4. **Always Defect** exploits cooperators but fails against other defectors
5. **Adaptive strategies** can outperform simple strategies in diverse environments
6. **Random** performs poorly due to lack of cooperation
7. **Testing strategies (Probers)** are classified as nasty because they can defect before opponent defects, even though they start by cooperating

---

For more information, see the main README.md or run the simulation to see actual tournament results!

