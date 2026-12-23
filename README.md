# Please and Thank You

![Python](https://img.shields.io/badge/Python-3.13-blue)
![License](https://img.shields.io/github/license/wisnugeraha/mf24-wifirouter)
![Last commit](https://img.shields.io/github/last-commit/wisnugeraha/mf24-wifirouter)
![Repo size](https://img.shields.io/github/repo-size/wisnugeraha/mf24-wifirouter)

A tiny program that writes a Wi-Fi router's one-line excuse for dropping
your call to `entry.txt`.

> Sorry, I dropped your call: 47 devices wanted bandwidth, the 2014 printer
> said please, and you never do.

The line is 104 characters, within the 160-character limit.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py some/dir   # writes some/dir/entry.txt
OUTPUT_DIR=some/dir python3 main.py
```

`main.py` validates the line before writing: exactly one line, not only
white space, 1–160 characters, UTF-8 encodable.

## Licence

MIT — see [LICENSE](LICENSE).
