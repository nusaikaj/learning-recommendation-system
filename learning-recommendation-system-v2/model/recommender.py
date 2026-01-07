import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from model.utils import level_rank

def recommend(interests, current, target):
    courses = pd.read_csv("data/learning_data.csv")

    for col in ["description", "skills", "level", "required_skills"]:
        if col in courses.columns:
            courses[col] = courses[col].fillna("")
        else:
            courses[col] = ""

    if not interests:
        interests_text = "learning education"
    else:
        interests_text = " ".join(interests)

    c_rank = level_rank(current)
    t_rank = level_rank(target)

    if c_rank <= t_rank:
        filtered = courses[
            courses["level"].apply(level_rank).between(c_rank, t_rank)
        ]
    else:
        filtered = courses.copy()

    if filtered.empty:
        return courses.sort_values(by="rating", ascending=False)

    filtered["tags"] = (
        filtered["description"] + " " +
        filtered["skills"] + " " +
        filtered["level"]
    )

    if filtered["tags"].str.strip().eq("").all():
        return filtered.sort_values(by="rating", ascending=False)

    try:
        tfidf = TfidfVectorizer(stop_words="english")
        vectors = tfidf.fit_transform(filtered["tags"])
        user_vec = tfidf.transform([interests_text])

        similarity = cosine_similarity(user_vec, vectors)[0]
        filtered["score"] = similarity * 0.7 + filtered["rating"] * 0.3

        return filtered.sort_values(by="score", ascending=False)
    except:
        return filtered.sort_values(by="rating", ascending=False)

# 🔥 Skill-Gap Recommendation
def skill_gap_recommend(known_skills):
    courses = pd.read_csv("data/learning_data.csv")
    courses["required_skills"] = courses["required_skills"].fillna("")

    def gap(req):
        return len(set(req.split(",")) - set(known_skills))

    courses["gap"] = courses["required_skills"].apply(gap)
    return courses.sort_values(by=["gap", "rating"])
