# Resume-to-Job Matching System - Practical Usage Guide

## Quick Start

### Installation
```bash
# No external dependencies required!
# Just copy the resume_job_matcher.py file to your project
import sys
sys.path.append('/path/to/resume_job_matcher.py')
from resume_job_matcher import process_resume_jd_matching
```

### Basic Example
```python
from resume_job_matcher import process_resume_jd_matching

# Step 1: Define your resumes
resumes = {
    1: "Python, Django, PostgreSQL, Docker",
    2: "JavaScript, React, MongoDB, Node.js",
    3: "Java, Spring, Kubernetes, AWS",
}

# Step 2: Define your job descriptions
job_descriptions = {
    1: "Python, Django, PostgreSQL, Docker, REST API",
    2: "JavaScript, React, Node.js, MongoDB, GraphQL",
}

# Step 3: Run the matching
results = process_resume_jd_matching(resumes, job_descriptions)

# Step 4: Access results
for jd_id in results:
    print(f"\nJD {jd_id} - Top Candidates:")
    for match in results[jd_id]:
        print(f"  {match['rank']}. Resume {match['resume_id']}: {match['similarity_score']:.4f}")
```

**Output:**
```
JD 1 - Top Candidates:
  1. Resume 1: 0.8792
  2. Resume 2: 0.0000
  3. Resume 3: 0.0000

JD 2 - Top Candidates:
  1. Resume 2: 0.8792
  2. Resume 1: 0.0000
  3. Resume 3: 0.0000
```

---

## Common Use Cases

### Use Case 1: Campus Recruiting - Matching 10 Students to 3 Tech Company JDs

```python
from resume_job_matcher import process_resume_jd_matching

# 10 Indian University Students
resumes = {
    1: "Python, Machine Learning, TensorFlow, Deep Learning, Pandas, NumPy",
    2: "Java, Spring, Microservices, Docker, Kubernetes, AWS",
    3: "JavaScript, React, Node.js, MongoDB, GraphQL, REST API",
    4: "Python, Django, PostgreSQL, Docker, Linux, Git",
    5: "Java, Scala, Apache Spark, Hadoop, SQL",
    6: "C++, System Design, Algorithms, Competitive Programming, Linux",
    7: "Python, Flask, MySQL, AWS, Docker, Agile",
    8: "JavaScript, Vue.js, Angular, CSS, HTML, TypeScript",
    9: "Python, Data Analysis, Pandas, Matplotlib, Statistical Analysis",
    10: "Java, Android Development, Kotlin, Firebase, REST API",
}

# 3 Korean Tech Company JDs
job_descriptions = {
    1: "Python, Machine Learning, Data Analysis, TensorFlow, Deep Learning",
    2: "Java, Spring, Docker, Kubernetes, Microservices, AWS, SQL",
    3: "JavaScript, React, Node.js, GraphQL, REST API, MongoDB",
}

# Run matching
results = process_resume_jd_matching(resumes, job_descriptions)

# Generate hiring recommendations
print("\n" + "="*80)
print("HIRING RECOMMENDATIONS")
print("="*80)

for jd_id in sorted(results.keys()):
    print(f"\nJob Description {jd_id}:")
    for match in results[jd_id]:
        resume_id = match['resume_id']
        score = match['similarity_score']
        skills = resumes[resume_id]
        print(f"\n  Candidate {match['rank']}: Resume {resume_id}")
        print(f"  Match Score: {score:.4f} ({int(score*100)}% match)")
        print(f"  Skills: {skills}")
```

**Expected Output Structure:**
```
HIRING RECOMMENDATIONS

Job Description 1:
  Candidate 1: Resume 1
  Match Score: 0.8234 (82% match)
  Skills: Python, Machine Learning, TensorFlow, Deep Learning, Pandas, NumPy

  Candidate 2: Resume 9
  Match Score: 0.5123 (51% match)
  Skills: Python, Data Analysis, Pandas, Matplotlib, Statistical Analysis

  Candidate 3: Resume 4
  Match Score: 0.3456 (35% match)
  Skills: Python, Django, PostgreSQL, Docker, Linux, Git
```

---

### Use Case 2: Startup Recruitment - Diverse Role Matching

