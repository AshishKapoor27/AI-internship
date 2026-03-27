from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_role(user_skills, internships):
    skills_list = [i["skills"] for i in internships]

    # Add user skills
    skills_list.append(user_skills)

    # Convert text to numbers
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(skills_list)

    # Find similarity
    similarity = cosine_similarity(vectors[-1], vectors[:-1])

    best_match_index = similarity.argmax()

    return internships[best_match_index]["role"]