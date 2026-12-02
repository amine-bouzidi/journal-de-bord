import unittest

from catalogue_aromes import (
    Aroma,
    search_by_application,
    search_by_family,
    search_by_name,
)


class CatalogueAromesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.catalogue = [
            Aroma(
                name="Vanille",
                family="Gourmand",
                applications=("Boulangerie", "Produits laitiers"),
            ),
            Aroma(
                name="Citron vert",
                family="Agrumes",
                applications=("Boissons",),
            ),
            Aroma(name="Note mystere"),
        ]

    def test_search_by_name_ignores_case_and_accents(self) -> None:
        self.assertEqual(
            [aroma.name for aroma in search_by_name(self.catalogue, "CITRON VERT")],
            ["Citron vert"],
        )

    def test_search_by_family_skips_missing_families(self) -> None:
        self.assertEqual(
            [aroma.name for aroma in search_by_family(self.catalogue, "gourmand")],
            ["Vanille"],
        )

    def test_search_by_application_finds_partial_match(self) -> None:
        self.assertEqual(
            [aroma.name for aroma in search_by_application(self.catalogue, "boulangerie")],
            ["Vanille"],
        )

    def test_empty_query_is_reported(self) -> None:
        with self.assertRaises(ValueError):
            search_by_name(self.catalogue, " ")

    def test_missing_required_name_is_reported(self) -> None:
        with self.assertRaises(ValueError):
            Aroma(name=" ")

    def test_optional_business_data_can_be_missing(self) -> None:
        aroma = Aroma(name="Arome sans fiche complete")
        self.assertEqual(search_by_family([aroma], "fruit"), [])
        self.assertEqual(search_by_application([aroma], "boisson"), [])


if __name__ == "__main__":
    unittest.main()
