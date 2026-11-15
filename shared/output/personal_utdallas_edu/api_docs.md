# API for https://personal.utdallas.edu/~John.cole/

Designed by Nemotron (`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`) from 129 extracted records. Reads come from the database (SpacetimeDB); writes are performed live on the legacy site by the Operator and verified.

The checker found 2 problem(s) in the first design; Nemotron fixed them in one round (0 left, 0 endpoint(s) dropped).

| Method | Path | Source | What it does |
|---|---|---|---|
| GET | `/announcements` | database | Retrieve a list of announcements with optional filtering, pagination, and sorting. |
| GET | `/announcements/{id}` | database | Retrieve a single announcement by its legacy ID. |
| GET | `/announcements/search` | database | Search announcements by free‑text query. |
| GET | `/courses` | database | List Course records, with filters |
| GET | `/courses/{id}` | database | One Course by its legacy id |
| GET | `/courses/search` | database | Full-text search over course_name, schedule_description |
| GET | `/documents` | database | List Document records, with filters |
| GET | `/documents/{id}` | database | One Document by its legacy id |
| GET | `/documents/search` | database | Full-text search over title, text, source_url, found_on |
| GET | `/projects` | database | List Project records, with filters |
| GET | `/projects/{id}` | database | One Project by its legacy id |
| GET | `/projects/search` | database | Full-text search over description |
| GET | `/class_sessions` | database | List ClassSession records, with filters |
| GET | `/class_sessions/{id}` | database | One ClassSession by its legacy id |
| GET | `/class_sessions/search` | database | Full-text search over date, topic |
| GET | `/course_infos` | database | List CourseInfo records, with filters |
| GET | `/course_infos/{id}` | database | One CourseInfo by its legacy id |
| GET | `/course_infos/search` | database | Full-text search over course_title |

## Announcement

12 records. Fields: `date_posted` (string), `announcement` (string)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /announcements`

Retrieve a list of announcements with optional filtering, pagination, and sorting.

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |
| `sort` | query | string | sort field, `-` = descending |  |
| `announcement` | query | string | `announcement` contains (case-insensitive) |  |

Example request:

```http
GET /announcements?limit=3
```

Response (real data):

```json
{
  "total": 12,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "707359fc4ff1",
      "date_posted": "12/18/2023",
      "announcement": "From Cal Newport's book Deep Work: The Deep Work Hypothesis: The ability to perform deep work is becoming increasingly rare at exactly the same time that it is becoming increasingly valuable in our economy. As a consequence, the few who cultivate this skill and then make it the core of their working life will thrive."
    },
    {
      "legacy_id": "48bb2587f194",
      "date_posted": "3/19/2022",
      "announcement": "Use of GitHub. Some students use this for programming assignments, which is fine if it is a private repository. Code on a public repository can be found by anyone, including your classmates. If I find your code publicly available I will warn you once. The second time I will let you deal with the Office of Community Standards and Conduct, which may or may not have a problem with this."
    },
    "... 1 more"
  ]
}
```

### `GET /announcements/{id}`

Retrieve a single announcement by its legacy ID.

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /announcements/707359fc4ff1
```

Response (real data):

```json
{
  "legacy_id": "707359fc4ff1",
  "date_posted": "12/18/2023",
  "announcement": "From Cal Newport's book Deep Work: The Deep Work Hypothesis: The ability to perform deep work is becoming increasingly rare at exactly the same time that it is becoming increasingly valuable in our economy. As a consequence, the few who cultivate this skill and then make it the core of their working life will thrive."
}
```

### `GET /announcements/search`

Search announcements by free‑text query.

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `date_posted`, `announcement` | yes |

Example request:

```http
GET /announcements/search?q=computer&limit=3
```

Response (real data):

```json
{
  "total": 3,
  "limit": 50,
  "offset": 0,
  "items": [
    {
      "legacy_id": "446946cc0662",
      "date_posted": "8/1/2017",
      "announcement": "As a teacher, I will be competing for your attention. Other things competing for that most valuable commodity are your cell phone, your computer, other people in the class, and your own thoughts. Here is a ted.com video on how the tech companies manipulate you to keep your attention on what they want you to see. This is particularly useful if you're taking a human-computer interactions or virtual reality course. Also highly recommended for freshmen."
    },
    {
      "legacy_id": "b36bb36bd5aa",
      "date_posted": "6/10/2016",
      "announcement": "Computer Science Department attendance policy: If you miss the first three classes, your final grade will be one letter grade lower than it would have been had you attended. If you miss the first four classes, this is an automatic F grade. See the course syllabus on how I will apply this for your class."
    },
    "... 1 more"
  ]
}
```


## Course