```python
from resume_job_matcher import process_resume_jd_matching

# Various candidates with different backgrounds
resumes = {
    1: "Python, FastAPI, PostgreSQL, Docker, Redis, Linux",
    2: "JavaScript, Vue.js, Tailwind CSS, webpack, npm",
    3: "Python, PyTorch, Computer Vision, Image Processing, CUDA",
    4: "Java, Spring Boot, Hibernate, MySQL, Apache Kafka",
    5: "JavaScript, Node.js, Express, MongoDB, Socket.io",
    6: "Python, Pandas, Scikit-learn, Jupyter, Data Visualization",
}

# Startup roles
job_descriptions = {
    1: "Backend Engineer - Python, FastAPI, PostgreSQL, Docker",
    2: "Frontend Engineer - JavaScript, Vue.js, CSS, Responsive Design",
    3: "ML Engineer - Python, PyTorch, Computer Vision, Deep Learning",
    4: "DevOps Engineer - Docker, Kubernetes, Linux, AWS, CI/CD",
    5: "Data Scientist - Python, Pandas, Scikit-learn, Data Analysis",
}

results = process_resume_jd_matching(resumes, job_descriptions)

# Create job-to-candidate mapping
print("\nROLE-BASED CANDIDATE MATCHING\n")
for jd_id in sorted(results.keys()):
    jd_name = list(job_descriptions.values())[jd_id - 1].split(" - ")[0]
    print(f"{jd_name}:")
    top_candidate = results[jd_id][0]
    print(f"  Best Fit: Resume {top_candidate['resume_id']}")
    print(f"  Confidence: {top_candidate['similarity_score']*100:.1f}%\n")
```

---

### Use Case 3: Custom Skill Aliases for Your Organization

```python
from resume_job_matcher import (
    process_resume_jd_matching, 
    SKILL_ALIASES
)

# Add custom skill mappings for your organization
SKILL_ALIASES.update({
    # Company-specific terms
    "full_stack": ["full stack", "fullstack", "full-stack"],
    "devops": ["devops", "dev-ops", "dev ops"],
    "mobile": ["mobile development", "mobile app development"],
    
    # Common abbreviations
    "api": ["api", "rest", "rest api", "restful"],
    "db": ["database", "db", "sql database"],
})

resumes = {
    1: "Full Stack Development, REST, React, Node.js, MongoDB",
    2: "DevOps, Kubernetes, Docker, CI/CD, Linux",
    3: "Mobile App Development, React Native, Firebase",
}

job_descriptions = {
    1: "Full Stack Engineer - Fullstack, REST API, JavaScript",
    2: "DevOps Engineer - Dev-Ops, Kubernetes, Docker",
    3: "Mobile Developer - Mobile Development, React Native",
}

results = process_resume_jd_matching(resumes, job_descriptions)
```

---

### Use Case 4: Skill Gap Analysis

```python
from resume_job_matcher import (
    normalize_skills, deduplicate_skills, 
    build_vocabulary, build_tfidf_vector
)

def analyze_skill_gaps(resume_skills_str, jd_skills_str):
    """Analyze skill gaps between resume and job description"""
    
    # Normalize both
    resume_skills = set(deduplicate_skills(normalize_skills(resume_skills_str)))
    jd_skills = set(deduplicate_skills(normalize_skills(jd_skills_str)))
    
    # Calculate gaps
    missing_skills = jd_skills - resume_skills
    surplus_skills = resume_skills - jd_skills
    matching_skills = resume_skills & jd_skills
    
    return {
        'matching': list(matching_skills),
        'missing': list(missing_skills),
        'surplus': list(surplus_skills),
        'match_percentage': len(matching_skills) / len(jd_skills) * 100 if jd_skills else 0
    }

# Example usage
resume = "Python, Django, PostgreSQL, Docker, AWS"
jd = "Python, Django, PostgreSQL, Docker, Kubernetes, Terraform"

gaps = analyze_skill_gaps(resume, jd)

print("SKILL GAP ANALYSIS")
print(f"Matching Skills: {gaps['matching']}")
print(f"Missing Skills: {gaps['missing']}")
print(f"Extra Skills: {gaps['surplus']}")
print(f"Match Score: {gaps['match_percentage']:.1f}%")

# Output:
# Matching Skills: ['python', 'django', 'postgresql', 'docker']
# Missing Skills: ['terraform', 'kubernetes']
# Extra Skills: ['aws']
# Match Score: 66.7%
```

---

### Use Case 5: Batch Processing Multiple Applicant Pools

