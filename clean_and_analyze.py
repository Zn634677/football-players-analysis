"""NOTE: data is an incomplete sample of tracked players, not official totals.
Starter script: cleans pl_players_raw.csv. Ziad: extend the TODO parts yourself."""
import pandas as pd
d = pd.read_csv('pl_players_raw.csv')

def group(p):
    p = str(p)
    if 'حارس' in p: return 'GK'
    if 'مهاجم' in p: return 'FWD'
    if 'جناح' in p and 'خلفي' not in p: return 'WING'
    if 'وسط' in p: return 'MID'
    return 'DEF'
d['position_group'] = d.position_ar.map(group)
d['birth_date'] = pd.to_datetime(d.birth_date, errors='coerce')
ref = pd.Timestamp('2026-11-29')
d['age'] = ((ref - d.birth_date).dt.days / 365.25).round(1)
for c in ('appearances', 'goals', 'assists'):
    d[c] = d[c].fillna(0).astype(int)
d['goal_contrib'] = d.goals + d.assists
d['contrib_per_app'] = (d.goal_contrib / d.appearances.where(d.appearances > 0)).round(2)
# Note: stats_through differs per player (22-29 Nov) so compare per appearance, not raw totals.
d.to_csv('pl_players_clean.csv', index=False, encoding='utf-8-sig')

print(d.groupby('club_id').agg(players=('id','count'), goals=('goals','sum'), avg_age=('age','mean')).round(1).sort_values('goals', ascending=False).head(10))
print(d[d.appearances >= 8].sort_values('contrib_per_app', ascending=False).head(10)[['name_en','club_id','appearances','goal_contrib','contrib_per_app']])
# TODO 1: average age of tracked players by club (sample, not full squads). TODO 2: goals by position_group. TODO 3: nationality mix per club.
