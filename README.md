# Card Rogue 🎰

A roguelike deck-building poker game. Combine poker hands with powerful modifiers to climb through increasingly difficult antes and reach the highest score!

## Overview

**Card Rogue** is a roguelike card game where you:
- Play through **8 Antes**, each with escalating targets
- Score points by making **poker hands**
- Build your deck with **Modifiers** that boost your scoring
- Strategically use **Discards** to improve your hands
- Reach target scores to progress to the next ante

## How to Play

```bash
python balacktrak.py
```

### Game Flow

1. **Each Ante**, you get 5 hands and 5 discards
2. **Draw 5 cards** from the deck
3. **Decide which cards to discard** and redraw (limited uses)
4. **Score points** based on your poker hand type
5. **Modifiers multiply** your score before final calculation
6. **Reach the target score** to advance to the next ante
7. **Visit the shop** between antes to add new modifiers

### Poker Hands & Scores

| Hand | Base Score |
|------|-----------|
| High Card | Card values |
| Pair | +10 |
| Two Pair | +20 |
| Three of a Kind | +30 |
| Straight | +50 |
| Flush | +75 |
| Full House | +100 |
| Four of a Kind | +150 |
| Straight Flush | +200 |

## Modifiers

Build your power with permanent modifiers that apply to ALL future hands!

| Modifier | Effect |
|----------|--------|
| **Chip Boost** | Add flat +40 chips |
| **Mult Boost** | Multiply score by 1.5x |
| **Double** | Double both chips AND multiplier (x2) |
| **Catalyst** | Scaling bonus (+1.2x multiplier) |

### How Modifiers Work

Each modifier you pick persists throughout the run:
- **Chips** = Base scoring value
- **Multiplier** = Applied after all chips are calculated
- **Formula**: `Final Score = (Base Chips + Chip Modifiers) × (Multiplier)`

Example:
- Poker hand gives 100 chips
- You have +30 chips and x2 mult modifiers
- Final: (100 + 30) × 2 = **260 points**

## Game Strategy

🎯 **Early Antes**: Focus on scoring any valid hand
🔧 **Build Synergies**: Pick modifiers that combo (mult boosters scale with chip boosters)
⚠️ **Manage Discards**: Don't waste them; save for high-value hands
📈 **Scale**: Double and Mult boosters get more powerful as you progress

## Features

✨ **8 Antes** with escalating difficulty
🎲 **5 Unique Modifiers** to build synergistic combos
♠️ **Complete Poker Hand System** (all 9 hand types)
🎪 **Shop System** that offers new modifiers between antes
📊 **Roguelike Progression** - each run is unique
🔄 **Discard System** - strategic card management