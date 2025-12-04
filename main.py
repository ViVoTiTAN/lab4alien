from file_handlers import AlienLoader, ReportGenerator
from repository import AlienRepository
from classifier import UniverseClassifier


def main():
    # 1. config
    input_file = "input.json"
    output_file = "output.json"

    # 2. load data day2
    print("--- Loading Data ---")
    loader = AlienLoader(input_file)
    raw_data = loader.load_data()

    # 3. map to objects day 3
    repo = AlienRepository()
    repo.populate(raw_data)

    # 4. classify day 4
    print("--- Classifying ---")
    UniverseClassifier.classify_all(repo.get_all())

    # 5. save res day 5
    print("--- Saving Report ---")
    writer = ReportGenerator(output_file)
    writer.save_report(repo.get_all())

    print("Done!")


if __name__ == "__main__":
    main()