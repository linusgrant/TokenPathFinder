# Token Path Pathfinder

Token Path Pathfinder is a solo experiment in mimicking the early stages of a Web3 utility tool. It charts simulated paths across multiple token ecosystems, helping me prototype ideas for routing, spotting value corridors, and tracking theoretical swaps when the markets are thin.

## Vision
- Offer a CLI-driven sketchpad for generating token path scenarios.
- Treat the output as conversation starters for deeper swap-routing research.
- Keep everything purely fictional so I can iterate fast without real-world risk.

## Repository Layout
- `src/`: Python helpers that generate random token path data and narrative cues.
- `docs/`: Notes about what the solo project plans to build next.
- `.gitignore`: Keeps cache files, editor cruft, and temp dirs out of commits.

## Next Tasks
1. Flesh out the random path generator with more constraints.
2. Add a lightweight reporting template for sharing token path stories.
3. Capture an initial milestone write-up in `docs/diary.md`.

## Usage
1. `python src/token_path_planner.py` to see a handful of simulated token paths.
2. Update `src/config.py` with new defaults before rerunning if you want more spots or longer stories.
