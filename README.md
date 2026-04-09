# RPG Character Builder 

A Python function that creates and validates RPG characters with stats.

## What it does

- Validates the character name (type, length, spaces)
- Validates three stats: Strength, Intelligence, Charisma
- Stats must be between 1-4 and sum to exactly 7
- Returns a visual character sheet with dot bars

- ## Example

```python
create_character("ren", 4, 2, 1)
```

Output:
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
