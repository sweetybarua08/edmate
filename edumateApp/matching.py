def match_score(user1, user2):
    """
    Calculate a compatibility score between two users.
    Higher score = better match.
    """
    score = 0

    # Skills match
    for skill in user1.get("skills_have", []):
        if skill in user2.get("skills_want", []):
            score += 2  # weight for skill match

    # Goals match
    if user1.get("goals", [])[0] == user2.get("goals", [])[0]:
        score += 1

    # Collaboration style match
    if user1.get("style") == user2.get("style"):
        score += 1

    # Availability match
    if user1.get("availability") == user2.get("availability"):
        score += 1

    return score


def find_matches(current_user, all_users, min_score=1):
    """Return a sorted list of matches for a given user."""
    matches = []
    for user in all_users:
        if user["id"] != current_user["id"]:
            score = match_score(current_user, user)
            if score >= min_score:
                matches.append({"user": user, "score": score})
    # Sort by score descending
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches
