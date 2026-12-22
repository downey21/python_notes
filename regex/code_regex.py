# -*- coding: utf-8 -*-
# Regular expression notes (standard library `re`, plus pandas / polars string methods).
# Cell-based script (`# %%`): run cells in the VS Code / Jupyter interactive window
# or IPython, from the project root.
# `# ->` shows the value of the expression on that line.
#
# Cheat sheet
#   .        any character except newline      \d \D   digit / non-digit
#   ^ $      start / end of string             \w \W   word character [a-zA-Z0-9_] / non-word
#   [abc]    one of a, b, c                    \s \S   whitespace / non-whitespace
#   [^abc]   anything except a, b, c           \b \B   word boundary / non-boundary
#   a|b      a or b                            \A \Z   start / end of string (ignores MULTILINE)
#   * + ?    0+, 1+, 0 or 1 (greedy)           *? +? ??   lazy versions
#   {m} {m,} {m,n}   exactly m, at least m, m to n
#   (...)    capturing group                   (?:...)      non-capturing group
#   (?P<name>...)   named group                (?P=name) \1   backreference
#   (?=...) (?!...)     lookahead: followed by / not followed by
#   (?<=...) (?<!...)   lookbehind: preceded by / not preceded by
#
# For str patterns, \d \w \s \b are Unicode-aware (\w also matches Korean, accented letters, ...).
# Use re.ASCII to restrict them to ASCII.

# %% Setup
import re

import pandas as pd
import polars as pl

text = "Alice: 010-1234-5678, Bob: 010-9876-5432"

# %% raw strings (always write patterns as r"...")
len("\b") # -> 1
len(r"\b") # -> 2
re.findall("\bcat\b", "cat concat") # -> []
re.findall(r"\bcat\b", "cat concat") # -> ['cat']
# "\b" is a backspace character; r"\b" is backslash + b, which re reads as a word boundary.

# %% search / match / fullmatch (return a Match object or None)
re.search(r"\d+", "abc 123").group() # -> '123'
re.match(r"\d+", "abc 123") is None # -> True
re.fullmatch(r"\d+", "123abc") is None # -> True
# search: anywhere, match: only at the start, fullmatch: the whole string (good for validation)

if m := re.search(r"\d{3}-\d{4}-\d{4}", text): # check for None before calling .group()
    print(m.group(), m.start(), m.end(), m.span())

# %% findall / finditer
re.findall(r"\d{3}-\d{4}-\d{4}", text) # -> ['010-1234-5678', '010-9876-5432']

# With groups, findall returns the groups, not the whole match
re.findall(r"(\w+): (\S+\d)", text) # -> [('Alice', '010-1234-5678'), ('Bob', '010-9876-5432')]
re.findall(r"(ab)+", "ababab") # -> ['ab']
re.findall(r"(?:ab)+", "ababab") # -> ['ababab']

for m in re.finditer(r"(\w+): (\S+\d)", text): # iterator of Match objects (positions + groups)
    print(m.span(), m.group(1), m.group(2))

# %% groups
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Date: 2026-12-22")
m.group(0) # -> '2026-12-22'
m.group(1) # -> '2026'
m[1] # -> '2026'
m.groups() # -> ('2026', '12', '22')

# named groups
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", "Date: 2026-12-22")
m["year"] # -> '2026'
m.groupdict() # -> {'year': '2026', 'month': '12'}

# optional group that did not take part in the match
re.search(r"(\d+)(px)?", "10").groups() # -> ('10', None)
re.search(r"(\d+)(px)?", "10").groups(default="") # -> ('10', '')

# backreference: repeated word
re.findall(r"\b(\w+) \1\b", "this is is a test test") # -> ['is', 'test']

# %% sub (replace)
re.sub(r"\s+", " ", "a   b \t c") # -> 'a b c'
re.sub(r"\d", "#", "a1b2c3", count=2) # -> 'a#b#c3'
re.sub(r"(\d+)-(\d+)", r"\2-\1", "12-34") # -> '34-12'
re.sub(r"(?P<a>\d+)-(?P<b>\d+)", r"\g<b>-\g<a>", "12-34") # -> '34-12'
re.sub(r"(\d+)", r"\g<1>0", "7") # -> '70'
# \g<1>0 is group 1 followed by "0"; \10 would mean group 10

# function as replacement
re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b20") # -> 'a2 b40'
re.sub(r"(?<!^)(?=[A-Z])", "_", "camelCaseName").lower() # -> 'camel_case_name'
re.sub(r"_(\w)", lambda m: m.group(1).upper(), "snake_case_name") # -> 'snakeCaseName'

re.subn(r"\d", "#", "a1b2") # -> ('a#b#', 2)

# %% split
re.split(r"[,;\s]+", "a, b;c  d") # -> ['a', 'b', 'c', 'd']
re.split(r"([+-])", "1+2-3") # -> ['1', '+', '2', '-', '3']
re.split(r",", "a,b,c", maxsplit=1) # -> ['a', 'b,c']
# a capturing group keeps the separators

# %% greedy vs. lazy
html = "<b>one</b><b>two</b>"
re.findall(r"<b>.*</b>", html) # -> ['<b>one</b><b>two</b>']
re.findall(r"<b>.*?</b>", html) # -> ['<b>one</b>', '<b>two</b>']
re.findall(r"<b>([^<]*)</b>", html) # -> ['one', 'two']
# For real HTML use a parser (e.g. BeautifulSoup), not regex.

# %% lookahead / lookbehind (check the context without consuming it)
re.findall(r"\d+(?= USD)", "10 USD, 20 EUR") # -> ['10']
re.findall(r"(?<=\$)\d+", "$10, 20") # -> ['10']
re.findall(r"\b\w+\b(?!\()", "f(x) + y") # -> ['x', 'y']
re.sub(r"(?<=\d)(?=(?:\d{3})+$)", ",", "1234567") # -> '1,234,567'
bool(re.fullmatch(r"(?=.*[A-Za-z])(?=.*\d).{8,}", "passw0rd")) # -> True
# In `re`, a lookbehind must have a fixed width: (?<=a+) is an error.

# %% flags
re.findall(r"cat", "Cat CAT cat", flags=re.IGNORECASE) # -> ['Cat', 'CAT', 'cat']
re.findall(r"^\w+", "one 1\ntwo 2") # -> ['one']
re.findall(r"^\w+", "one 1\ntwo 2", flags=re.MULTILINE) # -> ['one', 'two']
re.findall(r"a.b", "a\nb") # -> []
re.findall(r"a.b", "a\nb", flags=re.DOTALL) # -> ['a\nb']
re.findall(r"(?i)cat", "Cat") # -> ['Cat']
re.findall(r"^cat$", "Cat\nCAT", flags=re.I | re.M) # -> ['Cat', 'CAT']
# Pass flags / count / maxsplit by keyword: re.sub(p, r, s, re.I) silently uses re.I as count
# (positional use is deprecated since Python 3.13).

# %% compile (reuse a pattern; VERBOSE allows whitespace and comments)
date_pattern = re.compile(
    r"""
    (?P<year>\d{4})             # year
    [-/.]                       # separator
    (?P<month>0[1-9]|1[0-2])    # month 01-12
    [-/.]
    (?P<day>0[1-9]|[12]\d|3[01])  # day 01-31
    """,
    flags=re.VERBOSE,
)
date_pattern.findall("2026-12-22, 2026/01/05, 2026-13-01") # -> [('2026', '12', '22'), ('2026', '01', '05')]
date_pattern.sub(r"\g<day>.\g<month>.\g<year>", "2026-12-22") # -> '22.12.2026'

# %% escape (treat a string literally)
re.escape("1.5 (a+b)") # -> '1\\.5\\ \\(a\\+b\\)'
re.findall(re.escape("1.5"), "1.5 125") # -> ['1.5']
re.findall(r"1.5", "1.5 125") # -> ['1.5', '125']

