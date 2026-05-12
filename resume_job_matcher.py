import math
from collections import defaultdict
from typing import List, Dict, Tuple, Set

# ============================================================================
# SKILL ALIASES MAPPING
# ============================================================================
SKILL_ALIASES = {
    # Programming Languages
    "python": ["python", "py"],
    "java": ["java"],
    "javascript": ["javascript", "js"],
    "cpp": ["c++", "cpp"],
    "csharp": ["c#", "csharp"],
    
    # Web Technologies
    "html": ["html"],
    "css": ["css"],
    "react": ["react", "reactjs"],
    "angular": ["angular"],
    "vue": ["vue", "vuejs"],
    "nodejs": ["node.js", "nodejs", "node"],
    
    # Databases
    "sql": ["sql"],
    "mongodb": ["mongodb"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "redis": ["redis"],
    
    # Data Science & ML
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit_learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "keras": ["keras"],
    "pytorch": ["pytorch"],
    "matplotlib": ["matplotlib"],
    "data_visualization": ["data visualization", "matplotlib", "plotly"],
    "deep_learning": ["deep learning", "deep-learning"],
    "machine_learning": ["machine learning", "ml"],
    
    # DevOps & Cloud
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    
    # Tools & Frameworks
    "git": ["git"],
    "linux": ["linux"],
    "windows": ["windows"],
    "macos": ["macos", "mac os"],
    "rest_api": ["rest api", "rest"],
    "graphql": ["graphql"],
    "api_development": ["api development"],
}

# ============================================================================
# STEP 1: SKILL NORMALIZATION
# ============================================================================
def normalize_skill(skill: str) -> str:
    """
    Normalize a single skill token.
    - Convert to lowercase
    - Strip whitespace
    """
    return skill.strip().lower()


def normalize_skills(raw_skills_str: str) -> List[str]:
    """
    Normalize raw skill string from resume.
    - Split on commas
    - Lowercase tokens
    - Apply alias mapping
    - Discard unknown tokens
    """
    if not raw_skills_str or not isinstance(raw_skills_str, str):
        return []
    
    # Split on commas
    tokens = raw_skills_str.split(',')
    normalized = []
    
    for token in tokens:
        normalized_token = normalize_skill(token)
        if not normalized_token:
            continue
        
        # Try to match with alias map
        matched = False
        for canonical, aliases in SKILL_ALIASES.items():
            if normalized_token in aliases:
                normalized.append(canonical)
                matched = True
                break
        
        # If no match found, discard (unknown token)
        if not matched:
            pass  # Discard unknown tokens
    
    return normalized


# ============================================================================
# STEP 2: DEDUPLICATION
# ============================================================================
def deduplicate_skills(skills: List[str]) -> List[str]:
    """
    Remove duplicate canonical skills while preserving order.
    """
    seen = set()
    deduplicated = []
    for skill in skills:
        if skill not in seen:
            seen.add(skill)
            deduplicated.append(skill)
    return deduplicated


# ============================================================================
# STEP 3: VOCABULARY CONSTRUCTION
# ============================================================================
def build_vocabulary(all_resumes_skills: List[List[str]]) -> List[str]:
    """
    Create a shared vocabulary from all resume skills.
    - Collect all unique skills
    - Sort alphabetically
    """
    vocabulary_set = set()
    for resume_skills in all_resumes_skills:
        vocabulary_set.update(resume_skills)
    
    # Sort alphabetically
    vocabulary = sorted(list(vocabulary_set))
    return vocabulary


# ============================================================================
# STEP 4 & 5: VECTOR CONSTRUCTION
# ============================================================================
def compute_tf(skill: str, resume_skills: List[str]) -> float:
    """
    Compute Term Frequency for a skill in a resume.
    TF = count(skill in resume) / total_unique_skills(resume)
    After deduplication: TF = 1 / N
    """
    unique_skill_count = len(resume_skills)
    if unique_skill_count == 0:
        return 0.0
    
    # Each skill appears at most once (after deduplication)
    if skill in resume_skills:
        return 1.0 / unique_skill_count
    return 0.0


def compute_idf(skill: str, all_resumes_skills: List[List[str]], total_resumes: int) -> float:
    """
    Compute Inverse Document Frequency for a skill.
    IDF = ln(total_resumes / df(skill))
    where df(skill) = number of resumes containing the skill
    """
    # Count how many resumes contain this skill
    doc_frequency = sum(1 for resume_skills in all_resumes_skills if skill in resume_skills)
    
    if doc_frequency == 0:
        return 0.0
    
    # IDF = ln(N / df)
    idf = math.log(total_resumes / doc_frequency)
    return idf


def build_tfidf_vector(resume_skills: List[str], vocabulary: List[str], 
                       all_resumes_skills: List[List[str]], total_resumes: int) -> List[float]:
    """
    Build TF-IDF vector for a resume.
    """
    vector = []
    for skill in vocabulary:
        tf = compute_tf(skill, resume_skills)
        idf = compute_idf(skill, all_resumes_skills, total_resumes)
        tfidf = tf * idf
        vector.append(tfidf)
    
    return vector


def build_binary_vector(jd_skills: List[str], vocabulary: List[str]) -> List[int]:
    """
    Build binary vector for a job description.
    1 if skill is present in JD, 0 otherwise.
    """
    jd_skill_set = set(jd_skills)
    vector = []
    for skill in vocabulary:
        if skill in jd_skill_set:
            vector.append(1)
        else:
            vector.append(0)
    
    return vector


# ============================================================================
# STEP 6: SIMILARITY & RANKING
# ============================================================================
def euclidean_norm(vector: List[float]) -> float:
    """
    Compute Euclidean norm (L2 norm) of a vector.
    |V| = sqrt(sum(v_i^2))
    """
    sum_squares = sum(x * x for x in vector)
    return math.sqrt(sum_squares)


def dot_product(vec_a: List[float], vec_b: List[float]) -> float:
    """
    Compute dot product of two vectors.
    A · B = sum(a_i * b_i)
    """
    return sum(a * b for a, b in zip(vec_a, vec_b))


def cosine_similarity(resume_vector: List[float], jd_vector: List[float]) -> float:
    """
    Compute cosine similarity between resume and JD vectors.
    Cos(A, B) = (A · B) / (|A| × |B|)
    """
    dot_prod = dot_product(resume_vector, jd_vector)
    
    norm_a = euclidean_norm(resume_vector)
    norm_b = euclidean_norm(jd_vector)
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot_prod / (norm_a * norm_b)


def rank_candidates(resume_vectors: List[List[float]], jd_vector: List[float], 
                    top_k: int = 3) -> List[Tuple[int, float]]:
    """
    Rank all resumes against a JD vector.
    Returns list of (resume_idx, similarity_score) sorted by score descending.
    """
    similarities = []
    
    for idx, resume_vector in enumerate(resume_vectors):
        similarity = cosine_similarity(resume_vector, jd_vector)
        similarities.append((idx, similarity))
    
    # Sort by similarity score descending
    similarities.sort(key=lambda x: x[1], reverse=True)
    
    # Return top-k
    return similarities[:top_k]


# ============================================================================
# MAIN PIPELINE
# ============================================================================
def process_resume_jd_matching(resumes: Dict[int, str], job_descriptions: Dict[int, str]) -> Dict:
    """
    Main processing pipeline.
    
    Args:
        resumes: Dict mapping resume_id -> skills_string
        job_descriptions: Dict mapping jd_id -> skills_string
    
    Returns:
        Dict with results
    """
    print("=" * 80)
    print("RESUME-TO-JOB MATCHING SYSTEM")
    print("=" * 80)
    
    # ========================================================================
    # STEP 1 & 2: Normalize and Deduplicate Resume Skills
    # ========================================================================
    print("\n[STEP 1-2] Normalizing and Deduplicating Resume Skills...")
    
    normalized_resumes = {}
    all_resume_skills = []
    
    for resume_id, raw_skills in resumes.items():
        normalized = normalize_skills(raw_skills)
        deduplicated = deduplicate_skills(normalized)
        normalized_resumes[resume_id] = deduplicated
        all_resume_skills.append(deduplicated)
        
        print(f"\n  Resume {resume_id}:")
        print(f"    Raw: {raw_skills}")
        print(f"    Normalized & Deduplicated: {deduplicated}")
    
    # ========================================================================
    # STEP 3: Build Shared Vocabulary
    # ========================================================================
    print("\n[STEP 3] Building Shared Vocabulary...")
    vocabulary = build_vocabulary(all_resume_skills)
    print(f"  Vocabulary size: {len(vocabulary)}")
    print(f"  Vocabulary: {vocabulary}")
    
    # ========================================================================
    # STEP 4: Build TF-IDF Vectors for Resumes
    # ========================================================================
    print("\n[STEP 4] Computing TF-IDF Vectors for Resumes...")
    total_resumes = len(resumes)
    resume_vectors = {}
    
    for resume_id in sorted(resumes.keys()):
        vector = build_tfidf_vector(
            normalized_resumes[resume_id],
            vocabulary,
            all_resume_skills,
            total_resumes
        )
        resume_vectors[resume_id] = vector
        
        # Display non-zero components
        non_zero = [(vocabulary[i], vector[i]) for i in range(len(vocabulary)) if vector[i] > 0]
        print(f"\n  Resume {resume_id} TF-IDF (non-zero components):")
        for skill, tfidf_val in non_zero:
            print(f"    {skill}: {tfidf_val:.4f}")
    
    # ========================================================================
    # STEP 5: Build Binary Vectors for Job Descriptions
    # ========================================================================
    print("\n[STEP 5] Building Binary Vectors for Job Descriptions...")
    
    normalized_jds = {}
    jd_vectors = {}
    
    for jd_id, raw_skills in job_descriptions.items():
        normalized = normalize_skills(raw_skills)
        deduplicated = deduplicate_skills(normalized)
        normalized_jds[jd_id] = deduplicated
        
        vector = build_binary_vector(deduplicated, vocabulary)
        jd_vectors[jd_id] = vector
        
        # Display present skills
        present_skills = [vocabulary[i] for i in range(len(vocabulary)) if vector[i] == 1]
        print(f"\n  JD {jd_id}:")
        print(f"    Raw: {raw_skills}")
        print(f"    Normalized: {deduplicated}")
        print(f"    Skills in Vocabulary: {present_skills}")
    
    # ========================================================================
    # STEP 6: Compute Cosine Similarity & Rank Candidates
    # ========================================================================
    print("\n[STEP 6] Computing Cosine Similarity & Ranking Candidates...")
    print("\n" + "=" * 80)
    
    results = {}
    
    for jd_id in sorted(job_descriptions.keys()):
        print(f"\nJD {jd_id} - TOP 3 MATCHING CANDIDATES:")
        print("-" * 80)
        
        jd_vector = jd_vectors[jd_id]
        
        # Create list of resume vectors in order
        resume_vectors_list = [resume_vectors[rid] for rid in sorted(resumes.keys())]
        
        # Rank candidates
        top_candidates = rank_candidates(resume_vectors_list, jd_vector, top_k=3)
        
        # Map back to resume IDs
        sorted_resume_ids = sorted(resumes.keys())
        
        results[jd_id] = []
        for rank, (resume_idx, similarity_score) in enumerate(top_candidates, 1):
            resume_id = sorted_resume_ids[resume_idx]
            results[jd_id].append({
                'rank': rank,
                'resume_id': resume_id,
                'similarity_score': similarity_score
            })
            
            print(f"  Rank {rank}: Resume {resume_id} (Similarity: {similarity_score:.6f})")
    
    print("\n" + "=" * 80)
    return results


# ============================================================================
# EXAMPLE USAGE & TEST DATA
# ============================================================================
if __name__ == "__main__":
    # Sample Resume Data (10 resumes)
    resumes = {
        1: "Python, JavaScript, React, NodeJS, MongoDB, REST API",
        2: "Java, Spring, SQL, Docker, Kubernetes, AWS",
        3: "Python, Pandas, NumPy, Machine Learning, Deep Learning, TensorFlow",
        4: "JavaScript, React, CSS, HTML, GraphQL, PostgreSQL",
        5: "Java, Scala, Apache Spark, Hadoop, SQL, AWS",
        6: "Python, Django, PostgreSQL, Docker, Linux, Git",
        7: "C++, Java, System Design, Algorithms, Linux, Git",
        8: "JavaScript, Vue, Angular, CSS, HTML, Node.js, MySQL",
        9: "Python, PyTorch, Deep Learning, Machine Learning, CUDA, Linux",
        10: "Java, Kotlin, Android, REST API, Firebase, Git, Agile"
    }
    
    # Sample Job Descriptions (3 JDs from Korean tech companies)
    job_descriptions = {
        1: "Python, Django, PostgreSQL, Docker, Linux, REST API, Machine Learning",
        2: "JavaScript, React, Node.js, MongoDB, AWS, GraphQL, REST API",
        3: "Java, Spring, Kubernetes, Docker, AWS, Microservices, SQL"
    }
    
    # Run the pipeline
    results = process_resume_jd_matching(resumes, job_descriptions)
    
    # Print Summary Results
    print("\n\n" + "=" * 80)
    print("FINAL MATCHING RESULTS SUMMARY")
    print("=" * 80)
    
    for jd_id in sorted(results.keys()):
        print(f"\nJD {jd_id}:")
        for result in results[jd_id]:
            print(f"  {result['rank']}. Resume {result['resume_id']}: {result['similarity_score']:.6f}")
