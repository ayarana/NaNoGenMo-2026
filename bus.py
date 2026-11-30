import csv
import random
from pathlib import Path


base_dir = Path(__file__).parent
neighborhoods_csv = base_dir / "data" / "curitiba_bairros_ibge2022.csv"
output_file = base_dir / "output" / "bus.md"

random_seed = 2026
target_word_count = 50500

start_time_in_minutes = 6 * 60
minutes_in_a_day = 24 * 60
people_per_boarding_group = 5000

chance_weather_stays_the_same = 0.6


weather_sentences = {
    "sun": [
        "The sun came out as if it had never left.",
        "A bright, dry light filled the windows.",
        "Sunshine lay across the seats like a spilled drink.",
        "The sky was a clean, cold blue.",
        "Someone opened a window to enjoy the sun.",
        "The glare was so strong that the driver pulled down the visor.",
    ],
    "rain": [
        "Rain drummed on the roof of the bus.",
        "It rained hard enough to silence the radio.",
        "The windows fogged up and everyone drew faces on them.",
        "Water ran down the glass in long, nervous lines.",
        "The rain came sideways, as it sometimes does here.",
        "Umbrellas dripped in the aisle.",
    ],
    "drizzle": [
        "A fine drizzle fell, too lazy to be called rain.",
        "The drizzle left a shine on the street.",
        "It was not quite raining, and not quite not raining.",
        "A mist of water hung in the air and settled on coats.",
        "The wipers moved once in a while, just to be polite.",
        "Small drops gathered on the windows and ran nowhere.",
    ],
    "fog": [
        "Fog covered the street, and the next stop had to be guessed.",
        "The bus moved through a white silence.",
        "Everything beyond the window turned soft and grey.",
        "The fog was so thick that the driver slowed to a walk.",
        "Shapes appeared in the fog and disappeared again.",
        "Even the traffic lights looked blurry and uncertain.",
    ],
    "wind": [
        "A cold wind shook the bus at every corner.",
        "The wind blew a plastic bag past the window, and then a hat.",
        "Everyone pulled their jackets tighter as the wind picked up.",
        "A sharp wind came down the avenue and found every gap in the door.",
        "Leaves flew past the window in a hurry.",
        "The wind whistled in the doors and nobody was surprised.",
    ],
}

arrival_sentences = [
    "The bus arrived in {name}.",
    "Next stop: {name}.",
    "The doors opened in {name}, and a cold breath of air came in.",
    "The driver announced {name} to nobody in particular.",
    "We pulled into {name} a little late, as usual.",
    "This was {name}, according to the sign.",
]

boarding_sentences = [
    "{count} {people} got on.",
    "{count} {people} boarded, shaking off the weather.",
    "{count} {people} climbed in and looked for a seat.",
    "{count} {people} squeezed past the turnstile.",
    "{count} {people} waited for the bus, and then got on.",
    "{count} {people} found a seat by the window.",
]

book_title = "# The Longest Bus in Curitiba"
last_sentence = "The bus reached the end of the line, and the driver turned off the lights."


def load_neighborhoods():
    with open(neighborhoods_csv, encoding="utf-8", newline="") as csv_file:
        rows = csv.DictReader(csv_file, delimiter=";")
        return [(row["NM_BAIRRO"], int(row["v0001"])) for row in rows]


def pick_next_weather(rng, current_weather):
    if rng.random() < chance_weather_stays_the_same:
        return current_weather

    other_kinds_of_weather = [kind for kind in weather_sentences if kind != current_weather]
    return rng.choice(other_kinds_of_weather)


def format_clock(total_minutes):
    hours, minutes = divmod(total_minutes % minutes_in_a_day, 60)
    return f"{hours:02d}:{minutes:02d}"


def describe_boarding(rng, population):
    random_variation = rng.randint(-1, 2)
    passenger_count = max(1, population // people_per_boarding_group + random_variation)

    word_for_people = "person" if passenger_count == 1 else "people"
    sentence = rng.choice(boarding_sentences)
    return sentence.format(count=passenger_count, people=word_for_people)


def write_bus_ride(neighborhoods, minutes_per_stop):
    rng = random.Random(random_seed)

    route = neighborhoods[:]
    rng.shuffle(route)

    weather = "sun"
    current_time = start_time_in_minutes
    paragraphs = [book_title]

    for neighborhood_name, population in route:
        paragraphs.append(f"## {neighborhood_name}")
        paragraphs.append(rng.choice(arrival_sentences).format(name=neighborhood_name))

        for _ in range(minutes_per_stop):
            weather = pick_next_weather(rng, weather)

            clock = format_clock(current_time)
            weather_sentence = rng.choice(weather_sentences[weather])
            boarding_sentence = describe_boarding(rng, population)

            paragraphs.append(f"{clock} {weather_sentence} {boarding_sentence}")
            current_time += 1

    paragraphs.append(last_sentence)
    return "\n\n".join(paragraphs) + "\n"


def count_words(text):
    return len(text.split())


def main():
    neighborhoods = load_neighborhoods()

    minutes_per_stop = 1
    book = write_bus_ride(neighborhoods, minutes_per_stop)

    while count_words(book) < target_word_count:
        minutes_per_stop += 1
        book = write_bus_ride(neighborhoods, minutes_per_stop)

    output_file.parent.mkdir(exist_ok=True)
    output_file.write_text(book, encoding="utf-8")

    print(
        f"{len(neighborhoods)} stops, "
        f"{minutes_per_stop} minutes each, "
        f"{count_words(book):,} words"
    )


if __name__ == "__main__":
    main()
