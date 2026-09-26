# bookbot

A guided project from Boot.dev's Python back-end curriculum, building a text analysis command-line tool.

This project was built as part of the [Build a BookBot in Python](https://www.boot.dev/courses/build-bookbot-python) guided project on [Boot.dev](https://www.boot.dev). It walks through constructing a command-line application that reads classic novels — or any plain text file — and generates a formatted analytics report, including total word count and per-character frequency sorted by occurrence.

Three sample books are included to analyze: *Frankenstein*, *Moby Dick*, and *Pride and Prejudice*.

## Local Setup

### Prerequisites

- Python 3.9+

### 1. Clone the repository

```bash
git clone https://github.com/gamefreak431/bookbot.git
cd bookbot
```

### 2. Get sample books

The books are not included in the repository. Run the following to download the three books used during the course:

```bash
mkdir -p books
curl -L "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/frankenstein.txt" -o books/frankenstein.txt
curl -L "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/mobydick.txt" -o books/mobydick.txt
curl -L "https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/prideandprejudice.txt" -o books/prideandprejudice.txt
```

### 3. Run the tool

Pass any plain text file as an argument:

```bash
python3 main.py books/frankenstein.txt
```

The report displays the total word count and the frequency of each alphabetic character, sorted from most to least common.

## Certificate

[![Boot.dev Build a BookBot in Python certificate](https://qvault-webapp-dynamic-assets.storage.googleapis.com/certificates/24cd3deb-ea6e-4df7-8338-06fa21c8c751.jpeg?v=1762670220)](https://www.boot.dev/certificates/24cd3deb-ea6e-4df7-8338-06fa21c8c751)