79 records. Fields: `course_name` (string), `schedule_description` (string)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /courses`

List Course records, with filters

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `course_name` | query | string | `course_name` contains (case-insensitive) |  |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /courses?limit=3
```

Response (real data):

```json
{
  "total": 79,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "CS3162Fall2026.htm",
      "course_name": "Courses Fall 2026",
      "schedule_description": "CS3162 Professional Responsibility in CS and SE on Tuesday/Thursday from 8:00 AM to 8:50 (Section 052) and 9:00 to 9:50 (Section 051) in SCI 1.220"
    },
    {
      "legacy_id": "a4994099e133",
      "course_name": "Courses Fall 2026",
      "schedule_description": "CS4485.0W1 Senior Design on Tuesday from 1:00 to 3:00; Friday from 2:15 to 4:00 Online on Teams; in person meetings TBA"
    },
    "... 1 more"
  ]
}
```

### `GET /courses/{id}`

One Course by its legacy id

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /courses/CS3162Fall2026.htm
```

Response (real data):

```json
{
  "legacy_id": "CS3162Fall2026.htm",
  "course_name": "Courses Fall 2026",
  "schedule_description": "CS3162 Professional Responsibility in CS and SE on Tuesday/Thursday from 8:00 AM to 8:50 (Section 052) and 9:00 to 9:50 (Section 051) in SCI 1.220"
}
```

### `GET /courses/search`

Full-text search over course_name, schedule_description

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `course_name`, `schedule_description` | yes |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /courses/search?q=courses&limit=3
```

Response (real data):

```json
{
  "total": 79,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "CS3162Fall2026.htm",
      "course_name": "Courses Fall 2026",
      "schedule_description": "CS3162 Professional Responsibility in CS and SE on Tuesday/Thursday from 8:00 AM to 8:50 (Section 052) and 9:00 to 9:50 (Section 051) in SCI 1.220"
    },
    {
      "legacy_id": "a4994099e133",
      "course_name": "Courses Fall 2026",
      "schedule_description": "CS4485.0W1 Senior Design on Tuesday from 1:00 to 3:00; Friday from 2:15 to 4:00 Online on Teams; in person meetings TBA"
    },
    "... 1 more"
  ]
}
```


## Document

2 records. Fields: `title` (string), `page` (integer), `text` (string), `source_url` (string), `found_on` (string), `file_type` (enum)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /documents`

List Document records, with filters

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `title` | query | string | `title` contains (case-insensitive) |  |
| `min_page` | query | integer | `page` ≥ |  |
| `max_page` | query | integer | `page` ≤ |  |
| `file_type` | query | enum | `file_type` equals: `image`, `pdf` |  |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |
| `sort` | query | string | sort field, `-` = descending: `page`, `-page` |  |

Example request:

```http
GET /documents?min_page=1&file_type=image&limit=3
```

Response (real data):

```json
{
  "total": 2,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "scantronform-38d8f6-p1",
      "title": "ScanTron form, correctly filled out",
      "page": 1,
      "text": "TEST ANSWER SHEET B Form No. 19641\n\n\\begin{tabular}{cc}\n\\multirow{2}{*}{**SCORE**} & **# CORRECT**\\\\\n & **% CORRECT**\\\\\n\\multirow{2}{*}{RESCORE} & # CORRECT\\\\\n & % CORRECT\\\\\n\\multirow{2}{*}{ROSTER NUMBER} & SCORE\\\\\n & RESCORE\\\\\n\\end{tabular}\n\n\n\\begin{tabular}{cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
      "source_url": "https://personal.utdallas.edu/~John.cole/Images/ScantronForm.png",
      "found_on": "https://personal.utdallas.edu/~John.cole/",
      "file_type": "image"
    },
    {
      "legacy_id": "pongscreen2-fa3f09-p1",
      "title": "High Scores",
      "page": 1,
      "text": "\\begin{tabular}{cc}\n\\multicolumn{2}{c}{High Scores}\\\\\nJohn & 69 Sat May 27 08:57:37 2017\\\\\nJ C & 57 Thu May 25 16:03:49 2017\\\\\nJc aaa & 26 Thu May 25 21:55:28 2017\\\\\nJ C dddd & 23 Fri May 26 06:10:50 2017\\\\\nJohn & 20 Sat May 27 22:12:59 2017\\\\\nBeth & 19 Sat May 27 22:20:35 2017\\\\\nJohn & 19 Sat May 27 11:07:37 2017\\\\\nJohn & 13 Sat May 27 16:53:28 2017\\\\\nJC 12 & 12 Thu May 25 15:00:43 2017\\\\\nJC & 11 Thu May 25 15:58:18 2017\\\\\nJohn & 11 Sat May 27 22:09:51 2017\\\\\nJohn & 11 Sat May 27 10:52:05 2017\\\\\n\\end{tabular}",
      "source_url": "https://personal.utdallas.edu/~John.cole/Projects/Pongscreen2.png",
      "found_on": "https://personal.utdallas.edu/~John.cole/Projects/AndroidPong.html",
      "file_type": "image"
    }
  ]
}
```

### `GET /documents/{id}`

One Document by its legacy id

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /documents/scantronform-38d8f6-p1
```

