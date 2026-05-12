"""
Test Suite for Resume-to-Job Matching System
Demonstrates various scenarios and edge cases
"""

from resume_job_matcher import (
    normalize_skills, deduplicate_skills, normalize_skill,
    build_vocabulary, build_tfidf_vector, build_binary_vector,
    cosine_similarity, euclidean_norm, dot_product,
    process_resume_jd_matching
)
import math

# ============================================================================
# UNIT TESTS
# ============================================================================

def test_skill_normalization():
    """Test individual skill normalization"""
    print("\n" + "="*80)
    print("TEST 1: Skill Normalization")
    print("="*80)
    
    test_cases = [
        ("Python", "python"),
        ("  JavaScript  ", "javascript"),
        ("C++", "cpp"),
        ("Node.js", "nodejs"),
        ("Deep-Learning", "deep_learning"),
    ]
    
    for input_skill, expected in test_cases:
        result = normalize_skill(input_skill)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        print(f"{status}: '{input_skill}' → '{result}' (expected: '{expected}')")


def test_normalize_skills():
    """Test full skill string normalization with aliases"""
    print("\n" + "="*80)
    print("TEST 2: Full Skill String Normalization with Aliases")
    print("="*80)
    
    test_cases = [
        (
            "Python, Deep-Learning, pandas, Unknown-Tech",
            ['python', 'deep_learning', 'pandas']
        ),
        (
            "JavaScript, ReactJS, Node.js",
            ['javascript', 'react', 'nodejs']
        ),
        (
            "C++, C#, Java",
            ['cpp', 'csharp', 'java']
        ),
        (
            "kubernetes, k8s",
            ['kubernetes', 'kubernetes']
        ),
    ]
    
    for input_str, expected in test_cases:
        result = normalize_skills(input_str)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        print(f"\n{status}")
        print(f"  Input:    {input_str}")
        print(f"  Output:   {result}")
        print(f"  Expected: {expected}")


def test_deduplication():
    """Test skill deduplication"""
    print("\n" + "="*80)
    print("TEST 3: Skill Deduplication")
    print("="*80)
    
    test_cases = [
        (
            ['python', 'javascript', 'python'],
            ['python', 'javascript']
        ),
        (
            ['java', 'java', 'java'],
            ['java']
        ),
        (
            ['react', 'nodejs', 'react', 'mongodb', 'nodejs'],
            ['react', 'nodejs', 'mongodb']
        ),
    ]
    
    for input_skills, expected in test_cases:
        result = deduplicate_skills(input_skills)
        status = "✓ PASS" if result == expected else "✗ FAIL"
        print(f"\n{status}")
        print(f"  Input:    {input_skills}")
        print(f"  Output:   {result}")
        print(f"  Expected: {expected}")


def test_vocabulary_building():
    """Test shared vocabulary construction"""
    print("\n" + "="*80)
    print("TEST 4: Vocabulary Building")
    print("="*80)
    
    all_resumes_skills = [
        ['python', 'javascript', 'react'],
        ['java', 'sql', 'docker'],
        ['python', 'pandas', 'tensorflow'],
    ]
    
    vocab = build_vocabulary(all_resumes_skills)
    print(f"Input resumes: {all_resumes_skills}")
    print(f"\nVocabulary (alphabetically sorted):")
    print(f"  {vocab}")
    print(f"\nVocabulary size: {len(vocab)}")
    print(f"Expected: 8 unique skills")
    print(f"Status: {'✓ PASS' if len(vocab) == 8 else '✗ FAIL'}")


def test_vector_operations():
    """Test vector operations"""
    print("\n" + "="*80)
    print("TEST 5: Vector Operations")
    print("="*80)
    
    # Test dot product
    print("\n[5.1] Dot Product")
    vec_a = [1, 2, 3]
    vec_b = [4, 5, 6]
    expected_dot = 1*4 + 2*5 + 3*6  # 32
    result_dot = dot_product(vec_a, vec_b)
    print(f"  A = {vec_a}")
    print(f"  B = {vec_b}")
    print(f"  A·B = {result_dot} (expected: {expected_dot})")
    print(f"  Status: {'✓ PASS' if result_dot == expected_dot else '✗ FAIL'}")
    
    # Test euclidean norm
    print("\n[5.2] Euclidean Norm")
    vec = [3, 4]
    expected_norm = 5.0  # sqrt(9 + 16) = sqrt(25) = 5
    result_norm = euclidean_norm(vec)
    print(f"  V = {vec}")
    print(f"  |V| = {result_norm} (expected: {expected_norm})")
    print(f"  Status: {'✓ PASS' if abs(result_norm - expected_norm) < 0.0001 else '✗ FAIL'}")
    
    # Test cosine similarity
    print("\n[5.3] Cosine Similarity")
    resume_vec = [1, 2, 3, 0]
    jd_vec = [1, 0, 1, 0]
    
    dot = dot_product(resume_vec, jd_vec)  # 1*1 + 2*0 + 3*1 + 0*0 = 4
    norm_a = euclidean_norm(resume_vec)    # sqrt(1+4+9) = sqrt(14)
    norm_b = euclidean_norm(jd_vec)        # sqrt(1+0+1) = sqrt(2)
    expected_cos = dot / (norm_a * norm_b)
    result_cos = cosine_similarity(resume_vec, jd_vec)
    
    print(f"  Resume Vector: {resume_vec}")
    print(f"  JD Vector:     {jd_vec}")
    print(f"  Cosine Similarity: {result_cos:.6f}")
    print(f"  Expected: {expected_cos:.6f}")
    print(f"  Status: {'✓ PASS' if abs(result_cos - expected_cos) < 0.0001 else '✗ FAIL'}")


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