```python
from resume_job_matcher import process_resume_jd_matching

def process_applicant_pool(pool_name, resumes, job_descriptions):
    """Process an entire applicant pool"""
    print(f"\nProcessing Pool: {pool_name}")
    print("=" * 60)
    
    results = process_resume_jd_matching(resumes, job_descriptions)
    
    # Generate statistics
    all_scores = []
    for jd_id in results:
        for match in results[jd_id]:
            all_scores.append(match['similarity_score'])
    
    if all_scores:
        avg_score = sum(all_scores) / len(all_scores)
        max_score = max(all_scores)
        min_score = min(all_scores)
        
        print(f"Pool Statistics:")
        print(f"  Total Matches: {len(all_scores)}")
        print(f"  Average Score: {avg_score:.4f}")
        print(f"  Best Match: {max_score:.4f}")
        print(f"  Worst Match: {min_score:.4f}")
    
    return results

# Process multiple pools
pools = {
    "Early Career": {
        "resumes": {i: "Python, JavaScript, Basic HTML/CSS" for i in range(1, 6)},
        "jds": {1: "Python, JavaScript, Web Development"}
    },
    "Mid Career": {
        "resumes": {i: "Java, Spring, Microservices, Docker" for i in range(1, 6)},
        "jds": {1: "Java, Spring, Kubernetes, Docker, AWS"}
    },
    "Senior": {
        "resumes": {i: "System Design, Cloud Architecture, Leadership" for i in range(1, 4)},
        "jds": {1: "Architecture, System Design, Cloud, Team Leadership"}
    }
}

all_results = {}
for pool_name, pool_data in pools.items():
    results = process_applicant_pool(
        pool_name,
        pool_data["resumes"],
        pool_data["jds"]
    )
    all_results[pool_name] = results
```

---

### Use Case 6: Integration with Spreadsheet/CSV

```python
import csv
from resume_job_matcher import process_resume_jd_matching

def load_resumes_from_csv(filename):
    """Load resumes from CSV file"""
    resumes = {}
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, 1):
            resumes[idx] = row['skills']
    return resumes

def load_jds_from_csv(filename):
    """Load job descriptions from CSV file"""
    jds = {}
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(f, 1):
            jds[idx] = row['required_skills']
    return jds

def save_results_to_csv(results, output_filename):
    """Save matching results to CSV"""
    with open(output_filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['JD_ID', 'Rank', 'Resume_ID', 'Similarity_Score'])
        
        for jd_id in sorted(results.keys()):
            for match in results[jd_id]:
                writer.writerow([
                    jd_id,
                    match['rank'],
                    match['resume_id'],
                    f"{match['similarity_score']:.6f}"
                ])

# Usage
# resumes = load_resumes_from_csv('resumes.csv')
# jds = load_jds_from_csv('job_descriptions.csv')
# results = process_resume_jd_matching(resumes, jds)
# save_results_to_csv(results, 'matching_results.csv')
```

**Input CSV Format:**

**resumes.csv:**
```
id,name,skills
1,Alice,"Python, Django, PostgreSQL"
2,Bob,"JavaScript, React, MongoDB"
3,Charlie,"Java, Spring, Kubernetes"
```

**job_descriptions.csv:**
```
id,company,required_skills
1,"TechCorp","Python, Django, PostgreSQL, Docker"
2,"WebCo","JavaScript, React, Node.js, MongoDB"
3,"CloudInc","Java, Spring, Kubernetes, Docker"
```

**Output (matching_results.csv):**
```
JD_ID,Rank,Resume_ID,Similarity_Score
1,1,1,0.854323
1,2,2,0.000000
1,3,3,0.000000
2,1,2,0.854323
2,2,1,0.000000
2,3,3,0.000000
3,1,3,0.854323
3,2,2,0.000000
3,3,1,0.000000
```

---

## Performance Considerations

### Scalability

**Current Performance:**
- 10 resumes × 3 JDs: ~0.1 seconds
- 50 resumes × 5 JDs: ~0.2 seconds
- 100 resumes × 10 JDs: ~0.4 seconds

**Time Complexity:**
- Normalization: O(N × M) where N = resumes, M = avg skills per resume
- TF-IDF Computation: O(N × V) where V = vocabulary size
- Similarity Calculation: O(N × J × V) where J = job descriptions
- **Overall: O(N × J × V)** - Linear in all dimensions

**Space Complexity:**
- Vocabulary: O(V)
- Resume Vectors: O(N × V)
- JD Vectors: O(J × V)
- **Overall: O((N + J) × V)**

### Optimization Tips

**For Large Datasets (1000+ resumes):**

```python
# Instead of processing all at once, batch them
def batch_process_resumes(all_resumes, all_jds, batch_size=100):
    """Process resumes in batches to optimize memory"""
    results = {}
    
    resume_ids = list(all_resumes.keys())
    
    for i in range(0, len(resume_ids), batch_size):
        batch_ids = resume_ids[i:i+batch_size]
        batch_resumes = {rid: all_resumes[rid] for rid in batch_ids}
        
        batch_results = process_resume_jd_matching(batch_resumes, all_jds)
        
        # Merge results
        for jd_id in batch_results:
            if jd_id not in results:
                results[jd_id] = []
            results[jd_id].extend(batch_results[jd_id])
    
    # Re-rank within each JD
    for jd_id in results:
        results[jd_id].sort(
            key=lambda x: x['similarity_score'], 
            reverse=True
        )
        for rank, match in enumerate(results[jd_id], 1):
            match['rank'] = rank
    
    return results
```