Response (real data):

```json
{
  "legacy_id": "scantronform-38d8f6-p1",
  "title": "ScanTron form, correctly filled out",
  "page": 1,
  "text": "TEST ANSWER SHEET B Form No. 19641\n\n\\begin{tabular}{cc}\n\\multirow{2}{*}{**SCORE**} & **# CORRECT**\\\\\n & **% CORRECT**\\\\\n\\multirow{2}{*}{RESCORE} & # CORRECT\\\\\n & % CORRECT\\\\\n\\multirow{2}{*}{ROSTER NUMBER} & SCORE\\\\\n & RESCORE\\\\\n\\end{tabular}\n\n\n\\begin{tabular}{cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
  "source_url": "https://personal.utdallas.edu/~John.cole/Images/ScantronForm.png",
  "found_on": "https://personal.utdallas.edu/~John.cole/",
  "file_type": "image"
}
```

### `GET /documents/search`

Full-text search over title, text, source_url, found_on

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `title`, `text`, `source_url`, `found_on` | yes |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /documents/search?q=tabular&limit=3
```

Response (real data):

```json
{
  "total": 2,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "scantronform-38d8f6-p1",
      "title": "ScanTron form, correctly filled out",
      "page": 1,
      "text": "TEST ANSWER SHEET B Form No. 19641\n\n\\begin{tabular}{cc}\n\\multirow{2}{*}{**SCORE**} & **# CORRECT**\\\\\n & **% CORRECT**\\\\\n\\multirow{2}{*}{RESCORE} & # CORRECT\\\\\n & % CORRECT\\\\\n\\multirow{2}{*}{ROSTER NUMBER} & SCORE\\\\\n & RESCORE\\\\\n\\end{tabular}\n\n\n\\begin{tabular}{cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
      "source_url": "https://personal.utdallas.edu/~John.cole/Images/ScantronForm.png",
      "found_on": "https://personal.utdallas.edu/~John.cole/",
      "file_type": "image"
    },
    {
      "legacy_id": "pongscreen2-fa3f09-p1",
      "title": "High Scores",
      "page": 1,
      "text": "\\begin{tabular}{cc}\n\\multicolumn{2}{c}{High Scores}\\\\\nJohn & 69 Sat May 27 08:57:37 2017\\\\\nJ C & 57 Thu May 25 16:03:49 2017\\\\\nJc aaa & 26 Thu May 25 21:55:28 2017\\\\\nJ C dddd & 23 Fri May 26 06:10:50 2017\\\\\nJohn & 20 Sat May 27 22:12:59 2017\\\\\nBeth & 19 Sat May 27 22:20:35 2017\\\\\nJohn & 19 Sat May 27 11:07:37 2017\\\\\nJohn & 13 Sat May 27 16:53:28 2017\\\\\nJC 12 & 12 Thu May 25 15:00:43 2017\\\\\nJC & 11 Thu May 25 15:58:18 2017\\\\\nJohn & 11 Sat May 27 22:09:51 2017\\\\\nJohn & 11 Sat May 27 10:52:05 2017\\\\\n\\end{tabular}",
      "source_url": "https://personal.utdallas.edu/~John.cole/Projects/Pongscreen2.png",
      "found_on": "https://personal.utdallas.edu/~John.cole/Projects/AndroidPong.html",
      "file_type": "image"
    }
  ]
}
```


## Project

9 records. Fields: `description` (string)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /projects`

List Project records, with filters

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /projects?limit=3
```

Response (real data):

```json
{
  "total": 9,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "Robotics.html",
      "description": "Robot built for the workshop at PES University."
    },
    {
      "legacy_id": "HomeControl.html",
      "description": "Home Monitoring and Control system running at my house. This uses a combination of Arduino and Raspberry Pi boards."
    },
    "... 1 more"
  ]
}
```

### `GET /projects/{id}`

One Project by its legacy id

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /projects/Robotics.html
```

Response (real data):

```json
{
  "legacy_id": "Robotics.html",
  "description": "Robot built for the workshop at PES University."
}
```

### `GET /projects/search`

