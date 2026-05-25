import os
import json
import hashlib
import pandas as pd
from nba_api.stats.endpoints import shotchartdetail
from nba_api.stats.static import players

CACHE_DIR = ".cache"
os.makedirs(CACHE_DIR, exist_ok=True)


def _cache_path(key: str) -> str:
    hashed = hashlib.md5(key.encode()).hexdigest()
    return os.path.join(CACHE_DIR, f"{hashed}.json")


def _load_cache(key: str):
    path = _cache_path(key)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


def _save_cache(key: str, data):
    with open(_cache_path(key), "w") as f:
        json.dump(data, f)


def get_active_players() -> pd.DataFrame:
    cache_key = "active_players"
    cached = _load_cache(cache_key)
    if cached:
        return pd.DataFrame(cached)
    player_list = players.get_active_players()
    _save_cache(cache_key, player_list)
    return pd.DataFrame(player_list)


def get_shot_chart(player_id: int, season: str) -> pd.DataFrame:
    cache_key = f"shots_{player_id}_{season}"
    cached = _load_cache(cache_key)
    if cached:
        return pd.DataFrame(cached)

    response = shotchartdetail.ShotChartDetail(
        team_id=0,
        player_id=player_id,
        season_nullable=season,
        season_type_all_star="Regular Season",
        context_measure_simple="FGA",
    )
    df = response.get_data_frames()[0]
    _save_cache(cache_key, df.to_dict(orient="records"))
    return df
