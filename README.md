# Beat the Bookie: league-graph model (Danica Lindsay)

## Files
| File | What it is | Source |
|---|---|---|
| `btb_league_graph.ipynb` | The notebook: data import, cleaning, features, graph network, evaluation, final predictions | own work |
| `predictions.csv` | Final H/D/A predictions in the sample-submission format | output |
| `predictions_with_probabilities.csv` | Same, with P(H), P(D), P(A) and the graph's expected goals | output |
| `epl-training.csv`, `epl-test.csv` | Provided by the module | Moodle |
| `E0_2627.csv` | Premier League 2026/27 up to 3 Dec 2026, betting-odds columns removed | football-data.co.uk (`mmz4281/2627/E0.csv`) |
| `openfootball_e0_e1.csv` | Premier League and Championship results 2000/01 to 2026/27, parsed by `parse_openfootball.py` | github.com/openfootball/england |
| `EPL_shot_data.rds` | Understat shot-level xG, Premier League 2014/15 to Sep 2025 | github.com/JaseZiv/worldfootballR_data (release `understat_shots`) |
| `stadiums.csv` | Ground coordinates (7 clubs added by hand in the notebook) | github.com/jokecamp/FootballData |
| `transfermarkt/` | Transfermarkt games, line-ups, player values, players, clubs (snapshot to 6 July 2026). `game_lineups.csv.gz` (120 MB) is too big for GitHub: the notebook downloads it automatically on the first run | github.com/dcaribou/transfermarkt-datasets |
| `new_data/` | Cached downloads and fits for sections 2.7, 3.4 and 4.4: Fantasy Premier League player data, Wikidata grounds, Dixon–Coles fits. Delete a file to re-download or refit it | vaastav/Fantasy-Premier-League, fantasy.premierleague.com/api, query.wikidata.org |
| `gnn_cache_v3.pkl` | Saved graph-network outputs so the notebook runs in about a minute; delete it to retrain (about 20 minutes on a laptop CPU) | output |
| `btb_league_graph_with_outputs.html` | The whole notebook with every output and plot, viewable in a browser without running anything | output |
| `figures/` | Plots for the report | output |

## Running
1. `pip install pandas numpy scikit-learn scipy matplotlib torch pyreadr ipykernel`
2. Open `btb_league_graph.ipynb` in VS Code or Jupyter, choose that Python as the kernel, and Run All. The first run downloads
   the Transfermarkt line-up file (about 2 minutes extra); after that a full run takes about a minute.
3. To just read the results, open `btb_league_graph_with_outputs.html` in a browser.
4. `download_extra_data()` re-fetches the other extra sources if any are missing.

## References for the report
- Passeri, Rosseti & Paes (2026). Predicting Soccer Match Outcomes with Heterogeneous Graph Neural Networks. SN Computer Science 7:720.
- Schlichtkrull et al. (2018). Modeling Relational Data with Graph Convolutional Networks. ESWC.
- Hubáček, Šourek & Železný (2019). Learning to predict soccer results from relational data with gradient boosted trees. Machine Learning 108.
- Constantinou & Fenton (2012). Solving the problem of inadequate scoring rules for assessing probabilistic football forecast models. J. Quant. Anal. Sports 8(1).
- Maher (1982). Modelling association football scores. Statistica Neerlandica 36(3).
- Elo ratings for football: Hvattum & Arntzen (2010). Using ELO ratings for match result prediction in association football. Int. J. Forecasting 26(3).

## GenAI use
The assignment is UCL Category 2 (assistive use). Claude helped with data collection, code and analysis for this strand; acknowledge this in the report as the module requires.