Full-text search over description

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `description` | yes |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /projects/search?q=robot&limit=3
```

Response (real data):

```json
{
  "total": 3,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "Robotics.html",
      "description": "Robot built for the workshop at PES University."
    },
    {
      "legacy_id": "81010efd7c4a",
      "description": "This clip shows a robot following the edge of a circular table. The infrared sensors on the arms dectect the table and the code then tells the motors to turn the robot. This one was built by Anant Kumar Singh and Arpita Nigam under my direction."
    },
    "... 1 more"
  ]
}
```


## ClassSession

17 records. Fields: `week` (string), `date` (string), `topic` (string), `assignments` (string)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /class_sessions`

List ClassSession records, with filters

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `week` | query | string | `week` equals: `7`, `Week`, `1`, `2`, `3`, `4`, `5`, `6` |  |
| `date` | query | string | `date` contains (case-insensitive) |  |
| `topic` | query | string | `topic` contains (case-insensitive) |  |
| `assignments` | query | string | `assignments` equals: `Assignments`, `Homework 1`, `Homework 2`, `Homework 3`, `Homework 4` |  |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /class_sessions?week=7&limit=3
```

Response (real data):

```json
{
  "total": 2,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "8d9f2dfbb7b5",
      "week": 7,
      "date": "Dec 1",
      "topic": "Chapter 9 -- Professional Ethics and Responsibilities"
    },
    {
      "legacy_id": "7f8c4147f489",
      "week": 7,
      "date": "Dec 8",
      "topic": "Test Review"
    }
  ]
}
```

### `GET /class_sessions/{id}`

One ClassSession by its legacy id

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /class_sessions/404b4ac5cf1c
```

Response (real data):

```json
{
  "legacy_id": "404b4ac5cf1c",
  "week": "Week",
  "date": "Date",
  "topic": "Topic",
  "assignments": "Assignments"
}
```

### `GET /class_sessions/search`

Full-text search over date, topic

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `date`, `topic` | yes |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /class_sessions/search?q=chapter&limit=3
```

Response (real data):

```json
{
  "total": 10,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "e39abba43b61",
      "week": 1,
      "date": "Oct 20",
      "topic": "Course Introduction -- Chapter1: The Rapid Pace of Change"
    },
    {
      "legacy_id": "f836a1a16406",
      "date": "Oct 22",
      "topic": "Chapter 1 continued"
    },
    "... 1 more"
  ]
}
```


## CourseInfo

10 records. Fields: `schedule_description` (string), `course_title` (string)

_No form was seen for this entity on the legacy site, so it has no write endpoints._

### `GET /course_infos`

List CourseInfo records, with filters

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `schedule_description` | query | string | `schedule_description` equals: `Section 052: Tuesday/Thursday from 8:00 AM to 8:50 AM 8-week session from January 20 to March 9, 2026 Section 051: Tuesday/Thursday from 9:00 AM to 9:50 AM 8-week session from January 20 to March 9, 2026 Section 092: Tuesday/Thursday from 8:00 AM to 8:50 AM 8-week session from March 23 to May 8, 2026 Section 091: Tuesday/Thursday from 9:00 AM to 9:50 AM 8-week session from March 23 to May 8, 2026`, `Room: SCI 1.220`, `Last update: 5/15/2026`, `Schedule for Section 051 & 052 Schedule for Section 091 & 092` |  |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /course_infos?schedule_description=Last+update%3A+5%2F15%2F2026&limit=3
```

Response (real data):

```json
{
  "total": 1,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "a6c027f6e38c",
      "course_title": "Graders:",
      "schedule_description": "Last update: 5/15/2026"
    }
  ]
}
```

### `GET /course_infos/{id}`

One CourseInfo by its legacy id

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `id` | path | string | legacy id | yes |

Example request:

```http
GET /course_infos/322a9e51c1af
```

Response (real data):

```json
{
  "legacy_id": "322a9e51c1af",
  "course_title": "CS3162 Professional Responsibility in CS and SE Fall 2026"
}
```

### `GET /course_infos/search`

Full-text search over course_title

| Name | In | Type | Meaning | Required |
|---|---|---|---|---|
| `q` | query | string | searches `course_title` | yes |
| `limit` | query | integer | max rows (default 50) |  |
| `offset` | query | integer | skip rows |  |

Example request:

```http
GET /course_infos/search?q=ability&limit=3
```

Response (real data):

```json
{
  "total": 1,
  "limit": 3,
  "offset": 0,
  "items": [
    {
      "legacy_id": "5396a4840c1f",
      "course_title": "Learning Outcomes Ability to understand professional issues and responsibilities Ability to understand ethical issues and responsibilities Ability to understand legal issues and responsibilities Ability to understand security issues and responsibilities Ability to understand social issues and responsibilities Ability to analyze the local impact of computing Ability to analyze the global impact of computing"
    }
  ]
}
```

