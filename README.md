# The Longest Bus in Curitiba

My project for NaNoGenMo 2026, a tribute to my hometown, Curitiba, Paraná, which is quite well known for its bus transport system. A bus drives through all 75 official neighborhoods of the city while the weather keeps changing, as it usually does in this city, where we joke that we get all the seasons in a single day. People get on at every stop, and nobody ever really gets off the bus.

<div align="center">
  <img src="image.jpg" width="600" />
</div>

This is a picture of a bus passing by Praça do Japão.

The result is in [`output/bus.md`](output/bus.md), about 51,000 words long.

I had help from Claude, mainly to write in English (it's not my native language), and to help me learn how to write this kind of code that generates text (I'm learning, and it's been a lot of fun to take part, even if at the last minute).

## How it works

`bus.py` reads the neighborhood names and populations from `data/curitiba_bairros_ibge2022.csv` and shuffles them into a route. Then the bus just drives. At each neighborhood it stays a few minutes, and every minute the weather either stays as it was (60% of the time) or turns into something else, and a few passengers climb in. How many depends on how many people really live there, so the biggest one, Cidade Industrial de Curitiba, fills the bus up, while the small ones barely add anyone.

The script keeps adding minutes to each stop until the book goes past 50,000 words. The random seed is fixed, so you get the same book every time you run it.

The names and populations are from the IBGE 2022 Census, grouped by neighborhood. There's a note about the source and the columns in [`data/README.md`](data/README.md). Everything else in the text is made up.

You need Python 3.9 or newer, no extra packages:

```
python bus.py
```

