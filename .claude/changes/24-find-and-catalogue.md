bump: minor
format: false
renderer: false

Find a value anywhere the game keeps one (`/find`), and a data catalogue of every repository (`/catalogue`). Export writes `find.sqlite` per build (1.22: 1,158,153 values, 130 MB, 10.6 s to build; searches answer in 37 to 84 ms). Handlers are indexed when `logic/_handlers.json` exists.