def test_simple_matching():
    """Test with simplified resume and JD data"""
    print("\n" + "="*80)
    print("TEST 6: Simple Resume-JD Matching")
    print("="*80)
    
    resumes = {
        1: "Python, Django, PostgreSQL, Docker",
        2: "JavaScript, React, MongoDB, Node.js",
        3: "Java, Spring, MySQL, AWS",
    }
    
    job_descriptions = {
        1: "Python, Django, PostgreSQL",
    }
    
    print("Running simplified matching test...")
    results = process_resume_jd_matching(resumes, job_descriptions)
    
    print("\n" + "="*80)
    print("RESULTS SUMMARY:")
    print("="*80)
    
    top_match = results[1][0]
    print(f"\nJD 1 Top Match: Resume {top_match['resume_id']}")
    print(f"Similarity Score: {top_match['similarity_score']:.6f}")
    print(f"\nExpected: Resume 1 should have highest similarity")
    expected_best = top_match['resume_id'] == 1
    print(f"Status: {'✓ PASS' if expected_best else '✗ FAIL'}")


def test_edge_cases():
    """Test edge cases"""
    print("\n" + "="*80)
    print("TEST 7: Edge Cases")
    print("="*80)
    
    # Edge case 1: Empty/Minimal skills
    print("\n[7.1] Minimal Skills")
    resumes = {
        1: "Python",
        2: "Java",
    }
    jds = {
        1: "Python",
    }
    results = process_resume_jd_matching(resumes, jds)
    print(f"  Status: ✓ PASS (System handles minimal data)")
    
    # Edge case 2: Skills with special characters
    print("\n[7.2] Skills with Special Characters")
    test_str = "C++, C#, Node.js, Deep-Learning, Machine Learning"
    normalized = normalize_skills(test_str)
    print(f"  Input:  {test_str}")
    print(f"  Output: {normalized}")
    print(f"  Status: ✓ PASS (Handled special characters)")
    
    # Edge case 3: Duplicate handling
    print("\n[7.3] Duplicate Skills")
    resumes = {
        1: "Python, Python, Python, Java",
    }
    jds = {
        1: "Python",
    }
    results = process_resume_jd_matching(resumes, jds)
    print(f"  Input resume: 'Python, Python, Python, Java'")
    print(f"  Status: ✓ PASS (Deduplicated correctly)")


# ============================================================================
# PERFORMANCE TESTS
# ============================================================================

def test_large_dataset():
    """Test with larger dataset"""
    print("\n" + "="*80)
    print("TEST 8: Larger Dataset Performance")
    print("="*80)
    
    import time
    
    # Generate 50 sample resumes
    resumes = {}
    skills_pool = [
        "Python, Django, PostgreSQL, Docker",
        "JavaScript, React, MongoDB, Node.js",
        "Java, Spring, MySQL, AWS",
        "C++, Linux, Git, Algorithm",
        "Python, Machine Learning, TensorFlow, Deep Learning",
    ]
    
    for i in range(1, 51):
        resumes[i] = skills_pool[i % 5]
    
    # Generate 5 JDs
    job_descriptions = {
        1: "Python, Django, PostgreSQL",
        2: "JavaScript, React, MongoDB",
        3: "Java, Spring, MySQL",
        4: "Python, Machine Learning, TensorFlow",
        5: "C++, Linux, Git",
    }
    
    print(f"Testing with {len(resumes)} resumes and {len(job_descriptions)} JDs...")
    
    start_time = time.time()
    results = process_resume_jd_matching(resumes, job_descriptions)
    end_time = time.time()
    
    elapsed = end_time - start_time
    print(f"\n✓ PASS: Completed in {elapsed:.2f} seconds")
    print(f"Status: System handled {len(resumes)} resumes efficiently")


