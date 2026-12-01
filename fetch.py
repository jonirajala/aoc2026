# usage: python3 fetch.py [day]   (defaults to today) -> creates dayN.py + inputs/dayN.txt
import sys
import os
import datetime
import urllib.request
from vars import cookies, headers

day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().day

req = urllib.request.Request(f'https://adventofcode.com/2026/day/{day}/input', headers={
    'user-agent': headers['user-agent'],
    'cookie': f"session={cookies['session']}",
})
data = urllib.request.urlopen(req).read().decode()

os.makedirs("inputs", exist_ok=True)
with open(f"inputs/day{day}.txt", "w") as f: f.write(data)
if not os.path.exists(f"day{day}.py"):
    with open(f"day{day}.py", "w") as f: f.write(f'data = open("inputs/day{day}.txt").read().splitlines()\n')
