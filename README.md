# Mario Superstar Baseball stats glossary

These are the stats we use to measure Mario Superstar Baseball netplay players and characters. Every number comes from the Project Rio database, which logs about 50,000 games: box scores, every pitch, every ball in play and every runner. Some of these stats have been created before by others, and some are new.

- **Modes covered:** Superstars Off (star swings on, superstar characters off), Superstars On (both on), Big Balla (star swings off, superstar characters on), plus league play such as NNL and the All-Star streamer league.
- **How comparisons work:** a player is compared with everyone else in the same mode, because the modes play very differently. "vs normal" or "vs league" means the player's rate divided by, or minus, the mode's average.
- **Character comparisons:** a player's results with a character are compared with every other player's results with that same character, so a weak character doesn't make a good player look bad.
- **Practice games are left out.** Ranked, tournament and official league games are kept.

## Contents

- [Batting results](#batting-results)
- [Plate approach](#plate-approach)
- [Contact quality and timing](#contact-quality-and-timing)
- [Star swings](#star-swings)
- [Pitching](#pitching)
- [Fielding](#fielding)
- [Value, matchups and drafting](#value-matchups-and-drafting)
- [Data notes](#data-notes)

## Batting results

These use the standard baseball formulas, scaled to each mode's run environment.

| Stat | What it means |
| --- | --- |
| AVG / OBP / SLG / OPS | Standard batting average, on-base, slugging and their sum. Plate appearances are counted as at-bats + walks + hit-by-pitches + sac flies. |
| ISO | Isolated power: slugging minus average. Extra bases per at-bat. |
| OPS+ | OPS against the mode average, where 100 is average and 120 is 20% better. |
| wRC+ | Weighted runs created per plate appearance against the league average, where 100 is average. Each outcome is weighted by its run value. It's the batting stat most tied to winning (r = .93 with win %). |
| wRAA | Weighted runs above average: total batting runs a hitter added beyond an average hitter in the same playing time. Used to rank the greatest single seasons. |
| xRuns | Expected runs from contact. Every ball in play is valued by what balls with the same flight usually produce (landing spot, hang time, height, power, angles, batter speed, teammates on base with chemistry links). It removes fielding luck and game situation. |
| HR per game | Home runs per game played. |
| OPS vs field with the same character | A player's OPS with one character minus everyone else's OPS with that character. It shows who a player hits best with, not just who is strong. |

## Plate approach

Rio records whether each pitch was in the strike zone, which side of the plate it was on, the count, and the swing type (slap, charge, star or bunt).

| Stat | What it means |
| --- | --- |
| Chase rate | Share of pitches outside the strike zone that the batter swings at. |
| Chase by count | Chase rate in each count. Some patient hitters chase far less early but expand to league level once they're ahead in the count. |
| Whiff rate | Share of swings that miss. |
| Contact on strikes | Share of swings at strikes that make contact. |
| Strikes taken | Share of strike-zone pitches the batter lets go by. |
| First-pitch swing / balls taken | How often the batter swings at the first pitch, and how often a first-pitch ball is taken. Across Stars Off, 53% of first pitches are strikes and batters swing 73% of the time. |
| Balls taken before / with two strikes | Share of out-of-zone pitches taken with 0-1 strikes and with 2 strikes. |
| Two-strike adjustment | Points more balls taken with two strikes than before. Positive means the hitter tightens up with two strikes. |
| Sour contact before two strikes | Share of early-count contact that comes off the sour part of the bat. Early chases tend to be sour. |
| Inside / outside | A ball is "inside" when it's off the plate on the batter's side, using the batter's handedness. Rio only records horizontal lanes, not height. |
| Pitches per PA | Pitches thrown per plate appearance, as a hitter (patience) or a pitcher (how deep counts go). The league norm is only about 2.1 to 2.2. |
| HBP leaning rate | Hit-by-pitches per 100 plate appearances against the normal rate for the modes played. Heavy hitters who get pitched around (Bowser, Petey, DK, King Boo, the Bros) are left out. Monty, Green Noki and Red Pianta lean the most; Bowser Jr and Yoshi the least. |
| Batter box position | Where the batter stands front-to-back and side-to-side, split into 5 equal zones of each character's own range. Comparing the same player across zones, standing at the front means fewer misses, more hits on fair balls and much less sour contact on inside pitches. Standing half-way to the reach side is the worst spot. |

## Contact quality and timing

Rio logs where on the bat the ball was hit, the swing frame at contact, and the ball's power and flight.

| Stat | What it means |
| --- | --- |
| Perfect / nice / sour contact | Share of contact off the sweet spot (perfect), the good part of the bat (nice, either side) or the ends (sour, either side). |
| Hit rate on contact | Hits per fair ball in play. Top hitters sit around .50; the league is about .44. |
| Ball power | Average exit power on contact. |
| Contact lined up | Share of swings where the bat was lined up with the ball, overall and split by slaps and charges. Slaps lined up is strongly tied to winning (r = .82). |
| Swing frame | The frame of the swing when the ball is hit. Frames 4-5 go to the opposite field, 6 to the middle, 7-8 are pulled, and 3 and 9 are mostly fouls. We track slaps at frames 4-5 and pull-hitter charges at frames 7-8. |
| Frame spread | Standard deviation of a hitter's contact frame. It measures timing consistency. Top hitters are not unusually tight here, so it doesn't separate good and bad hitters. |
| Bat forgiveness | Each character's contact rate on slap and charge swings across all players. Boo, Waluigi, Green Noki, the Magikoopas and Yoshi connect most (68-72%). Hammer Bro, Bowser, Fire Bro and DK connect least (52-55%). |
| Depth in box | Average front-to-back batter position. Moving up generally helps. |
| Hits per 100 pitches by location | Hits per 100 pitches thrown to a spot (in the zone, off the inside edge, off the outside edge), split by pitch type. Counting every pitch, not just swings, covers both chases and takes. It's the core of our matchup scouting. |

## Star swings

The star cost rules, as checked in the logs: the declared captain's star swing costs 1 star. Any other captain-eligible character pays 2 stars on contact and 1 on a miss. Everyone else pays 1.

| Stat | What it means |
| --- | --- |
| Star hit rate | Share of star swings that become hits. |
| Runs per star spent | Run value gained by star swings divided by stars spent, misses included. This is the fair way to rank star swings, since captains and non-captains pay different prices. |
| Runs added per star swing | Average change in expected runs on each star swing. Tied to winning (r = .68); stars held at the end of a game are not. |
| Stars burned | Star swings that miss completely. |
| Stars fouled or caught | Star swings that make contact but end in a foul or an out. |
| Star contact nice/perfect | Share of star-swing contact that's nice or perfect. |
| Star swings per game | How often a player uses stars. |
| Tech hits | "Tech" characters have more slap power than charge power (Waluigi, Toadette, Boo, Peach, Yoshi and others). Holding R without enough stars triggers a full overcharge, and the database logs it as a star swing. We flag a star swing as tech when the batting team had 0 stars, or 1 star for a non-captain captain-eligible character. |
| Falcon Pop | A technique where right-handed characters with pop-fly star swings hit it sour on purpose to bloop into the outfield. Sour righty pop-fly stars become hits 31.6% of the time, against 12.4% for lefties. |
| Multi-star at-bats | Run value of the 1st, 2nd and 3rd star swing in one at-bat. The 1st adds about +0.18 runs; a 3rd loses runs and strikes out 44% of the time. |

## Pitching

Pitch types: curve (regular), charge, perfect charge, changeup and star pitch.

| Stat | What it means |
| --- | --- |
| ERA (runs allowed per 9) | All runs allowed per 9 innings. Rio doesn't separate earned runs reliably. The pitching stat most tied to winning (r = -.95). |
| WHIP | Walks + hits-by-pitch + hits allowed per inning. |
| K rate | Strikeouts per batter faced. |
| CSW | Called strikes + whiffs, as a share of all pitches. |
| Misses induced | Share of batter swings that miss. It's what separates the best pitchers (44-51%) from the league (35-40%). |
| Called strikes | Share of pitches taken for strikes in the zone. |
| Chases induced | Share of out-of-zone pitches that batters swing at. A high chase rate with few misses means the balls are close enough to hit, which is not a good sign. |
| Jams induced | Share of contact allowed that comes off the sour part of the bat. |
| Hit rate allowed on contact | Hits per fair ball allowed. |
| First-pitch strikes | Share of first pitches in the zone or swung at. |
| Zone % / two-strike zone % | Share of pitches in the zone, overall and with two strikes. The best pitchers throw fewer strikes than average and send their misses away. |
| Pitch mix | Share of curves, charges, perfect charges, changeups and stars. |
| Hits allowed per 100 pitches | Hits allowed for every 100 pitches thrown. One number for how hittable a pitcher is. The best are around 10-12; the league is 15-17.5. |
| Runs saved | Runs allowed against what the same opponents usually score, per game. |
| Pitch timer | Seconds from the pitcher getting the ball to the pitch. Rio stores it in frames, only on pitches that were hit. Charges and changeups add 40 frames, so we subtract 40 from those before comparing pace. |

**Pitcher archetypes.** We grouped pitchers by pitch mix, location and results into styles: Zone-Whiff Chargers (charges and sliders, the most zone whiffs and jams), Pure Stuff, Inside Slider Attackers, Away Artists (live off the outside edge), Balanced, and Two-Strike Expanders.

## Fielding

| Stat | What it means |
| --- | --- |
| OAE / OAA (outs above expected) | Every ball in play gets an out probability from a model trained on ball flight (landing spot, hang time, max height, power, angles, outs, stadium), scored out-of-sample (AUC 0.96). OAE = actual outs minus expected outs, per 100 balls in play, credited to the fielding player. It is tied to winning (r = .65). |
| Outs per 9 at a position | A community method from 2022: outs a character records at a position per 27 team outs played there, against the position average and against all other characters. Position averages: 3B 2.06, SS and 2B 4.24, 1B 1.13, LF 2.85, CF 1.37, RF 2.82. Each play's out goes to the first fielder who touched the ball, so a double play counts once and the pivot gets no credit. It mixes opportunity with glove: a fielder who sees fewer balls scores lower even when their catch rate per ball is normal (Wario in left field in Superstars Off is the clearest case). |
| Same-player outs per 9 | The same stat, but only comparing characters used by the same players at that position. This removes the "better players pick better characters" effect. |
| Typical character (baseline) | The innings-weighted median character at a position, used as the comparison point in the fielding workbook instead of the average. One heavily used standout pulls the average up and makes ordinary characters look below par: Yoshi plays about 12% of Superstars Off SS and 2B innings at roughly +1 out per 9. |
| Zone outs vs expected (outfield) | For LF, CF and RF: the team's out rate on fair balls landing in that outfield zone, minus the rate expected for balls with the same hang time and distance in that mode, per 100 balls, credited to the team's main fielder there. It measures catching per ball, not how many balls come your way. Zones in Rio landing coordinates: LF x < -15 and depth > 30, CF x between -15 and 15 and depth > 45, RF x > 15 and depth > 30. Uses all games, including plays from cut-off logs. Matches community dive-reach ratings well in the corners (LF r = .89, RF .80); CF shares its zone with the corners, so it is weaker there. |
| Wall jumps caught | Catches made with a wall jump, nearly all in right field. In Superstars On, a team with no wall-jumper gives up about 0.5 more runs per game. A second one adds nothing. Only Mario, Luigi, Toadette, Bowser Jr and the babies wall jump. |
| DP turned per chance | Double plays turned per double-play opportunity. |
| Est. GBDP % (estimated ground-ball double plays) | Share of estimated ground-ball DP chances that end with 2 or more outs. A chance = runner on first, fewer than 2 outs, ball's max height under 8, and the first fielder is the pitcher or an infielder. "Estimated" because Rio doesn't record whether a ball bounced; the DP rate stays flat through height 7 and drops from 8 up. Only the first fielder is logged, so the pivot gets no credit. Chemistry between the fielder and the pivot made no measurable difference. |
| FC per game | Fielder's choices per game. |
| Bunt hit rate allowed | Share of bunts against a team that become hits. |
| Manual fielder select on bunts | How often the fielder uses Y (pitcher), X (catcher) or MFS (manual fielder select) on bunts. Good targets: Y 30%+, X 3-10%, MFS 10-20%. |
| Caught stealing % | Share of steal attempts thrown out, by catcher. |

## Value, matchups and drafting

| Stat | What it means |
| --- | --- |
| Run value per pitch (RE24 / RE288) | Change in expected runs on every pitch, from a table of base-out states (RE24) or base-out-count states (RE288). It's the building block for star-swing value, slap vs charge and character value. |
| Situational runs | RE24 runs minus xRuns: how much a hitter gained from timing (runners on, big spots) beyond the quality of their contact. |
| WPA | Win probability added: change in a team's chance to win on each play, summed per player. |
| Late & close OPS, walk-offs, comebacks | Clutch stats: OPS in the late innings of close games, games won in the final at-bat, and wins after trailing. |
| Most exciting games | Sum of all win-probability swings in a game. |
| Character value (runs per game) | Runs a character adds per game from batting, pitching and fielding. It's estimated with a ridge regression that controls for both players' skill, so popular characters don't get credit for being picked by good players. |
| Same-player check | Comparing the same player with and without a character. It's used to confirm character value, since a character's raw win rate mostly reflects who picks it. |
| Take/pass swing | A player's win rate with a character minus their win rate facing that character. Both are adjusted for opponent strength with log5, then shrunk for small samples. It answers "should I draft this character or let my opponent have it?" |
| Captain value | Win rate with each captain, and against each captain, against what the player's record predicts. |
| Glicko-2 rating | A lifetime skill rating across all competitive modes, updated monthly. |
| Elo favourite win % | How often the higher-rated player wins at each stadium. It's used to test whether a stadium reduces skill (none do, Peach Garden included). |
| Player board score | Pitchers: 60% runs saved per game against what the same opponents usually score, plus 40% pitch quality (CSW + misses + K% minus hit rate allowed and WHIP), all as z-scores, counting only games against established players. Hitters: 60% runs added against what the opponent usually allows, plus 40% (OBP + SLG + hit rate on contact + HR - K). |

**Hitter archetypes.** We grouped hitters by approach, contact and swing mix into styles: Patient Sluggers (swing the least, walk the most, hit for power), Disciplined Eye (the fewest chases and the cleanest contact, to the other way), Two-Strike Battlers (take early, then protect with two strikes), Pull-Side Chargers (charge and pull for power), Free Swingers (swing early and chase on both sides), Slap Machines (swing at strikes and almost never miss, little power), and Small Ball (bunt the most and spray the other way).

## Data notes

- **Client 1.9.x id swap:** in games from roughly March 2023 to April 2024 (Rio client 1.9.x), the pitch log points batter, pitcher, runner and fielder ids at the other team's character in the same roster slot. We remap them by roster slot and inning half, and check that per-character hits match the box scores. A fix for the database itself has been proposed.
- **Plate appearances:** the database's own plate-appearance count runs high, so we count PAs as at-bats + walks + hit-by-pitches + sac flies, or from the pitch log.
- **Tech hits look like star hits** in the raw data (see Star swings), so star-swing stats need the tech flag.
- **Pitch timer** is only stored on pitches that were hit, capped at 32,767; values over 2,000 frames are dropped.
- **Bunts** are logged as a no-swing with contact at frame 0.
- **Sample size:** rate stats need volume. Player lists use thresholds like 5,000-10,000 plate appearances, and character-by-player splits are marked as leans unless the gap is clear of noise.
- **Raw win rates mislead for characters.** Strong players pick strong characters, so character value always controls for player skill or uses same-player comparisons.