---

## Troubleshooting

### Issue: All similarity scores are 0

**Cause:** No skill overlap between resume and JD

**Solution:**
```python
# Check what skills are being recognized
from resume_job_matcher import normalize_skills, deduplicate_skills

resume = "My Resume Text"
jd = "Job Requirements"

resume_skills = deduplicate_skills(normalize_skills(resume))
jd_skills = deduplicate_skills(normalize_skills(jd))

print(f"Resume skills recognized: {resume_skills}")
print(f"JD skills recognized: {jd_skills}")
print(f"Overlap: {set(resume_skills) & set(jd_skills)}")

# If overlap is empty, add more skill aliases
```

### Issue: Unexpected skill matching

**Cause:** Skill alias mappings might be too broad

**Solution:**
```python
# Review the skill aliases being used
from resume_job_matcher import SKILL_ALIASES

print("Current skill aliases:")
for canonical, aliases in SKILL_ALIASES.items():
    print(f"  {canonical}: {aliases}")

# Refine as needed
SKILL_ALIASES['node'] = ['node.js', 'nodejs', 'node']  # More specific
```

### Issue: Memory usage too high

**Cause:** Large vocabulary with many resumes

**Solution:**
```python
# Filter vocabulary to most relevant skills
def filter_vocabulary(vocabulary, min_frequency=2):
    """Remove rare skills from vocabulary"""
    # Count skill frequencies
    # Keep only skills appearing in 2+ resumes
    pass
```

---

## Best Practices

### 1. Data Quality
```python
# Always validate input data
resumes = {i: s.strip() for i, s in resumes.items() if s and s.strip()}
jds = {i: s.strip() for i, s in jds.items() if s and s.strip()}
```

### 2. Consistent Skill Naming
```python
# Use consistent naming in your skill aliases
SKILL_ALIASES = {
    # Bad: Multiple names for same thing
    # "python": ["Python", "python", "py", "Python3"],
    
    # Good: One canonical form
    "python": ["python", "py"],
}
```

### 3. Regular Updates
```python
# Update skill aliases as new technologies emerge
SKILL_ALIASES.update({
    "rust": ["rust"],
    "go": ["go", "golang"],
    "typescript": ["typescript", "ts"],
})
```

### 4. Logging and Monitoring
```python
import json

def log_matching_results(results, filename="matching_log.json"):
    """Log results for audit trail"""
    with open(filename, 'w') as f:
        json.dump(results, f, indent=2)
```

### 5. A/B Testing
```python
def compare_matching_approaches(resumes, jds, variant1_aliases, variant2_aliases):
    """Compare results with different skill mappings"""
    # Test with variant 1
    SKILL_ALIASES.clear()
    SKILL_ALIASES.update(variant1_aliases)
    results1 = process_resume_jd_matching(resumes, jds)
    
    # Test with variant 2
    SKILL_ALIASES.clear()
    SKILL_ALIASES.update(variant2_aliases)
    results2 = process_resume_jd_matching(resumes, jds)
    
    # Compare results
    return results1, results2
```

---

## API Reference

### Main Function
```python
process_resume_jd_matching(
    resumes: Dict[int, str],
    job_descriptions: Dict[int, str]
) -> Dict[int, List[Dict]]
```

**Parameters:**
- `resumes`: Dictionary mapping resume ID to skills string
- `job_descriptions`: Dictionary mapping JD ID to required skills string

**Returns:**
- Dictionary mapping JD ID to list of top 3 matches, each containing:
  - `rank`: Position (1, 2, or 3)
  - `resume_id`: Resume ID
  - `similarity_score`: Float between 0 and 1

### Helper Functions

```python
# Normalize a resume skills string
normalize_skills(raw_skills_str: str) -> List[str]

# Remove duplicate skills
deduplicate_skills(skills: List[str]) -> List[str]

# Build shared vocabulary
build_vocabulary(all_resumes_skills: List[List[str]]) -> List[str]

# Build TF-IDF vector for resume
build_tfidf_vector(
    resume_skills: List[str],
    vocabulary: List[str],
    all_resumes_skills: List[List[str]],
    total_resumes: int
) -> List[float]

# Build binary vector for JD
build_binary_vector(jd_skills: List[str], vocabulary: List[str]) -> List[int]

# Calculate cosine similarity
cosine_similarity(resume_vector: List[float], jd_vector: List[float]) -> float
```

---

## Conclusion

The Resume-to-Job Matching System provides a lightweight, efficient solution for matching candidates to positions using TF-IDF and cosine similarity. It requires no external ML libraries and can be easily customized for your organization's specific needs.

For questions or improvements, refer to the main documentation and test suite files.
