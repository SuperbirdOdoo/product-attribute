# Copyright (C) 2021 Akretion (<http://www.akretion.com>).
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase


class TestPackagingVolumeCompute(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.packaging = cls.env["uom.uom"].new({"name": "Packaging test"})
        cls.packaging2 = cls.env["uom.uom"].new({"name": "Packaging test 2"})
        cls.packaging3 = cls.env["uom.uom"].new({"name": "Packaging test 3"})
        cls.uom_m = cls.env.ref("uom.product_uom_meter")
        cls.uom_cm = cls.env.ref("uom.product_uom_cm")
        cls.uom_L = cls.env.ref("uom.product_uom_litre")
        cls.uom_m3 = cls.env.ref("uom.product_uom_cubic_meter")
        cls.uom_ft = cls.env.ref("uom.product_uom_foot")
        cls.uom_ft3 = cls.env.ref("uom.product_uom_cubic_foot")

    def test_input_uom(self):
        self.packaging.packaging_length = 10.0
        self.packaging.height = 10.0
        self.packaging.width = 10.0
        self.packaging.length_uom_id = self.uom_m
        self.packaging.volume_uom_id = self.uom_m3
        self.packaging._compute_volume()
        self.assertEqual(1000, self.packaging.volume)

        self.packaging2.packaging_length = 10.0
        self.packaging2.height = 10.0
        self.packaging2.width = 10.0
        self.packaging2.length_uom_id = self.uom_cm
        self.packaging2.volume_uom_id = self.uom_m3
        self.packaging2._compute_volume()
        self.assertEqual(0.001, self.packaging2.volume)

        self.packaging3.packaging_length = 10.0
        self.packaging3.height = 10.0
        self.packaging3.width = 10.0
        self.packaging3.length_uom_id = self.uom_ft
        self.packaging3.volume_uom_id = self.uom_m3
        self.packaging3._compute_volume()
        self.assertAlmostEqual(28.3168, self.packaging3.volume, places=4)

    def test_compute_volume(self):
        self.packaging.packaging_length = 10
        self.packaging.height = 8
        self.packaging.width = 10
        self.packaging.length_uom_id = self.uom_m
        self.packaging.volume_uom_id = self.uom_m3
        self.packaging._compute_volume()
        self.assertEqual(800, self.packaging.volume)

        self.packaging2.packaging_length = 6.0
        self.packaging2.height = 14.0
        self.packaging2.width = 1.0
        self.packaging2.length_uom_id = self.uom_m
        self.packaging2.volume_uom_id = self.uom_m3
        self.packaging2._compute_volume()
        self.assertEqual(84.0, self.packaging2.volume)

        self.packaging3.packaging_length = 100.0
        self.packaging3.height = 50
        self.packaging3.width = 80
        self.packaging3.length_uom_id = self.uom_m
        self.packaging3.volume_uom_id = self.uom_m3
        self.packaging3._compute_volume()
        self.assertEqual(400000, self.packaging3.volume)

    def test_output_uom(self):
        self.packaging.packaging_length = 10.0
        self.packaging.height = 10.0
        self.packaging.width = 10.0
        self.packaging.length_uom_id = self.uom_ft
        self.packaging.volume_uom_id = self.uom_L
        self.packaging._compute_volume()
        self.assertAlmostEqual(28316.8439, self.packaging.volume, places=4)

        self.packaging2.packaging_length = 10.0
        self.packaging2.height = 10.0
        self.packaging2.width = 10.0
        self.packaging2.length_uom_id = self.uom_cm
        self.packaging2.volume_uom_id = self.uom_ft3
        self.packaging2._compute_volume()
        self.assertAlmostEqual(0.0353, self.packaging2.volume, places=4)

        self.packaging3.packaging_length = 10.0
        self.packaging3.height = 10.0
        self.packaging3.width = 10.0
        self.packaging3.length_uom_id = self.uom_m
        self.packaging3.volume_uom_id = self.uom_ft3
        self.packaging3._compute_volume()
        self.assertAlmostEqual(35314.7248, self.packaging3.volume, places=4)
