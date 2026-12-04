# PawPrint Adventure Project Roadmap

## Sprint 1
- [x] Create the project repository
- [ ] Review and try to run an existing Python codebase related to the project
- [ ] Record what parts could help and what parts would not fit
- [ ] Plan the main game features

## Codebase Review
I’ll add my findings here after reading and trying to run the code.

## Existing Python Codebase Review

- **Repository:** `sebastian-ahmed/adventure_game`
- **Files reviewed:** `README.md`, `game.py`, and `levels.json`
- **Run attempt:** I ran `python3 game.py` on my Mac. The game launched, and I chose `level1` and the default “no” for disabling damage.
- **What I observed:** The game has connected locations, directional movement, a locked door, an inventory, and a health display. I moved from `loc0` to `location1`. Commands such as `go`, `look`, and `hint` are entered in the terminal.
- **How this relates to my project:** The locations and locked door could inspire how players explore and follow clues to help a lost pet get home.
- **My assessment:** I can use those ideas as inspiration, but I’ll keep my game simpler and build its features for PawPrint Adventure.
- **Issue noticed:** Answering “yes” to disabling damage caused an error; choosing “no” let the game continue.
