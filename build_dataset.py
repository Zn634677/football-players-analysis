import json,glob,csv,datetime
rows=[]
for f in sorted(glob.glob('raw/*.json')):
    d=json.load(open(f))
    st=(d.get('stats') or [{}])[0]
    rows.append(dict(id=d['id'],name_en=d.get('nameEn'),name_ar=d.get('nameAr'),club_id=d.get('clubId'),
      birth_date=d.get('birthDate'),nationality_ar=d.get('nationalityAr'),position_ar=d.get('positionAr'),
      appearances=st.get('appearances'),goals=st.get('goals'),assists=st.get('assists'),stats_through=st.get('through'),
      career_moves=len(d.get('career') or [])))
w=csv.DictWriter(open('pl_players_raw.csv','w',newline='',encoding='utf-8-sig'),fieldnames=list(rows[0]))
w.writeheader();w.writerows(rows);print(len(rows))
