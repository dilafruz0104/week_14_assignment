tags = [
    {'chip_id': "WOLF-01", 'species': "Grey Wolf"},
    {'chip_id': "BEAR-09", 'species': "Brown Bear"},
    {'chip_id': "DEER-55", 'species': "Elk"}
]

sightings = ["WOLF-01", "DEER-55", "UFO-99"]

def catalog_animals(tag_data):
    animals = {}
    for animal in tag_data:
        chip_id = animal['chip_id']
        specie = animal['species']
        animals[chip_id] = specie
    return animals
animal_catalog = catalog_animals(tags)

def process_sightings(animal_catalog, detected_chips):
    catalog_ids = set(animal_catalog.keys())
    detected_ids = set(detected_chips)
    unseen_animals = catalog_ids - detected_ids
    unknown_signals = detected_ids - catalog_ids
    return unseen_animals, unknown_signals
unseen, unknown = process_sightings(animal_catalog, sightings)

def alert_missing(animal_catalog, unseen_set):
    result = []
    for chip in unseen_set:
        species = animal_catalog[chip]
        text = f"NOT SEEN: {species} (ID: {chip})"
        result.append(text)
    return result
report = alert_missing(animal_catalog, unseen)
print("Unseen Animals:", unseen)
print("Unknown Signals:", unknown)
print("Report:", report)