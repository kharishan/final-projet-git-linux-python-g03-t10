from pathlib import Path

from src.data.yahoo import fetch_yahoo

OUTPUT = Path("data/raw/prices.csv")


# à lancer avec : python -m scripts.download_data
def main():
    df = fetch_yahoo()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT, index=False)
    print(f"{len(df)} lignes enregistrées dans {OUTPUT}")


if __name__ == "__main__":
    main()
