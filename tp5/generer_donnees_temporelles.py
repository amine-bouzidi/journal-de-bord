"""Generate a reproducible synthetic history of aroma orders for TP 5."""

from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_CSV = PROJECT_ROOT / "tp2" / "catalogue_aromes_propre.csv"
OUTPUT_CSV = Path(__file__).resolve().parent / "catalogue_commandes_temporel.csv"
RANDOM_SEED = 20261130
FIRST_MONTH = pd.Timestamp("2022-01-01")
NUMBER_OF_MONTHS = 48
MEAN_ORDERS_PER_MONTH = 50

FAMILY_BASE_DELAYS = {
    "Agrumes": 10,
    "Floral": 13,
    "Frais": 9,
    "Fruité": 13,
    "Gourmand": 18,
    "Lacté": 16,
    "Épicé": 17,
}


def main() -> None:
    if not SOURCE_CSV.is_file():
        raise FileNotFoundError(f"CSV source introuvable : {SOURCE_CSV}")

    catalogue = pd.read_csv(SOURCE_CSV)
    if catalogue.empty:
        raise ValueError("Le CSV du TP 2 ne contient aucun arome.")

    generator = np.random.default_rng(RANDOM_SEED)
    month_counts = generator.poisson(MEAN_ORDERS_PER_MONTH, size=NUMBER_OF_MONTHS)
    month_counts = np.maximum(month_counts, 1)
    orders = []
    order_number = 1

    for month_offset, number_of_orders in enumerate(month_counts):
        order_month = FIRST_MONTH + pd.DateOffset(months=month_offset)
        next_month = order_month + pd.DateOffset(months=1)
        days_in_month = (next_month - order_month).days
        order_days = generator.integers(0, days_in_month, size=number_of_orders)

        selected_rows = generator.integers(0, len(catalogue), size=number_of_orders)
        for day_offset, selected_index in zip(order_days, selected_rows):
            aroma = catalogue.iloc[int(selected_index)]
            order_date = order_month + pd.Timedelta(days=int(day_offset))
            family = "Non renseignée" if pd.isna(aroma["family"]) else str(aroma["family"])
            source_delay = aroma["lead_time_days"]
            base_delay = (
                float(source_delay)
                if pd.notna(source_delay)
                else float(FAMILY_BASE_DELAYS.get(family, 14))
            )

            seasonal_effect = (
                1.2 * np.cos(2 * np.pi * (order_date.month - 1) / 12)
                + (1.8 if order_date.month in (11, 12) else 0)
            )
            elapsed_years = (order_date - FIRST_MONTH).days / 365.25
            trend_effect = -0.45 * elapsed_years
            noise = generator.normal(loc=0, scale=1.8)
            lead_time_days = max(
                2,
                int(round(base_delay + seasonal_effect + trend_effect + noise)),
            )

            application_source = aroma["applications"]
            if pd.isna(application_source) or not str(application_source).strip():
                applications = ["Non renseignée"]
            else:
                applications = [
                    application.strip()
                    for application in str(application_source).split(";")
                    if application.strip()
                ]
            application = str(generator.choice(applications))

            price = None if pd.isna(aroma["price_eur"]) else round(float(aroma["price_eur"]), 2)
            orders.append(
                {
                    "commande_id": f"CMD{order_number:06d}",
                    "date_commande": order_date,
                    "date_livraison": order_date + pd.Timedelta(days=lead_time_days),
                    "aroma_id": str(aroma["aroma_id"]),
                    "aroma_name": str(aroma["aroma_name"]),
                    "family": family,
                    "application": application,
                    "price_eur": price,
                    "quantite_kg": round(float(generator.lognormal(mean=1.5, sigma=0.45)), 2),
                    "lead_time_days": lead_time_days,
                }
            )
            order_number += 1

    result = pd.DataFrame(orders).sort_values(["date_commande", "commande_id"])
    result.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    print(f"Fichier genere : {OUTPUT_CSV}")
    print(f"Commandes : {len(result)}")
    print(
        "Periode des commandes : "
        f"{result['date_commande'].min():%Y-%m-%d} a "
        f"{result['date_commande'].max():%Y-%m-%d}"
    )
    print("Donnees synthetiques reproductibles; graine aleatoire :", RANDOM_SEED)


if __name__ == "__main__":
    main()