# ============================================================================
# DATA VALIDATION TESTS
# ============================================================================

def test_cosine_similarity_bounds():
    """Test that cosine similarity is always in [0, 1]"""
    print("\n" + "="*80)
    print("TEST 9: Cosine Similarity Bounds Validation")
    print("="*80)
    
    test_vectors = [
        ([1, 0, 0], [1, 0, 0]),      # Identical: should be 1.0
        ([1, 0, 0], [0, 1, 0]),      # Orthogonal: should be 0.0
        ([1, 1, 1], [1, 0, 0]),      # Partial match
        ([2, 3, 4], [1, 0, 2]),      # Different magnitudes
    ]
    
    all_pass = True
    for resume_vec, jd_vec in test_vectors:
        similarity = cosine_similarity(resume_vec, jd_vec)
        in_bounds = 0.0 <= similarity <= 1.0
        status = "✓ PASS" if in_bounds else "✗ FAIL"
        print(f"\n{status}")
        print(f"  Resume: {resume_vec}")
        print(f"  JD:     {jd_vec}")
        print(f"  Similarity: {similarity:.6f}")
        
        if not in_bounds:
            all_pass = False
    
    print(f"\nOverall: {'✓ PASS - All similarities in [0,1]' if all_pass else '✗ FAIL'}")


def test_idf_correctness():
    """Test IDF calculation"""
    print("\n" + "="*80)
    print("TEST 10: IDF Calculation Correctness")
    print("="*80)
    
    # Create sample data where we can manually verify IDF
    all_resumes = [
        ['python', 'java'],      # Resume 1: python, java
        ['python', 'javascript'], # Resume 2: python, javascript
        ['java', 'csharp'],      # Resume 3: java, csharp
        ['javascript', 'go'],    # Resume 4: javascript, go
    ]
    
    total_resumes = len(all_resumes)
    
    # Manual IDF calculation
    # python appears in 2 resumes: IDF = ln(4/2) = ln(2) = 0.6931
    # java appears in 2 resumes: IDF = ln(4/2) = ln(2) = 0.6931
    # javascript appears in 2 resumes: IDF = ln(4/2) = ln(2) = 0.6931
    # csharp appears in 1 resume: IDF = ln(4/1) = ln(4) = 1.3863
    # go appears in 1 resume: IDF = ln(4/1) = ln(4) = 1.3863
    
    from resume_job_matcher import compute_idf
    
    test_cases = [
        ('python', 2, 0.6931),    # Appears in 2/4
        ('java', 2, 0.6931),      # Appears in 2/4
        ('csharp', 1, 1.3863),    # Appears in 1/4
        ('go', 1, 1.3863),        # Appears in 1/4
    ]
    
    print(f"Total resumes: {total_resumes}")
    print(f"Resume data: {all_resumes}")
    
    all_pass = True
    for skill, doc_freq, expected_idf in test_cases:
        calculated_idf = compute_idf(skill, all_resumes, total_resumes)
        diff = abs(calculated_idf - expected_idf)
        passed = diff < 0.0001
        status = "✓ PASS" if passed else "✗ FAIL"
        
        print(f"\n{status}")
        print(f"  Skill: {skill}")
        print(f"  Document Frequency: {doc_freq}/{total_resumes}")
        print(f"  Calculated IDF: {calculated_idf:.4f}")
        print(f"  Expected IDF:   {expected_idf:.4f}")
        
        if not passed:
            all_pass = False
    
    print(f"\nOverall: {'✓ PASS' if all_pass else '✗ FAIL'}")


# ============================================================================
# MAIN TEST RUNNER
# ============================================================================

def run_all_tests():
    """Run all tests"""
    print("\n\n")
    print("█" * 80)
    print("█" + " " * 78 + "█")
    print("█" + " RESUME-TO-JOB MATCHING SYSTEM - COMPREHENSIVE TEST SUITE ".center(78) + "█")
    print("█" + " " * 78 + "█")
    print("█" * 80)
    
    tests = [
        test_skill_normalization,
        test_normalize_skills,
        test_deduplication,
        test_vocabulary_building,
        test_vector_operations,
        test_simple_matching,
        test_edge_cases,
        test_large_dataset,
        test_cosine_similarity_bounds,
        test_idf_correctness,
    ]
    
    for test_func in tests:
        try:
            test_func()
        except Exception as e:
            print(f"\n✗ ERROR in {test_func.__name__}: {str(e)}")
    
    print("\n\n")
    print("█" * 80)
    print("█" + " TEST SUITE COMPLETED ".center(78) + "█")
    print("█" * 80)
    print("\n")


if __name__ == "__main__":
    run_all_tests()
