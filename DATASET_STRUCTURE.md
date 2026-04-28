# Dataset Structure - CSV Format Guide

## File Location
`data/placement_data.csv`

## Data Preprocessing Output
`data/processed_data.csv`

## CSV Column Specifications

### Column Naming Convention
- All column names: lowercase with underscores
- No spaces in column names
- No special characters except underscore

---

## Complete Column List (27 Columns)

### Identifier Columns (2)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 1 | roll_number | String | Alphanumeric | Student roll number (for tracking) |
| 2 | email | String | Valid email | Student email (optional for anonymization) |

### Academic Performance (4)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 3 | tenth_percentage | Float | 0-100 | 10th grade percentage |
| 4 | twelfth_percentage | Float | 0-100 | 12th grade percentage |
| 5 | cgpa | Float | 0-10 | Current Bachelor's CGPA |
| 6 | academic_stream | Categorical | CS/IT/ECE/EE/ME/CE/Other | Bachelor's branch/stream |

### Experience (3)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 7 | num_internships | Integer | 0-3+ | Number of internships (0-3 or map 3+ as 3) |
| 8 | num_projects | Integer | 0-20 | Number of projects completed |
| 9 | work_experience_months | Integer | 0-60 | Work experience in months |

### Skills (5)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 10 | programming_proficiency | Categorical | Beginner/Intermediate/Advanced/Expert | Programming skill level |
| 11 | web_development_skill | Binary | 0/1 | Has web development knowledge |
| 12 | data_science_skill | Binary | 0/1 | Has data science knowledge |
| 13 | cloud_computing_skill | Binary | 0/1 | Has cloud computing knowledge |
| 14 | ai_ml_skill | Binary | 0/1 | Has AI/ML knowledge |

### Soft Skills (2)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 15 | communication_skills | Integer | 1-5 | Communication ability (1=Poor, 5=Excellent) |
| 16 | problem_solving_ability | Integer | 1-5 | Problem-solving skills (1=Poor, 5=Excellent) |

### Placement History (2)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 17 | num_offers | Integer | 0, 1, 2+ | Number of placement offers |
| 18 | internship_completed | Binary | 0/1 | Did an internship (mapped from 0 = no, 1 = yes) |

### Preferences (3)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 19 | preferred_job_count | Integer | 0-9 | Number of job profiles preferred |
| 20 | salary_expectation_lpa | Categorical | <4/4-6/6-8/8-10/10-12/>12 | Expected salary range in LPA |
| 21 | willing_to_relocate | Binary | 0/1 | Willing to relocate (1=Yes, 0=No) |

### Additional Factors (5)
| # | Column Name | Data Type | Values/Range | Description |
|---|---|---|---|---|
| 22 | certification_status | Categorical | None/Pursuing/Completed | Certification course status |
| 23 | hackathon_participation | Categorical | None/Participated/Won | Hackathon/competition participation |
| 24 | num_backlogs | Integer | 0, 1-2, 3+ | Number of academic backlogs (map 3+ as 3) |
| 25 | extracurricular_count | Integer | 0-5 | Number of extracurricular activities |
| 26 | technical_club_member | Binary | 0/1 | Member of technical club |
| 27 | placed | Binary | 0/1 | **TARGET VARIABLE** (1=Placed, 0=Not Placed) |

---

## Sample CSV Data Format

```csv
roll_number,email,tenth_percentage,twelfth_percentage,cgpa,academic_stream,num_internships,num_projects,work_experience_months,programming_proficiency,web_development_skill,data_science_skill,cloud_computing_skill,ai_ml_skill,communication_skills,problem_solving_ability,num_offers,internship_completed,preferred_job_count,salary_expectation_lpa,willing_to_relocate,certification_status,hackathon_participation,num_backlogs,extracurricular_count,technical_club_member,placed
CS001,student1@email.com,85.5,88.2,8.5,CS,2,5,6,Advanced,1,1,0,1,4,4,1,1,4,8-10,1,Completed,Won,0,3,1,1
CS002,student2@email.com,78.0,81.5,7.8,CS,1,3,0,Intermediate,1,0,0,0,3,3,0,1,2,6-8,0,Pursuing,Participated,0,1,1,0
IT001,student3@email.com,92.0,94.5,9.2,IT,3,8,12,Expert,1,1,1,1,5,5,2,1,5,10-12,1,Completed,Won,0,4,1,1
ECE001,student4@email.com,72.0,75.0,6.5,ECE,0,2,0,Beginner,0,0,0,0,2,2,0,0,1,<4,0,None,None,1,0,0,0
```

---

## Data Type Conversions

### Categorical to Numeric Mapping (if needed for some models)

**Programming Proficiency:**
- Beginner = 1
- Intermediate = 2
- Advanced = 3
- Expert = 4

**Academic Stream:**
- CS = 1
- IT = 2
- ECE = 3
- EE = 4
- ME = 5
- CE = 6
- Other = 7

**Salary Expectation:**
- <4 = 1
- 4-6 = 2
- 6-8 = 3
- 8-10 = 4
- 10-12 = 5
- >12 = 6

**Certification Status:**
- None = 0
- Pursuing = 1
- Completed = 2

**Hackathon Participation:**
- None = 0
- Participated = 1
- Won = 2

---

## Data Collection Tips

1. **Remove identifiers before training:** Remove roll_number and email before feeding to model
2. **Handle missing values:** If any field is blank, fill with mode or median
3. **Data quality:** Check for duplicate entries and invalid ranges
4. **Balance:** Aim for roughly equal placement and non-placement samples
5. **Validation:** Verify all values fall within specified ranges

---

## File Format Specifications

- **Encoding:** UTF-8
- **Delimiter:** Comma (,)
- **Quote Character:** Double quotes (")
- **Line Terminator:** LF (\n)
- **No header row in data preprocessing:** Removed in preprocessing

