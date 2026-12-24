# The weather of the last thirty days

Films for the [weather page of ASIF Charts](https://freegrasss.github.io/asif-charts-demo/weather.html): the Arctic and Antarctica, a picture an hour, made once a day.
The code that draws them is in [asif-gifs](https://github.com/FreeGrasss/asif-gifs) (`flow/flow.py <view> past`). Here is only the daily run (`.github/workflows/past.yml`) and
`publish.py`, which puts the parts together. Nothing is kept in git: every run replaces the whole website of this repository.

Weather: NOAA GFS. Ice: US Navy HYCOM, from [asif-hycom](https://github.com/FreeGrasss/asif-hycom).
