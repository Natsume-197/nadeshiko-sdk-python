from typing import Literal

UserPreferencesAnkiProfilesItemExportVolume = Literal[25, 50, 75, 100]

USER_PREFERENCES_ANKI_PROFILES_ITEM_EXPORT_VOLUME_VALUES: set[
    UserPreferencesAnkiProfilesItemExportVolume
] = {
    25,
    50,
    75,
    100,
}


def check_user_preferences_anki_profiles_item_export_volume(
    value: int,
) -> UserPreferencesAnkiProfilesItemExportVolume:
    if value in USER_PREFERENCES_ANKI_PROFILES_ITEM_EXPORT_VOLUME_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {USER_PREFERENCES_ANKI_PROFILES_ITEM_EXPORT_VOLUME_VALUES!r}"
    )
