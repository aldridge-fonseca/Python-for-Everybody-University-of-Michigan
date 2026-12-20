# Python for Everybody — University of Michigan coursework

Archived Python coursework scripts covering programming basics, data structures, web data, and SQLite databases.

> Status: archived coursework; preserved for reference, not actively maintained.

## Overview

This repository contains coursework scripts committed in 2019 while working through the University of Michigan's Python for Everybody materials. It is a learning archive rather than a package or production application. Most scripts are small exercises; several prompt for input, read local data files, contact course endpoints, or write SQLite databases.

Course background: [Python for Everybody (PY4E)](https://www.py4e.com/) and [Michigan Online](https://online.umich.edu/series/python-for-everybody/).

## Contents

| Directory | What it contains |
| --- | --- |
| [Course 1 - Programming for Everybody](Course%201%20-%20Programming%20for%20Everybody/) | Introductory input/output, conditional logic, loops, functions, and string parsing exercises. |
| [Course 2 - Python Data Structures](Course%202%20-%20Python%20Data%20Structures/) | File, list, and dictionary exercises for counting, sorting, and summarizing text data. |
| [Course 3 - Using Python to Access Web Data](Course%203%20-%20Using%20Python%20to%20Access%20Web%20Data/) | Regular expressions, a raw HTTP socket example, XML and JSON parsing, a geography lookup exercise, and BeautifulSoup examples. |
| [Course 4- Using Databases with Python](Course%204-%20Using%20Databases%20with%20Python/) | SQLite exercises for rosters, email counts, generated user data, and music-track imports, plus committed database artifacts. |

## Quick start

Python 3 is required. The top-level course scripts use only the Python standard library; no dependency installation is required.

Run scripts from the directory that contains them because several open data files using relative paths:

```bash
python3 "Course 1 - Programming for Everybody/Assignment_0.py"
# Hello Mars

cd "Course 3 - Using Python to Access Web Data"
python3 regex_sum.py
# When prompted, enter: regex_sample.txt
# Output: 445833
```

## Course 4 data flow

The database exercises connect input files, scripts, and SQLite outputs. The dotted line marks input that is not included in this repository.

```mermaid
flowchart LR
    roster["roster_data.json"] --> courses["courses.py"] --> coursedb[("Databases/coursedb.sqlite")]
    mbox["mbox.txt"] --> email["emaildb.py"] --> emaildb[("Databases/emaildb.sqlite")]
    library["Library.xml (not included)"] -.-> tracks["tracks.py"] --> trackdb[("Databases/trackdb.sqlite")]
```

## Known issues

The code here is kept exactly as it was submitted. These bugs were found during a 2026 review and deliberately **not** fixed in the archived code:

- Some Course 3 web-data scripts (for example `bs4/BeautifulSoup.py`) use `urllib.request` after only `import urllib`, which can fail with `AttributeError`.
- Those scripts disable HTTPS certificate verification, as the original course material did. Do not copy that pattern.
- The link-following exercise in `BeautifulSoup2.py` can follow one more link than requested.

Tested fixes are preserved, unmerged, on the [`fix/web-exercise-imports`](https://github.com/aldridge-fonseca/Python-for-Everybody-University-of-Michigan/tree/fix/web-exercise-imports) branch ([pull request #2](https://github.com/aldridge-fonseca/Python-for-Everybody-University-of-Michigan/pull/2)), if you ever need working versions.

## Limitations

- This is not a tested or packaged application; scripts are preserved as coursework exercises.
- Network examples depend on external course endpoints that may change or become unavailable.
- Some web-data examples disable TLS certificate verification as part of the original exercise; do not reuse that pattern in production code.
- `Library.xml` is not included, so the music-track import cannot run end to end unless that input is supplied.
- Some file-processing exercises expect input files in particular locations or prompt for filenames.
- Several database scripts drop and recreate their tables when run.

## Contributing

This repository is preserved for reference and is not actively maintained. Issues or pull requests may not be reviewed.