# any of several literal words (longest first, since | takes the first alternative that matches)
words = ["C", "C++", "R"]
pattern = "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True))
re.findall(pattern, "C++, C, R") # -> ['C++', 'C', 'R']

# %% Unicode / Korean
re.findall(r"\w+", "\uac00\ub098 abc 12") == ["\uac00\ub098", "abc", "12"] # -> True
re.findall(r"\w+", "\uac00\ub098 abc 12", flags=re.ASCII) # -> ['abc', '12']
re.sub(r"[^\uac00-\ud7a3]", "", "abc \uac00\ub098 12") == "\uac00\ub098" # -> True
# [\uac00-\ud7a3] is the range of complete Hangul syllables (does not include single jamo).

# %% common patterns (simple versions, not full validators)
re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", "x=-1.5, y=2e-3, z=.7") # -> ['-1.5', '2e-3', '.7']
re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "mail: a.b@example.com, x@y") # -> ['a.b@example.com']
re.findall(r"https?://[^\s)]+", "see https://example.com/a?b=1 now") # -> ['https://example.com/a?b=1']
re.search(r"([^/]+)\.(\w+)$", "data/raw/sample_01.csv").groups() # -> ('sample_01', 'csv')
re.sub(r"^\s+|\s+$", "", "  abc  ") # -> 'abc'
# Plain string methods are simpler when they are enough: strip, split, replace, startswith,
# removeprefix, `"a" in s`.

# %% pandas
df = pd.DataFrame({"id": ["S01_ctrl_24h", "S02_drug_48h", "bad"]})

df[df["id"].str.contains(r"_\d+h$")] # filter rows; use na=False if there are missing values
df["id"].str.contains(".", regex=False) # literal search (contains uses regex by default)
df["id"].str.fullmatch(r"[a-z]+")
df["id"].str.replace(r"_\d+h$", "", regex=True) # replace is literal by default
df["id"].str.extract(r"(?P<sample>S\d+)_(?P<group>\w+)_(?P<hour>\d+)h") # named groups -> columns, no match -> NaN
df["id"].str.extract(r"(\d+)h", expand=False) # one group -> Series
df["id"].str.findall(r"\d+") # list per row
df["id"].str.extractall(r"(\d+)") # one row per match (MultiIndex)
df["id"].str.split(r"_|-", regex=True, expand=True)
df.filter(regex="^i") # select columns by name

# %% polars (Rust regex engine: no lookaround or backreferences in patterns)
df_pl = pl.DataFrame({"id": ["S01_ctrl_24h", "S02_drug_48h", "bad"]})

df_pl.filter(pl.col("id").str.contains(r"_\d+h$"))
df_pl.with_columns(
    hour=pl.col("id").str.extract(r"(\d+)h", 1).cast(pl.Int64), # group 1, no match -> null
    numbers=pl.col("id").str.extract_all(r"\d+"), # list of whole matches
    n_digits=pl.col("id").str.count_matches(r"\d"),
    short=pl.col("id").str.replace(r"_\d+h$", ""), # first match; replace_all for every match
    swapped=pl.col("id").str.replace(r"^(\w+)_(\w+)_", "${2}_${1}_"), # groups: ${1}, not \1
)
df_pl.select(
    pl.col("id").str.extract_groups(r"(?<sample>S\d+)_(?<group>\w+)_(?<hour>\d+)h")
).unnest("id") # named groups -> columns
df_pl.select(pl.col("^i.*$")) # select columns by name (needs ^...$)

# %% pitfalls
# - Nested quantifiers such as (a+)+$ can take exponential time on non-matching input
#   (catastrophic backtracking). Rewrite as a+$, or use possessive / atomic forms
#   (Python 3.11+): a++ , (?>a+).
# - $ also matches just before a trailing newline; use \Z or fullmatch for strict validation.
bool(re.search(r"^\d+$", "123\n")) # -> True
bool(re.fullmatch(r"\d+", "123\n")) # -> False
# - The third-party `regex` package adds variable-width lookbehind, \p{...} classes and fuzzy matching.
