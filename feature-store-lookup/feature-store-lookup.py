def feature_store_lookup(feature_store, requests, defaults):
    """
    Join offline user features with online request-time features.
    """
    features = []
    for req in requests:
        user_id = req["user_id"]

        offline = feature_store.get(user_id,defaults)
        online = req["online_features"]

        combined = {**offline, **online}
        features.append(combined)

    return features