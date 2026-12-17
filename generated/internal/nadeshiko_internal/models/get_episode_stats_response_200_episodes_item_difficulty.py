from typing import Literal

GetEpisodeStatsResponse200EpisodesItemDifficulty = Literal["easy", "hard", "medium"]

GET_EPISODE_STATS_RESPONSE_200_EPISODES_ITEM_DIFFICULTY_VALUES: set[
    GetEpisodeStatsResponse200EpisodesItemDifficulty
] = {
    "easy",
    "hard",
    "medium",
}


def check_get_episode_stats_response_200_episodes_item_difficulty(
    value: str,
) -> GetEpisodeStatsResponse200EpisodesItemDifficulty:
    if value in GET_EPISODE_STATS_RESPONSE_200_EPISODES_ITEM_DIFFICULTY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_EPISODE_STATS_RESPONSE_200_EPISODES_ITEM_DIFFICULTY_VALUES!r}"
    )
