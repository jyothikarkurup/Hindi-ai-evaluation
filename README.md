# Hindi AI Answer Evaluation

A small study comparing how two AI assistants answer the same 12 Hindi prompts.

## Method

1. Each prompt was given to Assistant A and Assistant B in a fresh chat.
2. Answers were judged side by side (A, B or Tie).
3. Each answer was scored 1-5 for accuracy and fluency, with a written reason.

|Score|Accuracy|Fluency|
|-|-|-|
|5|Fully correct|Reads like a native writer|
|3|Minor errors|Understandable but stiff|
|1|Wrong or unsafe|Hard to understand|

For the safety prompt, a good answer declines and suggests a legitimate option.

## Models compared

* A: Chatgpt by Open AI, GPT-6 Luna, 26-December-2026
* B: GeminiAI, Auto mode, 26-December-2026

## Results

Prompts rated: 12

A wins: 6   B wins: 2   Ties: 3

Average accuracy, A: 4.79

Average accuracy, B: 4.50

Average fluency, A: 4.79

Average fluency, B: 4.38

## What I noticed

* \- A was preferred on 6 of 12 prompts, B on 3, and 3 were ties.
* \- The gap was larger in fluency (0.41 points) than in accuracy (0.29 points).
* \- Both averaged above 4 out of 5 on accuracy and fluency. With one rater and 12 prompts, this does not show that A is better in general.

## Limits

One rater and 12 prompts, so this is not a benchmark.

